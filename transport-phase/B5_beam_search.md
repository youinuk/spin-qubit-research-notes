# B-5. Beam search와 기준점 기반 초기화 (anchor-aware initializer)

**선행 지식 / Prerequisites:** [B-3](B3_phase_wrapping.md), [B-4](B4_identifiability.md)

**핵심 결론 / Takeaway:** 가족별 설계 행과 target을 함께 차분하면 공통 winding 이동에 불변인 초기값을 얻는다.

**핵심 질문:** 정수 후보를 어떻게 만들고, 그 후보로 어떻게 연속 최적화의 시작점을 계산하는가? E4에서 실제로 바뀐 것은 무엇인가?

**출처:** 첨부 `pra_r7.pdf` Sec. III.C–E, IV.D–F 및 새로 읽기 가능해진 `Paper 1 R8 소스 스냅샷` (R8 source reference; access not assumed), START_HERE.md. R7 원고와 R8 소스의 버전을 구별한다. 아래 함수와 설정은 R8에서 실제 읽었으며 full companion의 frozen inputs/outputs를 재실행하지 않았다. 원본 저장소는 읽기만 했다. B-2와 B-4에 실제 코드의 부호/기저 정의를 각각 보완했다.

## B-5.1. 전체 알고리즘에서의 역할

Ramsey counts → quadrature 대표 위상 → beam search로 정수 후보 생성 → long/short 후보 조합 → 선형 초기화 → L-BFGS-B로 penalized Bernoulli NLL 최소화 → validation으로 ridge 선택 → train+validation refit → held-out oracle circular RMSE.

Beam search는 위상 후보 배열을 반환한다. Initializer는 각 배열에서 연속 파라미터 시작값을 계산한다. 최종 optimizer는 위상 후보에 대한 선형 LS를 계속 푸는 것이 아니라 실제 counts의 wrapped likelihood를 최소화한다.

## B-5.2. 실제 beam search의 자료구조와 규칙

