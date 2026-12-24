# B-6. 가능도, 최적화 및 실제 코드

**선행 지식 / Prerequisites:** [B-2](B2_ramsey_measurement.md), [B-5](B5_beam_search.md)

**핵심 결론 / Takeaway:** 초기값, 최종 count NLL, ridge 선택과 held-out 검증은 구별해야 한다.

**핵심 질문:** Beam search와 선형 초기값에서 어떻게 최종 모델을 얻는가? nuisance, likelihood, ridge, optimizer, validation, refit은 각각 무슨 역할인가?

**출처:** R7 원고 Sec. III.A–E 및 R8 private code snapshot. 실제 코드와 일반 최적화 이론, 실행한 교육용 예제를 구별한다. Full R8 reproduction companion의 데이터/결과는 이번에 재실행하지 않았다.

## B-6.1. 한 seed의 전체 실행 과정

![E4 실행 흐름](figures/B6-01_workflow.svg)

*그림 B6-1. 실제 E4 실행을 단계별로 표현했다.*

`run_e4_anchor_aware.py L130–212` (R8 source reference; access not assumed)의 run_seed()는 truth map으로 합성 counts를 생성하고, nuisance fit을 한 번 수행한다. Train pool과 train+validation final pool을 별도로 생성하여 historical B3D/B3T, anchor-aware B3D/B3T가 공유한다. 각 condition은 별도로 λ를 선택하고 최종 적합한다. 마지막에는 oracle truth를 사용한 test RMSE를 계산한다.

## B-6.2. 실제 profile 적분과 synthetic observations

B-1의 trapezoid는 교육용 예제였다. 실제 R8 `routes.py L40–150` (R8 source reference; access not assumed)는 CSV의 위치/주파수를 정렬하고 PchipInterpolator(x,f,extrapolate=False)를 만든다. PCHIP은 shape-preserving piecewise cubic interpolation이다. 보간 함수의 antiderivative G를 계산해 A=G(end)−G(start)를 얻는다. 범위를 벗어난 적분과 extrapolation은 금지한다. Profile phase는 transit, endpoint wait, frequency offset의 시간적 기여를 합산하고 2π×10⁻³을 곱한다. No-wait scale은 양방향 transit time / 편도 거리로 계산한다. B3의 spatial feature 자체에는 timing을 넣지 않는다.

실제 source-conditioned 확률식은

$$
p_{rj}=a+b\cos(\theta_r+\phi_0+\alpha_j)
$$

이며 a=0.3858272448979184, b=0.1610013531531465, acceptance fraction=0.27581, 분석 위상 0, π/2, π, 3π/2이다. Truth φ₀=0. 위 설정은 source-conditioned scenario이지 새로운 실험 데이터가 아니다.

![Frozen Ramsey 곡선](figures/B6-02_readout.svg)

*그림 B6-2. 실제 설정값에서 계산한 확률 곡선(실측 아님).*

`observation.py L55–94` (R8 source reference; access not assumed)에서 전체 attempted shots를 route×analysis-phase cells에 균등 배분하고 나머지는 순서대로 할당한다. 각 셀에서

$$
n\sim\mathrm{Binomial}(N,q_{\rm accept}),\qquad
k\mid n\sim\mathrm{Binomial}(n,p)
$$

로 두 번 sampling한다. 실제 핵심 코드:

```text
Draw the accepted count from a binomial distribution using attempted shots and the acceptance probability.
Evaluate the observation probability from the phase and analysis setting.
Draw successes conditional on the accepted count; zero accepted shots contribute zero successes.
```

Mixed budget 131072, 23 calibration routes × 4=92 cells. 64 cells에 1425 attempted, 28 cells에 1424 attempted (131072=92×1424+64). Accepted는 난수다. Acceptance가 고정이며 p와 별개이므로 n에 조건부인 counts likelihood로 적합할 수 있다. 관측 테이블은 route_id, alpha_rad, attempted_shots, accepted_shots, success_count를 저장한다.

## B-6.3. Nuisance parameters: 먼저 추정하고 고정

