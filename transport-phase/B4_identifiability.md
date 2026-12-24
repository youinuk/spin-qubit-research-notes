# B-4. 식별 가능성 및 응답 공간 투영 (identifiability, response-space projection)

**선행 지식 / Prerequisites:** [B-3](B3_phase_wrapping.md), 선형대수 기초

**핵심 결론 / Takeaway:** 응답 열공간의 근접성은 연속 식별 문제이며 이산 후보 탐색과 별개이다.

**핵심 질문:** winding 후보가 맞아도 profile scale을 정확히 추정하기 어려운 이유는? 타이밍 제약의 구조적인 효과와 유한 탐색/초기화 효과는 왜 구별해야 하는가?

**근거:** `pra_r7.pdf` Sec. II.B, III.A–B, IV.A–B, V. 원고 보고값과 일반 선형대수 유도 및 교육용 예제를 구별한다. E0 원본 설계행렬 및 진단 코드에 직접 접근하지 못했으므로, 보고된 residual과 condition number를 독립 재현했다고 주장하지 않는다.

## B-4.1. 식별 가능성의 기본 개념

$y=a+b=10$만 관측하면 $(a,b)=(3,7),(5,5),(8,2)$ 등이 모두 가능하다. 반면 $y_1=a+b$, $y_2=a-b$를 함께 관측하면 두 파라미터를 구별할 수 있다.

![식별 가능성 개념](figures/B4-01_identifiability.svg)

*그림 B4-1. 서로 독립적인 관측이 파라미터를 구별할 수 있게 한다.*

$y_1=a+b$, $y_2=a+1.001b$는 유일한 해를 가지지만 $b=(y_2-y_1)/0.001$이므로 작은 관측 오차에 민감하다. 이러한 약한 식별 가능성은 B-3의 이산적 integer ambiguity와 다르다. 여기서는 일단 위상을 올바르게 풀었다고 가정해도 연속 파라미터가 잘 구별되지 않는 상황을 다룬다.

## B-4.2. Paper 1의 설계행렬

고정된 nuisance 기여를 분리한 구조를

$$
A_r=\int_{x_a}^{x_r}f_L(x)\,dx,\qquad
\theta_r=\gamma A_r+\sum_{j=1}^{5}c_jF_{rj}
$$

로 쓴다. $\mathbf A$는 경로별 profile integral의 열벡터이고, $F_{rj}$는 smooth-prefix correction mode의 경로별 응답이다. 원고 Sec. II.B는 5개 Gaussian radial-basis center 38.07, 55.08, 72.09, 89.10, 106.11 nm 및 고정 width 17.0 nm를 명시한다. 정확한 prefix/anchor와 nuisance 처리, 적분 구현은 원본 코드 확인이 필요하다.

$$
\boldsymbol\theta=X\boldsymbol\beta,\quad
X=[\mathbf A\ F],\quad
\boldsymbol\beta=(\gamma,c_1,\ldots,c_5)^\top,
\qquad
\boldsymbol\theta=\gamma\mathbf A+F\mathbf c.
$$

![설계행렬](figures/B4-02_design_matrix.svg)

*그림 B4-2. 행은 경로, 열은 각 파라미터에 대한 위상 응답이다. 그림의 색 진하기는 실제 수치가 아니다.*

Parameter space는 파라미터 벡터의 공간, response space는 경로별 위상 응답 벡터의 공간이다. 여기서 response space는 Bernoulli likelihood의 확률 응답 또는 가중 Fisher 정보 공간과 동일하지 않다.


**R8 소스 확인 보완 (2026-12-09):** `models.py L46–56` (R8 source reference; access not assumed)의 실제 smooth-prefix는 Gaussian 적분이 아니라 endpoint 값의 차이다.

$
g_j(x)=\exp[-(x-\mu_j)^2/(2w^2)],\qquad
F_{rj}=g_j(x_r+\delta x)-g_j(x_a+\delta x).
$

