# R2-2. Nuisance 고정(Step ④), 후보군 생성(Step ⑤), B3D vs B3T & Historical 초기화(Step ⑥ 전반부)

> **선행 지식:** [R2-1](r2_01_workflow_routes_observation.md), [B-4](../../B4_identifiability.md), [B-5](../../B5_beam_search.md).  
> **핵심 질문:** 물리적 timing 제약의 효과와 수치 초기화의 효과를 어떻게 분리하는가?  
> **핵심 결론:** nuisance와 후보 pool을 공유하고 초기화의 family-wise offset 민감성을 진단한다.

---

## 1. Step ④ — Nuisance 고정 (`nuisance.py`)

학습 경로(`r01..r13`)를 건드리기 전에, 전용 nuisance anchor 경로 5개(`a01..a05`: long 4개 + short 1개)의 원본 Ramsey count만으로 세 기준 오차 $(\delta x, \delta f, \phi_0)$를 `L-BFGS-B`로 1회 추정합니다.

```text
Educational outline of nuisance_identifiability (not copied research code)
J_x := central difference of route phase at fitted position shift
J_f := 2π × 10⁻³ × route duration in ns
J_phi := 1 for every route
Normalize each nonzero column of J = [J_x, J_f, J_phi]; retain zero columns.
Compute singular values; count those above the registered relative tolerance.
Require local rank 3 before freezing the fitted nuisance snapshot.
```

* **핵심 통제 2가지:**
  1. **열 정규화 후 SVD `rank == 3` 확인:** 단위($\text{nm}, \text{MHz}, \text{rad}$)가 다른 세 열을 정규화해 국소 민감도의 선형 독립성을 진단하고, 적합 후 rank 미달이면 freeze하지 않고 중단합니다. 전역 식별성이나 nuisance 추정 정확성을 보장하지 않습니다.
  2. **모델 비교 전 Freeze:** 추정된 `NuisanceSnapshot`을 고정해 B3D, B3T, Historical, Anchor-aware **모든 비교 모델에 동일하게 공유**합니다. 특정 모델이 nuisance를 몰래 재적합해 테스트 오차를 줄이는 불공정 비교를 차단합니다.

---

## 2. Step ⑤ — Unwrapped 후보군 생성 (`models.py` & `e2/mixed_duration.py`)

### 2.1 경로 범위 구분과 Long/Short 분리 이유

* **참위상 (Step ②, unwrapped):** 65점 $f_L(x)$를 PCHIP 보간해 **전체 27개 경로**(`anchor 5` + `long 9` + `short 9` + `test 4`)에서 적분합니다.
* **대표위상 (Step ⑤, wrapped):** Step ③의 가상 count에서 4각도 quadrature(`atan2`)로 뽑는 대상은 training pool에서 family별 5개, final pool에서 **long 9개**와 **short 9개**입니다(정답 $f_L$ 적분이 아니라 관측 count에서만 추출).
* **왜 Long 9개와 Short 9개를 따로 unwrapping하나?**
  같은 끝점 9개를 느린 이동(Long)과 약 14배 빠른 이동(Short, $r_{\mathrm{nom}} \approx 0.0697$)으로 측정하므로, 18개를 섞어 놓으면 `3.12 (L1) → 0.22 (S1) → 6.21 (L2) → 0.43 (S2) ...`처럼 **톱니 모양으로 진동**하고 동일 끝점에서 $x_i - x_{i-1} = 0$ 오류가 발생합니다. 따라서 `prepare_pair_pool()`은 Long 9개와 Short 9개를 서로 참조하지 않고 **완전히 독립적으로** `_beam_monotone_unwrap()`에 넣어 각각 최대 40개 후보를 만든 뒤 곱집합($40 \times 40 = 1600$쌍)을 구성합니다.
* **후보 생성 중립성:** 이 단계에는 프로파일 $f_L(x)$, NLL, 상대 시간비($r_{\mathrm{nom}}$), 참값이 **전혀 들어가지 않습니다.** B3D와 B3T에 **완전히 동일한 후보군(`PairPool`)** 이 전달됩니다.

### 2.2 Beam Search (`_beam_monotone_unwrap`) 코드 해부와 `limited3`