원본: `models.py L121–151` (R8 source reference; access not assumed). \`prepare_pair_pool\`은 endpoint 오름차순으로 경로를 정렬하고 엄격히 증가하는지 검사한 후 family별로 호출한다. 시작은 첫 관측 대표 위상 $z_1=\widehat\phi_1$로 고정하여 $k_1=0$이다. 이후 $k_i=-2,\ldots,24$의 후보를 고려한다. 9개 경로에서 단순 조합 상한은 $27^8=282429536481$개이다. 실제 단조성/가지치기는 이를 줄인다.

![Beam search 트리](figures/B5-01_beam_tree.svg)

*그림 B5-1. 폭 2인 교육용 탐색 트리. 점수가 좋은 후보만 확장한다.*

각 후보는 (누적 score, 지금까지 선택한 phase sequence)이다. 다음 경로의 후보 $z_i=\widehat\phi_i+2\pi k_i$를 생성하고 $z_i<z_{i-1}-0.10$이면 버린다. 양의 profile과 일정 속력 prefix 경로에서 위상 증가를 기대하는 heuristic이며 임의의 장치/경로에 적용되는 법칙이 아니다.

기울기 $s_i=(z_i-z_{i-1})/(x_i-x_{i-1})$로 두면 첫 구간 비용은 $10^{-4}s_1^2$, 그 이후 비용은 $(s_i-s_{i-1})^2$이다. 점수를 누적하여 가장 낮은 beam_width개를 유지한다. 이 함수는 공개 profile 모양을 직접 사용하지 않는다. 0.10 rad와 $10^{-4}$는 알고리즘의 허용치/가중치이다.

**R8 동작 요약 (교육용 의사코드, 원본 소스 발췌 아님):**

```text
Educational algorithm outline (not a source-code excerpt):
Start with the first representative phase and its fixed winding convention.
At each subsequent position, enumerate integer lifts of the wrapped phase.
Reject candidates violating the monotonicity tolerance; score smoothness by changes in slope.
Retain the best candidates up to the beam-width budget, with a deterministic tie rule.
```

\`sequence + [value]\`는 새 리스트를 만들어 후보 간 기존 prefix가 변경되지 않게 한다. \`sort\` 후 slicing은 score가 낮은 후보만 보존한다. 확장할 후보가 없으면 \`np.unwrap(y)\` 하나를 반환하는 fallback이 있다. 이 fallback까지 물리적 정답을 보장하는 것은 아니다. 함수 자체 기본 beam_width는 20이지만 E2 호출에서 명시적으로 40을 전달한다.

### 왜 첫 winding convention이 문제인가? (source versus numerical mechanism)

이 함수는 QuTech의 원본 $f_L$ 추출 코드가 아니라 Paper 1 자체의 이전 v4.6 calibration 구현이다. nominal 첫 경로가 $\pi$ 근처인 것은 합성 truth 생성 단계의 결과이고, 첫 winding을 0으로 고정하는 것은 그 뒤 관측 위상을 lift할 때의 선택이다. 두 원인을 혼동하지 않는다.

예를 들어 nominal phase 3.11516 rad에 0.04 rad의 작은 관측 위상 오차가 더해지면 3.15516 rad이고, $[-\pi,\pi)$ representative는 약 -3.12803 rad이다. 첫 lift가 이 값을 그대로 사용하면 물리적으로 작은 오차가 약 $-2\pi+0.04$ rad의 absolute target 이동으로 나타난다. 상대 winding이 올바른 후보라면 family 전체가 공통 $2\pi m$만큼 이동할 수 있다. 이는 모든 후보가 반드시 상대적으로 옳다는 주장과 다르다.

Periodic count likelihood는 각 위상에 정수 $2\pi$를 더해도 같은 확률을 예측한다. 그러나 absolute ridge least-squares initializer는 그 representative에 불변하지 않다. 이 때문에 제한된 시작점과 local optimizer가 서로 다른 결과를 낼 수 있다. [B-5.6](#b-56-실제-anchor-aware-initializer-target과-design을-동시에-차분)의 family-wise design/target 차분은 공통 offset에 정확히 불변이다. Candidate pool, relative winding coverage, optimizer와 최종 likelihood의 다른 한계까지 자동으로 해결하는 것은 아니다. [B-1](B1_larmor_phase.md)의 자료 출처 구분을 함께 읽는다.

## B-5.3. 작은 예제로 따라가기

가상 endpoint $x=[0,10,20,30]$ nm, 대표 위상 $y=[2.9,-1.3,0.8,2.9]$ rad, width=2, max_winding=3을 사용한다. 위 함수와 동일한 score 규칙을 Python으로 실행하였다.

| 단계 | 첫 후보 (rad) | 둘째 후보 (rad) |
|---|---|---|
| 1 | [2.900] | 없음 |
| 2 | [2.900, 4.983] | [2.900, 11.266] |
| 3 | [2.900, 4.983, 7.083] | [2.900, 11.266, 19.650] |
| 4 | [2.900, 4.983, 7.083, 9.183] | [2.900, 4.983, 7.083, 15.466] |

최종 score는 약 $7.167\times10^{-6}$와 0.394791343이다. 둘 다 같은 wrapped 위상을 생성하지만 첫 후보가 더 부드럽다. 3단계의 두 번째 후보가 4단계의 최종 두 후보에 남지 않은 점도 주목한다. Smoothness rank는 최종 Bernoulli NLL 순위가 아니다.

![가상 후보 예제](figures/B5-02_beam_example.svg)

*그림 B5-2. 실제 score 규칙을 적용한 가상 데이터의 최종 두 후보.*

## B-5.4. 실제 mixed-duration PairPool과 탐색 예산

`mixed_duration.py L27–83` (R8 source reference; access not assumed) 및 `mixed_duration.py L191–221` (R8 source reference; access not assumed) 확인. Long/short 각각 최대 40개 후보를 생성하고 Cartesian product로 최대 1600개 pair를 얻는다. PairPool은 family별 routes, wrapped_rad, branches와 pair_indices, beam_width를 저장한다. 두 모델 B3D/B3T가 같은 pool을 공유한다.

```text
Example benchmark configuration reported in the accompanying draft:
beam width per family = 40; maximum winding = 24
scale bounds = [0, 0.05]; correction bounds = [-80, 80]
limited pair schedule: (0,0), (1,0), (0,1)
```

![후보 조합](figures/B5-03_pair_pool.svg)

*그림 B5-3. rank pair의 조합. 5×5로 축소하여 표시했다.*

limited3는 rank $(0,0),(1,0),(0,1)$만(실제로 존재하는 pair만) 평가한다. 0과 1은 정수 winding 값이 아니라 0-based 후보 순위이다. full은 모든 pair를 평가한다. 원본 코드는 pair마다 별도의 시작점과 optimizer 호출을 사용한다. full은 생성된 유한 후보 풀 전체라는 뜻이지 모든 가능한 winding 혹은 전역 최적해를 완전 탐색한다는 뜻이 아니다. 원고에서 train 및 final pool, ridge grid별 반복을 포함하므로 3/1600은 한 적합 단계의 최대 pair 수이지 전체 실행의 optimizer 호출 총량이 아니다.

## B-5.5. 실제 historical initializer: ridge least-squares 시작점

B-4의 설계행렬 $X$, 각 pair의 branch $z$와 고정 nuisance offset $o$로 $y=z-o$를 정의한다. $\phi_0$는 quadrature 추정에서 이미 제거된 상태다. B3D는 scale 2개+correction 5개, B3T는 scale 1개+correction 5개이다.

$$
\boldsymbol\beta_0=\arg\min_{\boldsymbol\beta}
\|X\boldsymbol\beta-y\|_2^2+\lambda\|\mathbf c\|_2^2.
$$

$R=\operatorname{diag}(0,\ldots,0,\sqrt{\lambda},\ldots,\sqrt{\lambda})$는 scale에는 0, correction에만 penalty를 주는 행렬이다. 따라서

$$
\boldsymbol\beta_0=
\begin{pmatrix}X\\R\end{pmatrix}^{+}
\begin{pmatrix}y\\0\end{pmatrix}.
$$

원본 `mixed_duration.py L274–279` (R8 source reference; access not assumed):

```text
Construct a ridge-augmented design matrix: append penalty rows only for correction coefficients.
Compute its pseudoinverse once for the fixed design and ridge strength.
```

실제 pair loop의 해당 부분 (`mixed_duration.py L324–335` (R8 source reference; access not assumed)):

```text
For each retained pair of winding candidates:
    concatenate long- and short-family lifts
    subtract the known offset
    append zeros for the ridge rows
    apply the precomputed linear map, then enforce parameter bounds
    pass the starting point to the count-likelihood optimizer