따라서 길이가 0인 경로에서는 보정이 0이다. 실제 `mixed_duration.py L224–254` (R8 source reference; access not assumed)는 profile integral에 $\delta x$를 적용하고 별도 nuisance offset $o_r=2\pi\,10^{-3}\delta f\,t_r$ (MHz, ns)를 계산한다. 위상 모델은 $\boldsymbol\theta=\mathbf o+X\boldsymbol\beta$이고 판독 기준 $\phi_0$는 확률 계산에서 추가한다. 기존 E0 수치 재현은 아직 하지 않았다.

## B-4.3. 보정 부분공간과 직교 투영

$F$의 열들이 span하는 $\mathcal C(F)$는 보정 계수의 모든 선형결합으로 만들 수 있는 응답 집합이다. 직교 투영은

$$
P_F=FF^+,\qquad
\mathbf A_\parallel=P_F\mathbf A,\qquad
\mathbf A_\perp=(I-P_F)\mathbf A
$$

이며 $F^+$는 Moore–Penrose pseudoinverse이다. $F$가 full column rank이면 $P_F=F(F^\top F)^{-1}F^\top$로도 표현할 수 있지만 수치적으로는 least-squares/QR/SVD를 선호한다.

![직교 투영](figures/B4-03_projection.svg)

*그림 B4-3. A의 보정 부분공간 내 성분과 직교 성분. 실제 부분공간을 평면으로 단순화했다.*

$\mathbf A=F\mathbf u$라면 $\gamma'=\gamma+\delta\gamma,\ \mathbf c'=\mathbf c-\delta\gamma\mathbf u$에서 $\boldsymbol\theta'=\boldsymbol\theta$이다. 파라미터에 추가 제약이 없을 때 관측으로 두 기여를 구별할 수 없다. $\mathbf A=F\mathbf u+\mathbf A_\perp$이면 동일한 파라미터 이동 후

$$
\delta\boldsymbol\theta=\delta\gamma\mathbf A_\perp
$$

만 남는다. 이것이 약한 연속 식별 가능성의 원인이다.

## B-4.4. E0의 projection residual

$$
\boxed{\rho=\frac{\|(I-P_F)\mathbf A\|_2}{\|\mathbf A\|_2}}
$$

원고 Sec. IV.A는 long-duration 설계에서 $\rho=0.024055=2.4055\%$를 보고한다. 독립적인 응답 norm이 전체 profile-scale response norm의 약 2.4%라는 의미다. 벡터와 부분공간의 각도는 이 값으로 계산하면 $\arcsin(0.024055)\simeq1.378^\circ$이다. 이는 원고의 추가 실험 결과가 아니라 보고값에서 유도한 각도이다.

Residual은 파라미터 오차율, 관측 정보 비율, 실패 확률이 아니다. 정규화된 Euclidean response-space 거리다. $\rho=0$이면 해당 scale 방향의 구조적 중복을 나타내고, $\rho=1$이면 보정 부분공간과 직교한다. 후자의 경우에도 다른 보정 계수들의 식별 문제나 wrapping 모호성은 남을 수 있다.

## B-4.5. Singular value decomposition과 condition number

설계행렬의 SVD는

$$
X=U\Sigma V^\top,\qquad X\mathbf v_i=\sigma_i\mathbf u_i
$$

이다. $\mathbf v_i$는 파라미터 방향, $\mathbf u_i$는 직교 응답 방향이고 $\sigma_i$는 해당 방향의 응답 크기이다.

![SVD의 기하학적 의미](figures/B4-04_singular_values.svg)

*그림 B4-4. 단위 원이 타원으로 사상되는 개념도. 작은 singular value 방향은 입력에 비해 응답이 작다.*

Full column rank에서 $\kappa_2(X)=\sigma_{\max}/\sigma_{\min}$이다. 작은 $\sigma_{\min}$이면 최악 방향에서 관측 잡음이 역문제의 파라미터 오차로 크게 증폭될 수 있다. 정확한 선형 모델 $\mathbf y=X\boldsymbol\beta$에서 $X$가 고정되고 관측만 $\delta\mathbf y$만큼 변할 때, least-squares의 $\delta\boldsymbol\beta=X^+\delta\mathbf y$이고