| 변수 | 의미 | bounds |
|---|---|---|
| δx | 위치 등록 오차 | −5~5 nm |
| δf | 공통 주파수 오프셋 | −2~2 MHz |
| φ₀ | 공통 판독 위상 오프셋 | −π~π rad |

![위치 이동](figures/B6-03_shift.svg)

*그림 B6-3. δx는 경로 양 끝점에 동일하게 적용되어 이동 거리를 유지한다.*

$$
A_r=\int_{x_a+\delta x}^{x_r+\delta x}f_L(x)\,dx,
\qquad o_r=2\pi\,10^{-3}\delta f\,T_r.
$$

δx는 Gaussian correction 위치에도 적용한다. δf는 MHz, T는 ns이다. φ₀는 transport phase 자체가 아니라 Ramsey probability에 추가된다.

![Nuisance 공유](figures/B6-04_nuisance.svg)

*그림 B6-4. 전용 5 nuisance anchors로 추정하여 모든 비교 조건에 공유한다. B-5의 cut-distant initializer anchor와는 다르다.*

`nuisance.py L91–171` (R8 source reference; access not assumed)는 anchor counts NLL을 nominal trajectory profile model로 적합한다. Correction은 포함하지 않는다. 초기값 [0,0,0] 및 [±3,±1,0]의 네 조합, 총 5 starts에서 L-BFGS-B를 호출한다(maxiter 400, ftol 1e−10, gtol 1e−7). 가장 낮은 objective 결과를 선택한다. Out-of-profile evaluation의 ValueError에는 1e100을 반환한다. Fit 결과의 success flag를 저장한다.

`nuisance.py L50–88` (R8 source reference; access not assumed)는 각 경로의 phase sensitivity를 계산한다. δx 열은 0.001 nm central finite difference, δf 열은 2π×10⁻³ T, φ₀ 열은 1. 열 정규화한 Jacobian의 singular values 중 최대 singular value의 10⁻⁶보다 큰 개수로 rank를 결정한다. rank<3이면 freeze하지 않고 ValueError를 낸다. 국소 anchor-design 진단이지 전역적 유일성/uncertainty 보장이 아니다.

Nuisance freeze는 비교 조건을 통제하고 model-specific nuisance 재추정으로 성능이 바뀌는 것을 방지한다. 하지만 nuisance 불확실성은 남으며 전체 uncertainty propagation을 수행하는 것은 아니다.

## B-6.4. 실제 최적화 목적함수

$$
\boldsymbol\theta=\mathbf o+X\boldsymbol\beta,\qquad
p_{rj}=a+b\cos(\theta_r+\phi_0+\alpha_j).
$$

$$
\boxed{J_\lambda(\boldsymbol\beta)
=-\sum_{r,j}[k_{rj}\log p_{rj}+(n_{rj}-k_{rj})\log(1-p_{rj})]
+\lambda\|\mathbf c\|_2^2}.
$$

`mixed_duration.py L298–317` (R8 source reference; access not assumed)의 components()는 아래처럼 계산한다(교육용 의사코드로 요약).

```text
Decode model parameters into the two family scales and the correction coefficients.
Combine the known offset, correction response and scaled profile response.
Evaluate the phase at each observation cell, including the fixed reference phase and analysis setting.
Clip probabilities away from zero and one; compute count negative log likelihood and correction-only ridge penalty.
```

q는 correction design F (acceptance fraction과 다른 코드 변수), s는 profile integral, row_i는 관측 행에서 route index를 찾는 배열이다. np.clip은 log(0)을 막으며 현재 readout 범위에서는 clipping이 필요하지 않다. log1p(-prob)는 log(1-p)를 안정적으로 계산한다. 반환값은 순수 NLL, ridge, 합계이다. E4의 anchor-aware objective도 동일하다.

## B-6.5. Gradient와 Hessian — 일반 최적화 이론