```

\`np.linalg.pinv\`는 pseudoinverse, \`np.clip\`은 시작값을 bounds 안으로 제한한다. Scale bounds (0,0.05), correction bounds (−80,80)이다. 시작점을 clip하는 것은 bounded LS를 정확히 푸는 것과 다르다. 최종 L-BFGS-B가 bounds 내에서 NLL+ridge를 최적화한다.

## B-5.6. 실제 anchor-aware initializer: target과 design을 동시에 차분

`anchor_aware.py L47–68` (R8 source reference; access not assumed)는 관측 대표 위상 절댓값을 최소화하는 route를 family별로 선택한다. 이는 nuisance 추정용 anchor route set과 별개다. 후보 pool은 그대로이며 truth도 사용하지 않는다. 동률에는 endpoint 순서의 첫 index가 선택된다.

```text
Validate that the route and wrapped-phase arrays are aligned and nonempty.
For each family, choose the observed representative phase nearest zero;
use the first route in the prescribed ordering to break ties.
```

원래 선형 관계 $X_r\boldsymbol\beta\simeq y_r$에서 anchor 행을 빼면

$$
(X_r-X_a)\boldsymbol\beta\simeq y_r-y_a.
$$

target만 빼고 원래 $X$를 사용하는 것이 아니다. **설계행렬도 같은 기준 행을 빼야 한다.** Long family와 short family의 차분 연산을 하나로 묶은 행렬을 $D$라고 쓰면

$$
\boldsymbol\beta_0^{\rm AA}=
\begin{pmatrix}DX\\R\end{pmatrix}^{+}
\begin{pmatrix}Dy\\0\end{pmatrix}.
$$

![family별 차분](figures/B5-04_difference_system.svg)

*그림 B5-4. anchor 행은 자기 자신과의 차분 0을 추가하지 않고 제외한다. 두 family가 각각 nonempty이면 N개 행에서 N−2개 차분 행이 생긴다.*

실제 코드 `anchor_aware.py L93–107` (R8 source reference; access not assumed):

```text
For each family separately:
    subtract the anchor's design row from every non-anchor design row
    subtract the same anchor's target from every non-anchor target