$$
\frac{\|\delta\boldsymbol\beta\|}{\|\boldsymbol\beta\|}
\le \kappa_2(X)\frac{\|\delta\mathbf y\|}{\|\mathbf y\|}
$$

라는 최악 경우 상한을 얻는다(분모가 0이 아닌 경우). 실제 오차가 항상 condition number 배가 되는 것은 아니다.

Paper 1의 값은 **열을 정규화한 augmented design**의 condition number이다. 교육용 표현은 $D_{jj}=\|X_{:j}\|_2,\ X_n=XD^{-1}$이다. 열 정규화는 서로 다른 단위와 크기의 영향을 줄인다. 이 값은 실제 Bernoulli likelihood Hessian의 condition number가 아니며, 모든 물리적 오차의 증폭률도 아니다.

원고 Sec. IV.A의 long-duration 값은 $\kappa_2(X_n)=190.35$이다. Residual은 특정 profile 열과 correction 부분공간의 관계, condition number는 전체 정규화 설계행렬의 가장 강하고 약한 방향의 비이다. 두 진단값은 관련되지만 동일하지 않다.

## B-4.6. 왜 mixed-duration과 timing constraint가 도움이 될 수 있는가?

원고는 같은 train/validation endpoints의 long·short duration 가족을 사용하고, 다섯 보정 계수를 공유한다. 고정 nuisance 기여를 분리한 구조적 설명은

$$
\begin{aligned}
\boldsymbol\theta_L&=\gamma_L\mathbf A+F\mathbf c,\\
\boldsymbol\theta_S&=\gamma_S\mathbf A+F\mathbf c
\end{aligned}
$$

이다. B3D의 설계행렬은 블록 형태로

$$
X_D=\begin{pmatrix}
\mathbf A&0&F\\
0&\mathbf A&F
\end{pmatrix}
$$

로 이해할 수 있다. 두 scale을 동시에 변경하면 보정항이 공통 변화를 흉내 낼 수 있으므로 약한 common-mode 방향이 남는다.

B3T는 Eq. (3) $\gamma_S=r_{\rm nominal}\gamma_L$을 부과한다. $r=r_{\rm nominal}$로 줄여 쓰면

$$
X_T=\begin{pmatrix}\mathbf A&F\\r\mathbf A&F\end{pmatrix}.
$$

같은 endpoint의 위상 차이를 취하면 공유 보정항이 상쇄되어

$$
\boldsymbol\theta_L-\boldsymbol\theta_S=(1-r)\gamma_L\mathbf A.
$$

따라서 $r\ne1$이면 unwrapped response-space에서 scale의 구별 능력이 개선될 수 있다. 이 식은 교육용 구조적 유도이며, wrapped 관측에서 차이를 유일하게 풀 수 있다는 보장이 아니다. Nuisance의 기여는 고정 또는 제거된 상태로 가정했다.

![타이밍과 보정 기저 구조](figures/B4-05_timing_structure.svg)

*그림 B4-5. 원고 Sec. IV.A의 보고값과 해당 모델 구조의 개념도.*

| 설계 | 상대 projection residual | 열 정규화 condition number |
|---|---:|---:|
| Long-only augmented design | 2.4055% | 190.35 |
| Timing-linked, shared duration-independent correction | 65.6412% | 77.066 |
| Timing-linked, duration-scaled correction modes 허용 | 2.4055% | 원고 해당 대목에 미기재 |

B3T에서 absolute multiplier 하나는 여전히 자유롭다. B4처럼 scale 자체를 고정한 것이 아니다.

**중요한 한계:** 보정 응답도 시간에 비례하는 경우

$$
X_T'=\begin{pmatrix}\mathbf A&F\\r\mathbf A&rF\end{pmatrix}
$$