```text
Educational outline of _beam_monotone_unwrap (not copied research code)
Initialize a single prefix at the first wrapped phase, with winding 0.
For each subsequent endpoint, extend by lifts with integer winding -2 through 24.
Reject extensions below previous phase minus 0.10 rad.
Score first slope by 10⁻⁴ × slope²; later add squared slope changes.
Sort by cumulative score, retain at most the beam-width budget.
If no extension survives, use the registered unwrap fallback.
```

* **후보 1개 = 9개 경로 전체 시퀀스 `[z_1, z_2, ..., z_9]`:** 경로당 4~5개씩 더해서 40개가 아니라, Route 1에서 출발해 Route 9까지 나뭇가지처럼 뻗어 나가며 매 단계 가장 매끄러운 상위 **40개(`beam_width=40`) 시퀀스**만 남기는 알고리즘입니다.
* **`beams = [(0.0, [y[0]])]`의 자료구조:** 각 원소는 `(누적_꺾임_점수, 지금까지_이어붙인_위상_리스트)` 튜플입니다. 시작 시점엔 점이 1개뿐이라 꺾임이 없으므로 점수가 `0.0`이고, 루프를 돌며 `sequence + [value]`로 리스트 길이를 1→2→…→9로 키워 갑니다.
* **기울기 매끄러움 기준:** $f_L(x)$가 공간에서 완만하게 변한다면 적분 위상 $\theta(x)$의 기울기 $d\theta/dx \propto f_L(x)$도 인접 경로 사이에서 매끄럽게 이어져야 합니다. 중간에 $2\pi$ 바퀴 수를 틀리면 그래프가 확 꺾여 점수가 나빠집니다.
* **`pair = (i, j)`와 `limited3`:** `pair`는 바퀴 정수가 아니라 **(Long 40개 중 i등 시퀀스, Short 40개 중 j등 시퀀스)** 순위 번호 쌍입니다. 1600쌍(`full`)을 다 돌리면 계산 비용이 매우 크고, v4.6 역사적 코드(`max_branch_starts=3`)의 제한 탐색 조건을 공정하게 재현하기 위해 **`limited3` = `((0, 0), (1, 0), (0, 1))`** 앞 3쌍만 최적화 출발점으로 사용합니다.

![그림 R2.2-1. Long/Short 계열 분리 이유와 Beam Search 트리 구조(beam_width=40)](figures/r2.2_01_families_and_beam.svg)

> **그림 R2.2-1 설명:** `e2/mixed_duration.py::prepare_pair_pool`과 `models.py::_beam_monotone_unwrap`의 구조.  
> - **(a) Long/Short 분리 이유:** **파란 실선(Long 9경로)** 과 **청록 실선(Short 9경로)** 은 각각 단조 증가하지만, 두 계열을 섞은 **빨간 점선**은 같은 끝점에서 이동 시간이 14배 차이 나며 톱니처럼 진동하고 $x_i - x_{i-1}=0$이 되어 단조 unwrapping이 불가능하다.  
> - **(b) Beam Search 트리:** **빨간 원($k_1=0$)** 하나에서 강제 출발해 Route 2(**파란 원들**) $\to$ Route 3(**청록 OK 생존 / 회색 X 탈락**) $\to \cdots \to$ Route 9까지 매 단계 꺾임 점수 상위 40개 시퀀스(**오른쪽 파란 박스**)만 남긴다. `limited3`는 이 중 순위 쌍 `(0,0), (1,0), (0,1)`만 사용한다.

### 2.3 첫 winding convention과 공통 offset — E2 15/24 및 사후 진단 24/24

첫 nominal long route phase 3.11516 rad는 자체 설계 경로와 공개 processed profile 적분에서 나온 값이다. QuTech 원전 분석 코드나 winding 초기화 줄이 생성한 값은 아니다. 이 취약점은 자체 v4.6에서 발견되었다. 관측 오차로 절단선을 넘을 때 동일 relative winding class의 대표가 이동할 수 있으나 모든 후보가 반드시 이동한다는 뜻은 아니다.