Concatenate the resulting systems across families.
```

그리고 `anchor_aware.py L126–142` (R8 source reference; access not assumed):

```text
Solve the family-differenced linear system with ridge rows on correction coefficients.
Clip the resulting initialization to the parameter bounds.
The final objective remains the original count likelihood plus correction penalty.
```

Long/short family indicator를 각각 $\mathbf 1_L,\mathbf 1_S$라 하면 $D\mathbf 1_L=D\mathbf 1_S=0$이다. 따라서 $y'=y+2\pi m_L\mathbf 1_L+2\pi m_S\mathbf 1_S$에서 $Dy'=Dy$. 같은 design, 같은 anchor, 같은 ridge 및 bounds라면 시작점은 floating-point roundoff까지 동일하다. Anchor 선택 자체가 고정된 관측 대표 위상에 의존한다는 점도 중요하다. 차분은 정보 일부를 버리고 공유 anchor의 잡음을 모든 차분에 전달할 수 있다. 이를 최종 통계 모형으로 해석하거나 weak identifiability가 사라졌다고 주장하지 않는다. 최종 적합은 원래 counts를 사용한다.

## B-5.7. 교육용 Python 검증: 시작점 변화와 불변성

두 family에 각 두 경로, scale 두 개만 있는 최소 예제(보정, ridge, bounds를 생략)이다. 아래 코드의 NumPy 계산을 실행 확인했다.

```python
import numpy as np
X = np.array([[1., 0.], [2., 0.], [0., 1.], [0., 2.]])
y = np.array([1., 2., 0.5, 1.])
y_shift = y + np.repeat([2*np.pi, -2*np.pi], 2)
D = np.array([[-1, 1, 0, 0], [0, 0, -1, 1]])
for target in [y, y_shift]:
    absolute = np.linalg.lstsq(X, target, rcond=None)[0]
    differenced = np.linalg.lstsq(D @ X, D @ target, rcond=None)[0]
    print(absolute, differenced)