가 되어 앞의 차분에서도 $\mathbf c$가 사라지지 않는다. 이 단순한 블록 구조는 원고의 parameterization sensitivity를 설명한다. 실제 주파수 프로파일 오차가 시간 적분으로 누적된다면 보정 위상도 이동 시간에 비례하는 모델이 물리적으로 가능하다. 따라서 shared duration-independent correction에서 확인한 개선을 일반적 물리 법칙으로 해석하지 않는다. 어떤 보정 구조가 실제 오차를 반영하는지는 별도 검증 대상이다.

## B-4.7. NumPy 예제 (교육용, 실제 실행 확인)

$\mathbf A=(1,0.05)^\top$, $F=(1,0)^\top$를 예시로 사용한다. 투영 성분은 $(1,0)^\top$, 직교 성분은 $(0,0.05)^\top$이므로 $\rho=0.05/\sqrt{1+0.05^2}\simeq0.0499376$이다.

```python
import numpy as np

def diagnostics(A, F):
    # Least-squares projection onto the correction column space.
    c_proj = np.linalg.lstsq(F, A, rcond=None)[0]
    A_perp = A - F @ c_proj
    residual = np.linalg.norm(A_perp) / np.linalg.norm(A)

    X = np.column_stack((A, F))
    Xn = X / np.linalg.norm(X, axis=0)
    s = np.linalg.svd(Xn, compute_uv=False)
    return residual, s, s[0] / s[-1]

# Educational example, not the Paper 1 design matrix.
A = np.array([1.0, 0.05])
F = np.array([[1.0], [0.0]])
r = 0.1
A_link = np.r_[A, r * A]

for name, a, f in [
    ('long', A, F),
    ('linked', A_link, np.vstack([F, F])),
    ('scaled correction', A_link, np.vstack([F, r * F])),
]:
    residual, s, condition = diagnostics(a, f)
    print(name, residual, s, condition)
```

실행 결과 (반올림):

| 설계 | residual | singular values | condition |
|---|---:|---|---:|
| long | 0.0499376 | 1.41377238, 0.03532225 | 40.02498 |
| linked | 0.6344162 | 1.33153733, 0.47645392 | 2.79468 |
| scaled correction | 0.0499376 | 1.41377238, 0.03532225 | 40.02498 |

Python/NumPy로 동일한 예제의 projection, column normalization, SVD 및 condition 계산을 실행해 확인했다. 위 코드는 교육용 full-rank/nonzero-column 예제이다. 일반 구현은 zero column, rank deficiency, singular-value tolerance 및 사용한 weighting을 명시해야 한다. $r=0.1$ 등은 가상의 값이며 E0 진단을 재현하지 않는다.

## B-4.8. 구조적 식별 가능성과 최적화 실패는 별개다

- **Discrete ambiguity:** 같은 Ramsey 확률을 만드는 정수 winding 후보.
- **Weak continuous identifiability:** scale 응답을 correction이 거의 재현하여 서로 구별하기 어려움.
- **Numerical failure:** 유한 후보 검색, branch-sensitive initializer, ridge/model selection, local optimizer 등이 잘못된 예측해를 선택함.

원고 Sec. IV.A는 weak continuous direction이 실제 catastrophic-failure probability를 결정하지 않는다고 명시한다. E0.5(Table I)에서 동일한 역사적 24 realizations의 B3 failure가 branch starts 3, 6, 10, 14, 20에 대해 7, 7, 4, 3, 0으로 감소했다. 이는 기록된 결과의 search-effort audit이지 새 prospective replication이 아니다. 특정 seed에서는 search만 늘렸을 때 training NLL이 감소했지만 held-out RMSE는 악화됐고, validation에서 ridge 선택이 바뀐 뒤에야 pass했다(Sec. IV.B). 따라서 잘못된 scale 추정 하나를 보편적인 실패 원인으로 해석할 수 없다.

B-3의 anchor-aware initializer는 이산적 공통 오프셋에 대한 시작점의 취약성을 고친다. E0의 약한 연속 방향 자체를 제거하지 않는다. Timing constraint는 특정 correction parameterization에서 response-space 구조도 개선하지만, 역사적 유한 탐색에서의 보호 효과에는 초기화 영향도 포함될 수 있다.