구체적 등간격 3경로 예시(단위 간격, 합성 수치): 관측과 일치하는 한 lift가 `[+3.15, +6.26, +9.39]`일 때, 관측 대표위상 $\hat\phi \in [-\pi, \pi)$는 `[-3.13, -0.02, +3.11]`(참 바퀴 수 `k_true = [1, 1, 1]`)입니다.
1. 코드 첫 줄이 Route 1을 무조건 $k_1 = 0$(`-3.13`)에 고정합니다.
2. Route 2에서 원래 참값 `+6.26`($k_2=1$)으로 뛰어오르면 앞 구간 기울기가 `+9.39`로 폭등했다가 Route 3에서 `+3.13`으로 꺾여 **slope 변화 항 약 39.22로 상대적으로 불리** (폭 및 다른 후보에 따라 생존 가능)합니다.
3. 대신 Route 2를 `-0.02`($k_2=0$), Route 3을 `+3.11`($k_3=0$)로 이으면 기울기가 `+3.11 → +3.13`으로 완벽히 매끄러워 **두 번째 slope 변화 항 0.0004로 더 유리** (첫 slope 벌점 별도; 이 예제의 rank는 완전 후보에 따라 판단)합니다.
4. 결과적으로 첫 점 `r01`이 $-2\pi$ 아래에 찍히면, 그 점에서 원래 기울기대로 뻗어 나가는 매끄러운 상대 경로가 **같은 relative class의 뒤 경로들도 공통 $-2\pi$ 아래로 평행이동할 수 있습니다.**

* **Step 5 Gate vs Step 7 최종 평가 & `24` vs `40`:**
  * **`24`** = E2에서 실행한 **독립 가상 실험(seed) 개수**(각 seed는 Step 1–7 전체를 1회 실행; E3–E5는 48 seeds), **`40`** = seed 1개 안의 family별 최대 beam 후보 수입니다.
  * **Step 5 Gate(재료 점검):** 후보군에 정답 바퀴 구조가 들어 있는지(80% 이상 통과)만 봅니다. 후보군에 들어 있어도 `limited3` 탐색이나 Historical 초기화 왜곡으로 Step 7(테스트 4경로 circular RMSE $> 0.3\,\text{rad}$)에서 실패할 수 있으므로 두 점검은 별개입니다.
* **E2의 frozen gate와 사후 relative-class 진단, 별도 E3 검증:**
  * E2의 24개 seed 중 9개에서 관측 대표 위상과 truth를 대응시킨 `L:r01`의 absolute winding이 1이 되어 `k_true = [1, 1, 1, 2, ...]` vs `k_cand = [0, 0, 0, 1, ...]`이 되었고, 절대 비교(`truth_branch_present`)가 이를 누락으로 판정해 `15/24 = 62.5% < 80%`로 E2 해석이 중단되었습니다.
  * 사후 진단에서 계열별 첫 원소를 뺀 상대 구조(`k - k[0]`, `truth_branch_present_gauge_invariant`)로 비교하자 **누락됐던 9개 seed의 relative class가 이미 pool의 rank 0에 포함됨(E2 사후 24/24)** 이 확인되었습니다. R8의 E2 post-outcome diagnostic JSON에서 width 40 및 80 모두 24/24 long-family relative rank 0임을 대조했습니다.
  * 그러나 사전등록(No-rescue) 원칙에 따라 E2를 소급 성공으로 바꾸지 않고 실패로 보존한 채, 새 48 seed로 E3를 별도 사전등록해 실행했습니다(E3 gauge-adequate **46/48**).

![그림 R2.2-2. r01 branch-cut 점프에 의한 전 경로 -2pi 평행이동과 E2 절대 gate 15/24와 같은 E2 사후 상대-class 24/24](figures/r2.2_02_shift_and_gauge.svg)