Gradient는 목적함수의 각 파라미터 방향 변화율이다. 1차 근사 $J(\beta+d)\approx J(\beta)+\nabla J^\top d$이므로 작은 −gradient 방향 이동은 목적함수를 감소시킨다. Hessian은 2차 편미분 행렬로 곡률과 파라미터 방향의 결합을 표현한다. Newton step은 $d=-H^{-1}g$ (양의 정부호 Hessian 등 적절한 조건에서)이며 비볼록 영역에서는 무조건 감소하지 않는다.

실제 확률 모형에서 clipping이 작동하지 않고 $u=\theta_r+\phi_0+\alpha_j$이면

$$
\frac{\partial \ell}{\partial p}=\frac{np-k}{p(1-p)},\qquad
\frac{\partial p}{\partial \boldsymbol\beta}=-b\sin(u)X_{r:}^{\top},
$$

$$
\nabla J_\lambda=\sum_{r,j}\frac{np-k}{p(1-p)}
[-b\sin(u)X_{r:}^{\top}]+2\lambda M\boldsymbol\beta.
$$

M은 scale에 0, correction에 1인 대각 mask이다. Hessian은 이 gradient의 Jacobian이다. 위 식은 교육용 해석적 유도이며 실제 구현에 gradient 함수를 제공한 것이 아니다.

BFGS는 실제 Hessian을 매번 계산하지 않고 연속 iteration의 step s=β_new−β_old 및 gradient 차이 y=g_new−g_old로 inverse-Hessian 근사를 갱신하는 quasi-Newton method다. L-BFGS는 최근 제한된 수의 (s,y)만 저장한다. L-BFGS-B는 box bounds를 처리하는 버전이다. 단순히 gradient descent 후 clipping하는 알고리즘이라고 설명하지 않는다. 목적함수는 cosine 때문에 비볼록/다중 모드일 수 있어 국소 최적화를 사용한다. B-5의 multistart는 다른 basin을 시도하기 위한 것이다.

## B-6.6. 실제 SciPy 호출 및 성공 flag

`mixed_duration.py L324–358` (R8 source reference; access not assumed) 및 `anchor_aware.py L198–240` (R8 source reference; access not assumed):

```text
For every candidate initialization, minimize the penalized objective with bounded L-BFGS-B.
Retain the best objective encountered, recording the candidate and convergence diagnostics separately.
```

실제 코드에는 jac 인수가 없으므로 SciPy가 수치 차분 gradient를 추정한다. maxiter=400은 iteration 상한(함수 평가 수 아님), ftol은 상대 목적함수 감소량 기준, gtol은 projected gradient norm 기준이다. Scale의 bounds는 0~0.05, correction은 −80~80이다. B3T는 γL만 자유이고 γS는 ratio로 decode한다. 각 pair의 penalized objective를 비교하고 가장 작은 것을 선택한다. **실제 loop는 result.success로 후보를 사전 제외하지 않고 flag/message를 기록한다.** 따라서 success flag와 최종 목적함수 선택, held-out failure는 서로 다르다. Success=True는 수치적 종료 조건 충족이지 global minimum이나 예측 정확성 보장이 아니다.

## B-6.7. 실행 예제: 시작점과 국소 해

가상 두 경로 A=[1,1.7], θ=βA, truth β=0.8, accepted 1000 per cell, 실제 readout a,b를 사용한다. β는 무차원 교육용 변수이며 원본 scale bounds와 다르다. Counts는 기대값 반올림([[498,270,274,501],[420,228,352,543]])이며 실제 난수 benchmark가 아니다. Correction/ridge는 생략한다.

```python
import numpy as np
from scipy.optimize import minimize

# Educational two-route model, not the released benchmark.
A = np.array([1., 1.7])
alpha = np.arange(4) * np.pi / 2
a, b = 0.3858272448979184, 0.1610013531531465
n = 1000
k = np.rint(n * (a + b*np.cos(0.8*A[:, None] + alpha))).astype(int)

def objective(beta):
    p = a + b*np.cos(beta[0]*A[:, None] + alpha)
    return -np.sum(k*np.log(p) + (n-k)*np.log1p(-p))

for start in [0.3, 4., 7., 10.]:
    res = minimize(objective, [start], method='L-BFGS-B',
                   bounds=[(0, 12)],
                   options={'maxiter': 400, 'ftol': 1e-10, 'gtol': 1e-6})
    print(start, res.x[0], res.fun, res.success)
```