참고로 독립 Bernoulli 모델의 국소 Fisher information은 $J^\top WJ$ 형태로 쓸 수 있고, $J$를 phase design으로 선택하면 $W$에는 accepted count와 $(\partial p/\partial\theta)^2/[p(1-p)]$가 반영된다. 이것은 별도의 가중 국소 정보 진단이지 위의 unweighted E0 projection/SVD와 동일한 값이 아니다. 자세한 likelihood와 최적화는 B-6에서 다룬다.

## B-4.9. 개념 질문과 해설

**Q. What do you mean by weak identifiability in the transport-phase model?**

> The profile-scale response is nearly contained in the subspace spanned by the five correction modes. A change in the scale can therefore be largely compensated by changes in the correction coefficients. Even with the correct winding, the continuous parameters can be difficult to distinguish.

**Q. What does the 2.4055 percent projection residual mean?**

> It is the norm of the profile-scale response orthogonal to the correction subspace, divided by the norm of the full profile-scale response. It quantifies response-space overlap, not the failure rate or parameter uncertainty.

**Q. Why did you calculate the condition number?**

> The condition number of the column-normalized design measures how differently the design responds to different parameter directions. A large value indicates a weak direction, but it does not determine the failure probability of the wrapped optimization.

**Q. Why does the timing constraint improve identifiability, and is the improvement general?**

> With shared duration-independent correction modes, linking the long and short scales introduces a duration contrast that the shared correction cannot easily absorb. But when duration-scaled correction modes are allowed, the small residual returns. So the structural improvement depends on the correction parameterization.

**Q. Does weak identifiability explain all the failures in the benchmark?**

> No. It is a genuine structural issue, but the observed failures also depend on candidate coverage, initialization, finite search, and regularization selection. Controlled changes to the numerical procedure separate those effects.

## B-4.10. 복습 문제와 해설

1. 정수 후보가 정확하면 연속 파라미터도 정확한가? → 아니다. 서로 다른 응답 열이 거의 선형종속이면 약한 연속 식별 가능성이 남는다.
2. $\mathbf A\in\mathcal C(F)$이면 어떻게 되는가? → scale 변화가 보정 계수 변화로 완전히 상쇄될 수 있다(추가 제약이 없을 때).
3. projection residual 2.4055%가 의미하는 것은? → profile response의 직교 잔여 norm 비율이다. 실패 확률이나 parameter error가 아니다.
4. 190.35는 어떤 행렬에 대한 값인가? → 열 정규화한 augmented design의 condition number. 실제 likelihood Hessian의 값이 아니다.
5. 왜 B3T에서 구조가 개선되는가? → 알려진 시간 비율과 공유된 duration-independent correction이 두 가족의 scale 응답을 분리한다.
6. 시간에 비례하는 correction도 허용하면? → scale과 correction의 유사한 시간 의존성이 복원될 수 있다. 원고는 residual이 2.4055%로 돌아온다고 보고한다.
7. Anchor-aware initialization을 하면 projection residual도 개선되는가? → 반드시 그렇지 않다. 그것은 시작점의 공통 정수 오프셋 불변성을 위한 수정이다.

**확인 범위:** 원고의 Sec. II.B, III.A–B, IV.A–B와 Table I을 확인했다. 원고의 숫자는 보고값으로 표시하며, 원본 E0 설계행렬과 release artifacts를 재실행하지 않았다. 교육용 예제는 Python으로 확인했다. 후속 R8 소스 대조로 smooth-prefix와 design 정의를 확인했다. E0 전체 설계행렬 재구성과 benchmark 재실행은 미확인이다. 기존 연구 릴리스·원고는 수정하지 않았다.

---

**실행 자료:** [단원별 계산 스크립트](code/B4_identifiability.py) · [실행 안내](code/RUN.md) · [검증 기록](code/VERIFICATION.md).