> **그림 R2.2-2 설명:** 첫 경로 강제 고정(`k[0]=0`)의 파급 효과와 E2/E3 adequacy 지표 비교.  
> - **(a) 3경로 수치 추적:** **파란 파선**은 도달 불가능한 참 unwrapped 위상($k=[1,1,1]$), **빨간 점선**은 Route 2에서 높은 lift로 뛰어오르며 큰 꺾임으로 불리해지는 후보($k=[0,1,1]$), **주황 실선**은 기울기가 매끄러운 낮은 점수 후보($k=[0,0,0]$)다. **보라 양방향 화살표**가 모든 경로에 걸친 균일한 $-2\pi$ 이동을 보여준다.  
> - **(b) E2 24-seed 분해 카드:** 위 **회색 박스**(15 정상 vs 9 cut-crossing seed), 중간 **빨간 박스**(절대 비교 `15/24 < 80%`로 E2 중단), 아래 **청록 박스**($k - k[0]$ 상대 비교 시 누락 9개 relative class 포함, `24/24`).

---

## 3. Step ⑥ 전반부 — B3D vs B3T, 연속 식별성, Ridge 기하학, Historical 초기화 & Exact McNemar

### 3.1 `_design_matrix()`, 연속 vs 이산 식별성, 조건수(Condition Number)

Paper 1 모델의 예측 위상은 물리 프로파일 항 $\gamma S_r$과 5개 매끄러운 RBF 보정 기저의 합 $Q\mathbf{c} = \sum_{j=1}^5 c_j q_{rj}$로 구성됩니다.

* **`_design_matrix()` (계수 행렬 $X$):** 미지수 $\boldsymbol\beta$에 곱해지는 계수 행렬입니다.
  * **B3D (7개 적합 파라미터 $[\gamma_L, \gamma_S, c_1\dots c_5]^T$):** 0번 열은 `[s; 0]`, 1번 열은 `[0; s]`, 2~6번 열은 `[Q; Q]` $\implies$ Long은 $\gamma_L\mathbf{s}+Q\mathbf{c}$, Short는 $\gamma_S\mathbf{s}+Q\mathbf{c}$.
  * **B3T (6개 적합 파라미터 $[\gamma_L, c_1\dots c_5]^T$):** 0번 열은 `[s; r_nom*s]`, 1~5번 열은 `[Q; Q]` $\implies$ **scale 좌표에 1개의 선형 제약 $\gamma_S = r_{\mathrm{nom}}\gamma_L$** 을 건 중첩 모델(B3T $\subset$ B3D).
* **이산 vs 연속 식별성 & 조건수 $\kappa(X) = \sigma_{\max}/\sigma_{\min}$:**
  * **이산 식별성:** 감긴 위상에서 바퀴 정수 $k_r$을 구별하는 문제.
  * **연속 식별성:** 위상을 다 풀었더라도 $\gamma$와 $\mathbf{c}$를 구별할 수 있는가의 문제.
  * **조건수 $\kappa(X)$:** 열 정규화한 설계행렬 $X$의 최대/최소 특이값 비로, 가장 뚜렷한 방향과 가장 희미한 방향의 응답 세기 차이입니다.
  * **Long-only(B3):** 5개 부드러운 기저에 투영한 뒤 남은 상대 직교 잔차는 **2.4055%**, 열 정규화 조건수 **190.35**이다. 투영된 norm의 비율은 $\sqrt{1-0.024055^2}\approx99.9711\%$이며 97.6%가 아니다. **독립 B3D**에도 공통 mode scale/correction trade-off가 남지만 long-only 조건수를 B3D 전체 행렬에 그대로 부여하지 않는다. 학습 위상은 비슷해도 $\gamma\uparrow, \mathbf{c}\downarrow$ 약한 방향으로 잡음이 증폭되고 wrapped NLL에서 엉뚱한 골짜기로 미끄러지기 쉽습니다.
  * **B3T (duration-independent $Q$):** 물리 항은 Short에서 14배 작아지지만($r_{\mathrm{nom}}\approx 0.07$), 위치에만 의존하는 $Q\mathbf{c}$는 Long/Short가 똑같아 14:1 대비를 흉내 낼 수 없습니다 $\implies$ 직교 잔차 **65.64%**, 조건수 **77.07**로 개선.
  * **핵심 단서 (`duration-scaled Q`):** 만약 보정항 $Q$도 이동 시간에 비례하게 만들면($r_{\mathrm{nom}}Q\mathbf{c}$) 14:1 대비가 사라져 직교 잔차가 **다시 2.41%** 로 되돌아갑니다.