```

| target | absolute LS | differenced LS |
|---|---|---|
| y | [1.0, 0.5] | [1.0, 0.5] |
| shifted y | [4.76991118, −3.26991118] | [1.0, 0.5] |

음수인 시작점도 여기서는 범위를 설정하지 않은 교육용 수치이다. 실제 코드는 ridge와 clipping을 추가한다. 이 예제는 실제 seed/scale 단위와 무관하며 공통 offset 불변성만 보여준다.

## B-5.8. E2의 실패는 pruning 때문이었나?

원고 Sec. IV.D에서 long exact-winding inclusion은 15/24, short는 24/24이며 width를 40→80으로 늘려도 변하지 않았다. 누락된 9개 long realizations는 첫 경로의 k=0 규약과 불일치했고, 두 경로 prefix에서도 정답 absolute branch가 생성되지 않았다. 생성 후 pruning된 것이 아니다. 공통 정수 오프셋을 제거해 비교하면 long relative class 24/24가 존재했다. E2 gate 0.80은 15/24=0.625이므로 실패 상태를 유지한다.

실제 coverage 함수 `mixed_duration.py L441–492` (R8 source reference; access not assumed)는 truth와 관측 wrapped phase를 비교하여 $\operatorname{rint}[(\theta_{\rm true}-\widehat\phi)/(2\pi)]$를 구한다. 후보에도 같은 계산을 적용한다. Relative 기준에서는 각 벡터의 첫 정수를 뺀다. 예: [1,1,2]와 [0,0,1]은 exact 불일치, relative 일치. 합성 truth는 이 진단에서만 사용하며 실제 fitting/anchor 선택에는 사용하지 않는다.

**pool coverage ≠ selected pair ≠ optimization success ≠ held-out pass.** Pool 안에 적절한 class가 있어도 limited3에서 평가하지 않을 수 있고, 평가하더라도 시작점/최적화/모델 선택 때문에 잘못된 예측을 할 수 있다. 반대로 class 미포함이 반드시 held-out failure를 의미하지 않는다.

## B-5.9. E4에서 무엇이 바뀌었는가?

실제 historical loop와 anchor-aware loop의 차이는 `initial` 계산이다. `e4/anchor_aware.py` L182–220은 동일한 NLL+ridge, pair_indices, bounds, L-BFGS-B options (maxiter 400, ftol 1e-10, gtol 1e-6)을 사용한다. 각 pair의 결과를 penalized objective로 비교한다. Ridge 후보 grid와 validation rule도 유지하나 결과로 선택된 ridge/pair는 달라질 수 있다. 따라서 모델 자체를 고친 것이 아니라 동일 모델·관측·검색 예산에서 시작점의 공통 offset 취약성을 제거한 비교이다.

원고 R7 E4의 B3D 22/48→0/48 및 E5 18/48→2/48은 보고값이며 이번에 원본 수치 결과를 재실행한 것이 아니다. 자세한 결과/통계는 B-7에서 살펴본다.

## B-5.10. 개념 질문과 해설

**Q. How does the beam search work?**

> It builds unwrapped phase sequences incrementally. At each route, I add possible integer windings, reject strongly decreasing candidates, and rank the remaining sequences using changes in their spatial slopes. I retain only a limited number of candidates at each step. The score is a smoothness heuristic, not the final likelihood.

**Q. What is the difference between beam width and the number of optimisation starts?**

> The beam width limits the candidates retained in each duration family. With two families and a width of 40, the full cross-product can contain up to 1,600 pairs. The limited search evaluates only three rank pairs. A wider beam is not necessarily the same as more optimisation starts.

**Q. Why didn't increasing the beam width resolve the E2 coverage problem?**

> The missing absolute winding was inconsistent with the first-route convention. It was not generated in the first place, rather than generated and later pruned. The relative winding class was nevertheless represented in those cases.

**Q. What exactly did the anchor-aware initializer change?**

> The method replaces absolute linear targets with within-family differences relative to observed cut-distant anchors, and differences the corresponding design rows as well. This makes the ridge least-squares starting point invariant to a common integer offset within each family. The candidate pool and final likelihood are unchanged.

## B-5.11. 복습 문제와 해설

1. Beam score가 낮으면 최종 likelihood도 반드시 좋은가? → 아니다. 후보 생성의 smoothness heuristic과 실제 count likelihood는 별개다.
2. max_winding=24는 이후 각 경로에 정확히 24개 후보라는 뜻인가? → 아니다. 실제 range는 −2부터 24까지 27개이며 단조성 조건이 일부를 제외한다.
3. limited3의 (1,0)은 winding integer인가? → 아니다. long의 두 번째 후보와 short의 첫 번째 후보의 조합이다.
4. Anchor-aware에서는 target만 빼는가? → 아니다. design 행도 해당 anchor 행을 빼야 한다.
5. 왜 E2에서 beam width 증가가 해결책이 아니었는가? → 절대 정수 규약과 충돌하여 정답 절대 branch가 생성되지 않았다.
6. Relative class가 pool에 있으면 항상 pass인가? → 아니다. limited search, 시작점, optimizer, model selection 및 generalization은 별개 단계다.
7. E4에서 최종 likelihood를 차분 likelihood로 바꾸었는가? → 아니다. 선형 초기값만 차분하여 계산했고 최종 counts likelihood는 유지했다.

**확인 범위:** R8 코드 snapshot의 models.py blob 119c04836e1c3ea4fa57dc4fd533f94308706f90, mixed_duration.py d4459543a37d9eccb6e12f8c6c2f5133500a6fd7, anchor_aware.py 84208460754a4101f6cbf7f43e41fd200bc614e4. 실제 소스 인용, 원고 보고값, 실행한 교육용 계산을 구별한다. Full R8 companion 데이터와 실행 환경은 제공되지 않았으므로 실제 benchmark 재실행은 하지 않았다. 기존 연구 파일 변경 없음.

---



**소스 공개 범위:** 연구 구현을 설명하는 직접 코드 발췌는 교육용 의사코드로 바꾸었다. 원본 코드의 재배포를 전제로 하지 않는다. 독립 실행 예제와 연구 보고값의 검증 수준은 기존 구분을 유지한다.

**실행 자료:** [단원별 계산 스크립트](code/B5_beam_search.py) · [실행 안내](code/RUN.md) · [검증 기록](code/VERIFICATION.md).