실제 Python/SciPy 실행 결과(반올림):

| start | 최종 β | NLL | success |
|---:|---:|---:|---|
| 0.3 | 0.799556 | 5112.002810 | True |
| 4 | 12 | 5293.090395 | True |
| 7 | 12 | 5293.090395 | True |
| 10 | 7.938873 | 5209.494406 | True |

![다중 시작점 likelihood](figures/B6-05_multistart.svg)

*그림 B6-5. 교육용 목적함수 곡선과 실제 실행의 최종값. 수치 결과는 환경에 따라 미세하게 달라질 수 있다.*

모두 종료 조건을 만족했지만 최종 값과 NLL이 다르다. 12는 bounds의 끝점이다. 가장 낮은 NLL이 네 실행 중 가장 좋은 해라는 의미이며 전역 최적해를 증명하는 것은 아니다. 이 예제는 E4의 실제 seed 재현이 아니다.

## B-6.8. Ridge regularization과 validation

Ridge는 correction coefficients의 큰 값을 억제한다. λ가 작으면 유연한 보정, 크면 강한 축소를 유도한다. 예시 단일 보정의 $J(c)=(c-3)^2+\lambda c^2$는 $\hat c=3/(1+\lambda)$이다. 실제 wrapped 목적함수는 비볼록이므로 λ에 따른 해의 변화가 이처럼 단조롭다고 보장하지 않는다. Scale은 penalize하지 않는다. Ridge는 연속적 weak identifiability에서 특정 해를 선호하게 할 수 있으나 물리적 식별 가능성을 복원하지 않는다. Correction이 실제 물리적 오차를 나타낼 경우 강한 penalty가 bias를 만들 수도 있다.

실제 frozen grid: [0.01, 0.1, 1, 10, 100, 1000]. `mixed_duration.py L379–429` (R8 source reference; access not assumed)와 `anchor_aware.py L248–301` (R8 source reference; access not assumed):

![Ridge 선택 흐름](figures/B6-06_ridge_selection.svg)

*그림 B6-6. Training objective와 validation score는 서로 다르다.*

1. Training routes (long 5 + short 5)에서 각 λ 및 pair를 최적화. 같은 λ의 pair 중 penalized objective가 최소인 fit 선택.
2. Validation routes (long 4 + short 4)에서 pure Bernoulli NLL / accepted shot 평가 (penalty 제외).
3. Validation NLL이 가장 낮은 λ 선택. 정확히 동률이면 더 큰 λ.
4. 선택된 λ로 final pool (long 9 + short 9)에서 train+validation refit. Nuisance 유지.
5. Test long 4개에서 oracle circular RMSE 평가. Test truth는 모델 및 λ 선택에 사용하지 않는다.

실제 코드의 candidates.append((float(score), -float(lam), fit)), sort(key=lambda x:(x[0],x[1]))가 tie rule을 구현한다. final refit은 새 pool에서 다시 pair별 시작점을 계산하여 최적화한다. 이전 training fit을 그대로 최종 결과로 쓰는 것이 아니다.

Limited3의 한 arm/initializer당 optimizer 호출은 최대 6×3+3=21회(모든 세 pair가 존재할 때), full은 최대 7×1600=11200회라는 느슨한 상한이다(실제 train pool이 더 작을 수 있음). Nuisance fit 5 starts는 별도다. E4의 네 조건은 최대 84회 model fits + 공유 nuisance 5회. Iteration 및 함수평가 수와 구별한다.

## B-6.9. 왜 B3를 사용했는가? B3/B4/B3D/B3T의 역할

B2는 profile shape가 없는 flexible correction baseline; B3는 profile shape가 예측에 기여할 수 있는지 시험하되 absolute scale을 추정; B4는 명목 timing으로 scale을 고정한다. 정적 truth가 같은 profile/timing을 사용하므로 B4는 구성상 올바르다. B3의 weak identifiability는 자유 scale의 위험을 보여주는 진단 대상이지 B3가 항상 최선이라는 주장이 아니다. B3D/B3T는 동일 mixed observations에서 독립 scale과 timing-linked scale의 차이를 비교한다. Timing ratio만 고정하면 하나의 scale 자유도가 남는다. E4는 동일한 model/pool/likelihood에서 initializer만 바꿔 numerical effect를 분리한다. B-7에서 실제 결과와 한계를 정리한다.