![그림 R2.2-3. B3D 대 B3T 설계행렬 블록 구조와 Q*c의 gamma*S_r 모방 및 조건수 변화](figures/r2.2_03_design_matrix_and_mimic.svg)

> **그림 R2.2-3 설명:** `e2/mixed_duration.py::_design_matrix` 구조와 E0 연속 식별성 분석.  
> - **(a) 설계행렬 $X$ 블록 도식:** 위쪽 B3D는 $\gamma_L$(**파랑**)과 $\gamma_S$(**보라**)에 별도 열을 배정하고, 아래쪽 B3T는 **청록 단일 열**(`[s; r_nom*s]`)로 묶어 자유도 차이가 정확히 1개임을 보여준다. 양쪽 모두 보정 기저 $Q$(**주황**)는 Long/Short 동일하다.  
> - **(b) 연속 식별성 3단계 요약:** **빨간 박스**(long-only B3 잔차 2.41%, cond 190.4; B3D의 공통 약한 방향), **청록 박스**(B3T + 시간 무관 $Q$, 잔차 65.64%, cond 77.1), **주황 박스**($Q$도 시간 비례이면 다시 2.41%로 복귀).

---

### 3.2 Ridge 정규방정식 유도, "곡률 증가 vs 수직 평행이동", `np.vstack` & 3경로 숫자 예시

#### ① 행렬 방정식 $(X^T X + \lambda D)\boldsymbol\beta = X^T\mathbf{y}$는 어디서 나왔나?
스칼라 손실함수(데이터 오차 제곱합 + 보정 계수 5개에만 거는 Ridge 벌점)에서 출발합니다.

$$
J(\boldsymbol\beta) = \|X\boldsymbol\beta - \mathbf{y}\|^2 + \lambda\|\mathbf{c}\|^2
= (X\boldsymbol\beta - \mathbf{y})^T(X\boldsymbol\beta - \mathbf{y}) + \lambda\,\boldsymbol\beta^T D\boldsymbol\beta
$$

여기서 대각행렬 $D = \mathrm{diag}(0, \dots, 0, 1, 1, 1, 1, 1)$은 **물리 스케일 $\gamma$ 자리에는 $0$**(벌점 없음 — scale을 직접 0으로 shrink하는 prior를 적용하지 않는 설계이며 참 scale 회복을 보장하지는 않음), **보정 계수 $\mathbf{c}$ 5개 자리에는 $1$**을 둡니다. 최솟값을 찾기 위해 $\boldsymbol\beta$로 미분해 0으로 놓으면($\nabla_{\boldsymbol\beta} J = \mathbf{0}$):

$$
2 X^T(X\boldsymbol\beta - \mathbf{y}) + 2\lambda D\boldsymbol\beta = \mathbf{0}
\quad\Longrightarrow\quad
\boxed{(X^T X + \lambda D)\boldsymbol\beta = X^T\mathbf{y}}
$$

#### ② Ridge는 높이가 아니라 곡률을 바꾼다

$J(\beta)+\lambda$는 상수 이동이므로 gradient/Hessian이 바뀌지 않는다. 실제 correction-only ridge는 $J(\beta)+\lambda\beta^TD\beta$로, Hessian이 $2X^TX$에서 $2(X^TX+\lambda D)$로 바뀐다. 단위 방향 $w$의 half-Hessian 곡률 증가량은 $\lambda w^TDw=\lambda\|w_c\|^2$이다. Scale-only 방향에서는 증가하지 않는다. **모든 고유값이 정확히 $\lambda$ 증가하는 식은 $D=I$인 full ridge에만 성립**한다. 실제 $D$는 scale 열에 0, correction 열에 1이므로 고유벡터도 달라질 수 있다. 정규화가 약한 방향을 안정화할 수 있지만, 식별 불가능한 물리 파라미터가 측정으로 정해졌다는 뜻은 아니다.

#### ③ `_linear_map()`의 `np.vstack`과 3경로 실제 숫자 예시
코드에서는 행렬 $(X^T X + \lambda D)^{-1}X^T$를 직접 역행렬 계산하는 대신, 일반적으로 normal equation의 condition number 제곱을 피할 수 있는 **행렬 쌓기(`np.vstack`) + 의사역행렬(`pinv`)** 로 정확히 같은 최소화식을 풉니다.

$$
\left\| \begin{bmatrix} X \\ \mathrm{diag}(0, \dots, \sqrt{\lambda}) \end{bmatrix} \boldsymbol\beta - \begin{bmatrix} \mathbf{y} \\ \mathbf{0} \end{bmatrix} \right\|^2
= \|X\boldsymbol\beta - \mathbf{y}\|^2 + \lambda\|\mathbf{c}\|^2
$$

Paper 1의 명목 물리 스케일 $\gamma_{\mathrm{phys}} = 0.015514$를 참고한 합성 예제(반올림한 target), $\lambda = 1.0$, 3개 경로 $S=[200, 400, 600]$, $q=[0.4, 0.8, 1.0]$ 대입 결과:
* **정상 target `[+3.10, +6.21, +9.31]`:** `pinv_aug @ aug_target` $\implies$ **$\gamma^{(0)} = 0.015518$**, $c^{(0)} = +0.0001$ (명목값 근처)
* **$-2\pi$ 이동 target `[-3.183, -0.073, +3.027]`:** `pinv_aug @ aug_target` $\implies$ **$\gamma^{(0)} = 0.002686$** (명목 scale의 약 1/6로 이동), $c^{(0)} = -0.3538$ $\implies$ 좋지 않은 시작값이 될 수 있음(이 예시는 최종 NLL 적합을 실행하지 않음).
* **Anchor-aware 차분 예고 (2번 경로 차분):** $-2\pi$ 이동 데이터에서도 **$\gamma^{(0)} = 0.015524$**, $c^{(0)} = +0.0010$으로 정상 데이터에 같은 차분을 적용한 값과 수치 정밀도 내에서 일치(공통 offset 불변성). 이는 참값의 완벽 회복을 의미하지 않는다.

![그림 R2.2-4. Ridge의 곡률 증가 대 수직 이동 기하학 비교 및 3경로 합성 수치 예시](figures/r2.2_04_ridge_geometry_and_example.svg)

> **그림 R2.2-4 설명:** Ridge 정규화의 기하학적 의미와 Historical 초기화 붕괴의 수치 증명.  
> - **(a) 약한 방향 단면의 곡률 비교:** **검은 실선**은 원래 합성 손실($0.05(u-0.8)^2$인 평평한 홈통), **회색 파선**은 상수만 더한 수직 평행이동(여전히 평평함), **주황 점선**은 추가되는 예시 포물선 $0.5u^2$, **청록 실선**은 둘을 합친 Ridge 손실이다. correction 방향의 대각선에 벌점을 더하면 수직 이동이 아니라 방향별 곡률이 변하며 뚜렷한 U자 그릇이 형성된다.  
> - **(b) 3경로 수치 예시 막대그래프:** 참 물리 스케일 $\gamma_{\mathrm{phys}} = 15.514 \times 10^{-3}$(**회색 점선·막대**) 대비, 정상 데이터 Historical(**파란 막대**, `15.518`)은 정확하지만, $-2\pi$ 이동 시 Historical(**빨간 막대**, `2.686`)은 1/6 수준으로 붕괴한다. 반면 Anchor-aware 차분(**청록 막대**, `15.524`)은 $-2\pi$ 이동을 공통 offset을 상쇄한다(참값 회복과는 별개).

---

### 3.3 `target = branch - offset`의 정체와 Exact McNemar 검정 (`p = 0.00342`)