## B-6.10. 개념 질문과 해설

**Q. What is the objective function in the calibration code?**

> It is a count-weighted Bernoulli negative log likelihood for the Ramsey probabilities, plus a ridge penalty on the five correction coefficients. The profile scales are not penalized.

**Q. Why do you fit the nuisance parameters separately?**

> The position offset, frequency offset and global readout phase are estimated on dedicated anchor routes and then frozen for all model comparisons. This controls the comparison, although it does not propagate their full uncertainty.

**Q. Why L-BFGS-B, and does it guarantee the global optimum?**

> It is a bound-constrained quasi-Newton optimizer. The periodic likelihood can have multiple local minima, so I use several branch-based initial points. The actual code uses numerical gradients. A successful termination does not guarantee the global optimum or good held-out prediction.

**Q. How do you select the regularization strength?**

> The procedure fits training routes for each of six ridge strengths and chooses the one with the lowest validation Bernoulli NLL per accepted shot. It then refits on training plus validation, with nuisance parameters frozen. The held-out test routes are used only for final evaluation.

**Q. Why use B3 if its scale is weakly identified?**

> B3 is a diagnostic comparison that introduces the released profile shape while allowing the scale to be estimated. It helps separate the effect of using profile information from fixing the timing scale. Its weak identifiability is itself an important limitation that I studied, not a reason to claim B3 is always preferable.

## B-6.11. 복습 문제와 해설

1. Nuisance anchor와 initializer anchor 차이? → 전자는 공통 nuisance 추정용 전용 경로, 후자는 family 내 차분 기준.
2. Beam score, linear LS, NLL, validation score가 같은가? → 아니다. 각각 후보 생성, 시작점 계산, 최종 파라미터 fitting, hyperparameter 선택이다.
3. 실제 코드에서 gradient를 직접 공급하는가? → 아니다. jac을 전달하지 않아 수치 차분을 사용한다.
4. success=True이면 held-out pass인가? → 아니다. 종료 조건 충족과 실제 예측 오차는 다르다.
5. Ridge가 모든 파라미터에 적용되는가? → correction 다섯 개만 penalize.
6. λ를 test RMSE로 고르는가? → 아니다. validation pure NLL/accepted shot.
7. Train+validation refit에서 nuisance도 다시 fitting하는가? → 아니다. 기존 snapshot 유지.

**검증 범위:** 실제 R8 source를 확인했다. mixed_duration.py blob d4459543a37d9eccb6e12f8c6c2f5133500a6fd7, anchor_aware.py 84208460754a4101f6cbf7f43e41fd200bc614e4, observation.py da810994d3050ac9cc67b88bb6e4ced41c89cccc, nuisance.py d30eb79000ece21be97ce56380ea1663c2cbf705, routes.py 4867998bde03c0ac0b456062bfaf4f461035085f, run_e4_anchor_aware.py d6c0a88de9b94806aff980bde58aa6d46bd5385f, frozen YAML f63dde6805de6f7f6712da0770fe907ff38a3477. 가상 multistart 예제는 Python/SciPy 실행 확인. 원본 benchmark 재실행이나 VS Code 화면 렌더링은 확인하지 않았다. 연구 원본은 수정하지 않았다.

---



**소스 공개 범위:** 연구 구현을 설명하는 직접 코드 발췌는 교육용 의사코드로 바꾸었다. 원본 코드의 재배포를 전제로 하지 않는다. 독립 실행 예제와 연구 보고값의 검증 수준은 기존 구분을 유지한다.

**실행 자료:** [단원별 계산 스크립트](code/B6_likelihood_optimization.py) · [실행 안내](code/RUN.md) · [검증 기록](code/VERIFICATION.md).