* **`offset`은 $2\pi$가 아닙니다:** 코드의 `offset = 2*pi*1e-3 * nuisance.delta_f_MHz * total_duration_ns`는 Step ④에서 고정한 전역 주파수 드리프트 기여만 뺍니다. 따라서 `branch`에 낀 공통 $-2\pi$는 `target`에 그대로 남아, 자유 절편이 없는 anchored model $X\boldsymbol\beta$에 억지로 맞추며 초기값을 바꿀 수 있습니다.
* **Exact two-sided McNemar 검정:** 짝지어진(paired) 48개 seed에서 승부가 갈린 **불일치 쌍(discordant pairs)** $(b, c)$만 공정한 동전 던지기(50:50)로 검정합니다.
  * **E3 (`limited3`, B3D `18/48` vs B3T `7/48`):** $a=29, b=1, c=12, d=6$ $\implies$ 불일치 13쌍 중 12승:
    $$p = \frac{2 \times \left(\binom{13}{0} + \binom{13}{1}\right)}{2^{13}} = \frac{28}{8192} = \mathbf{0.003418} < 0.05$$
  * **E3 사후 층화:** historical exact-present 27 seed에서는 B3D `0/27`, B3T `0/27`; exact-absent 21 seed 안에서만 실패(`18`, `7`)가 발생했습니다. Relative class present 19개와 absent 2개로 나뉩니다. 이것은 관측된 층화이지 모든 21개가 단일 cut-crossing 원인임을 입증하지 않습니다. $\implies$ **E4(anchor-aware 초기화)** 의 직접적 동기!

![그림 R2.2-5. Historical 초기화의 offset 버그 구조와 E3 Exact McNemar 2x2 검정표](figures/r2.2_05_ridge_offset_mcnemar.svg)

> **그림 R2.2-5 설명:** Historical 초기화 실패 원인과 E3 짝지어진 통계 검정 구조.  
> - **(a) Historical 초기화 3단계:** 위 **주황 박스**는 `offset`이 주파수 드리프트 $\delta f$ 항일 뿐 $-2\pi$를 지우지 못함을, 중간 **파란 박스**는 `np.vstack` Ridge 최소제곱을, 아래 **빨간 박스**는 자유 절편 없는 anchored model $X\boldsymbol\beta$에 $-2\pi$ 이동 타깃을 맞추며 $\gamma^{(0)}$가 바뀌는 과정을 정리한다. 최종 NLL 해는 이 선형 예제로 입증하지 않는다.  
> - **(b) E3 Exact McNemar $2\times 2$ 표:** **회색 칸**($a=29, d=6$)은 비긴 쌍, **주황 칸**($b=1$)은 B3D 승, **청록 칸**($c=12$)은 B3T 승이다. 아래 박스는 13개 불일치 쌍의 양측 이항 확률 $p = 28/8192 = 0.00342$ 및 E4($b=0, c=22 \implies p=4.77\times 10^{-7}$) 계산을 보여준다.

---

## 4. 개념 확인 및 연습문제

1. B3D/B3T 비교에서 무엇을 공유하는가? — 동일 synthetic counts, nuisance snapshot, family별 branch pool, 탐색 예산, bounds(공통 좌표), ridge grid, validation rule과 최종 optimizer. 선형 timing 제약 하나가 다르다.
2. E2 15/24와 E2 사후 24/24는 어떤 차이인가? — 전자는 frozen absolute-winding gate 실패, 후자는 relative-class 진단. 새로운 E3는 46/48 coverage이며 E2 실패를 소급 변경하지 않는다. E2 full-pool held-out 실패는 각 모델 1/24로 별도 지표이다.
3. `k - k[0]`가 anchor-aware 초기화인가? — 아니다. 이는 adequacy 진단이다. 실제 E4는 관측만으로 절단선과 가장 먼 family별 anchor를 선택하고 design과 target 양쪽을 차분한다. 후보와 최종 count likelihood는 유지된다.
4. Ridge가 모든 곡률 고유값을 같은 양만큼 늘리는가? — full ridge에만 해당하며 실제 correction-only 벌점은 방향별로 다르게 작용한다.
5. E3 18/48 대 7/48의 McNemar p-value는 무엇을 의미하는가? — 두 방법의 paired failure probability가 같다는 가설에서 discordant pair에 대한 exact two-sided 검정이다. 실제 장치에서의 우월성이나 원인 자체를 증명하지 않는다.

---

## 참고 문헌 (R2-2 인용)

1. A. E. Hoerl and R. W. Kennard, *Technometrics* **12**, 55 (1970) [Ridge regression].
2. Q. McNemar, *Psychometrika* **12**, 153 (1947); M. W. Fagerland et al., *BMC Med. Res. Methodol.* **13**, 91 (2013) [Exact paired McNemar test].
3. I. You, *Paper 1 R8 technical-discussion draft, preregistration records (E2–E4), & source snapshot* (`micromagnet-control-phase`, 2026).
