# B-3. 위상 감김과 정수 모호성 (phase wrapping, integer ambiguity)

**선행 지식 / Prerequisites:** [B-2](B2_ramsey_measurement.md)

**핵심 결론 / Takeaway:** 대표 위상과 정수 lift의 모호성은 단일 관측을 보존하지만 새 경로 예측을 바꿀 수 있다.

**핵심 질문:** 동일한 Ramsey 관측을 만드는 위상 후보가 왜 새 경로 예측을 다르게 할 수 있는가? 작은 잡음이 절단선에서 어떻게 초기화 결함을 유발하는가?

**근거:** `pra_r7.pdf` Fig. 1(b) (p. 2), Sec. II.B, III.C–E, IV.D–G (pp. 3–7), V. 아래 수학적 예제는 교육용이며 실제 연구의 후보 생성이나 수치 결과를 재현하지 않는다.

## B-3.1. Unwrapped phase와 wrapped phase

고정축 근사에서 전체 누적 위상은 $\theta=2\pi\int_0^T f_L(x(t))\,dt$이다. 그러나 B-2 교육용 분석 위상 규약에서 Ramsey 관측 $p(\theta,\alpha)=a+b\cos(\theta-\alpha)$는 모든 정수 $k$에 대해 $p(\theta+2\pi k,\alpha)=p(\theta,\alpha)$를 만족한다.

대표 구간을 $[-\pi,\pi)$로 정하면

$$
\boxed{\phi=\operatorname{wrap}(\theta)=(\theta+\pi)\bmod 2\pi-\pi},
\qquad
\boxed{\theta=\phi+2\pi k,\ k\in\mathbb Z}.
$$

$k$는 선택한 대표 구간에 따른 정수 라벨이다. 완료한 물리적 회전 횟수의 단순한 정수 부분과 항상 같지는 않다. 예컨대 $\theta=\pi/2,5\pi/2,9\pi/2$의 대표값은 모두 $\pi/2$이다.

![대표 위상과 branch cut](figures/B3-01_phase_wrapping.svg)

*그림 B3-1. 전체 위상은 연속적이지만 대표값은 $\pm\pi$ 절단선에서 점프한다.*

## B-3.2. Branch cut과 circular error

$\theta_1=\pi-0.01$, $\theta_2=\pi+0.01$이라면 대표값은 $\phi_1=\pi-0.01$, $\phi_2=-\pi+0.01$이다. 물리적 위상 변화는 0.02 rad이지만 대표값의 단순 차이는 $-2\pi+0.02\simeq-6.2632$ rad이다.

![절단선 근처의 위상 변화](figures/B3-02_branch_cut_circle.svg)

*그림 B3-2. 물리적 상태의 불연속이 아니라 좌표 표현의 불연속이다. 실제 각도 차이를 과장해 표시했다.*

원형 오차는

$$
\delta_{\rm circ}=\operatorname{wrap}(\theta_{\rm pred}-\theta_{\rm true})
$$

로 계산한다. $\operatorname{atan2}(\sin\delta,\cos\delta)$도 경계 규약을 제외하고 동등하다. 여러 경로에서는

$$
\mathrm{RMSE}_{\rm circ}=
\sqrt{\frac1N\sum_r\operatorname{wrap}
(\theta_r^{\rm pred}-\theta_r^{\rm true})^2}.
$$

Paper 1은 네 개의 held-out long routes에서 oracle truth를 사용해 circular RMSE를 계산한다. Catastrophic failure는 RMSE가 0.3 rad를 **초과**한 경우이다(Sec. III.A, Fig. 1). 이 값은 연구의 평가 임계값이지 보편적인 장치 실패 기준이 아니다. 실제 실험에서는 oracle truth를 직접 알 수 없으므로 별도의 평가 관측과 불확실성 처리가 필요하다.

## B-3.3. 왜 전체 위상의 정수 모호성이 예측 문제인가?

특정 경로의 최종 단일 큐비트 상태만 보면 $\theta$와 $\theta+2\pi k$는 동일하다. $R_z(\theta+2\pi k)=(-1)^kR_z(\theta)$이므로 단독 게이트로서는 전역 위상만 차이 난다. 이미 측정한 경로의 virtual Z 보정에도 동일한 회전각의 정수배 차이는 문제되지 않는다. 그러나 새 경로에서 예측 위상 차이가 정수배가 아닐 수 있다.

교육용 단순 모델 $\theta_r=\gamma A_r$를 생각한다($A_r$는 무차원 경로 변수). $\gamma_A=1$, $\gamma_B=1+2\pi$라고 하면

| 경로 변수 | 모델 A | 모델 B | 원형 오차 크기 |
|---|---|---|---|
| $A_1=1$ | 1 | $1+2\pi$ | 0 |
| $A_2=2$ | 2 | $2+4\pi$ | 0 |
| $A_3=1.5$ (새 경로) | 1.5 | $1.5+3\pi$ | $\pi$ |

![경로 예측과 정수 모호성](figures/B3-03_transfer_ambiguity.svg)

*그림 B3-3. 두 모델은 학습 경로에서 같은 Ramsey 확률을 예측하지만 새 경로에서 다르다. 실제 Paper 1의 적분값이 아니다.*

따라서 학습 관측을 설명하는 것과 새로운 경로의 위상을 정확히 예측하는 것은 별개다. 여러 경로의 물리적 관계를 이용하면 가능한 정수 후보가 제한되지만, 유일한 파라미터 식별이 보장되지는 않는다. 반대로 서로 다른 파라미터가 모든 관심 경로에서 같은 관측을 예측하면 예측 목적상 절대 파라미터를 알아낼 필요가 없을 수도 있다. 연속적 식별 가능성은 B-4에서 살펴본다.

## B-3.4. 실제 Paper 1: 첫 long route r01의 절단선 근접성

원고 Sec. IV의 실제 명목 위상은

$$
\theta_1=3.11516\ {\rm rad}\simeq\pi-0.02643\ {\rm rad}.
$$

따라서 작은 관측 또는 nuisance perturbation이 대표 위상을 $+\pi$ 쪽에서 $-\pi$ 쪽으로 넘길 수 있다. Fig. 1(b)의 각도 호는 개념도이지 잡음 분포나 신뢰구간이 아니다.

설명을 위해 명목값 $\pi-0.0264$에 +0.04 rad의 가상 관측 오차를 더하면

$$
\widetilde\theta_1=\pi+0.0136,\qquad
\widehat\phi_1=-\pi+0.0136.
$$

이때 실제 명목 위상과 관측에 대응하는 연속 표현을 구별한다. 명목 정답은 그대로이며 추정값의 대표 표현이 절단선을 넘었다. 이 예시의 +0.04 rad는 논문에서 보고한 실제 특정 seed의 잡음이 아니다.

## B-3.5. 절대 winding과 상대 winding class

Paper 1의 historical initializer는 duration family $f$와 경로 $r$마다 관측 대표 위상 $\widehat\phi_{fr}$ 및 후보 정수 $k_{fr}$를 사용해 선형 초기화 target을 구성한다.

$$
z_{fr}=\widehat\phi_{fr}+2\pi k_{fr}.
$$

첫 경로의 절대 정수 라벨을 기준으로 두는 inherited convention이 branch cut 근처에서 불안정해질 수 있다. 특정 후보의 모든 정수를 공통 정수 $m_f$만큼 바꾸면

$$
k'_{fr}=k_{fr}+m_f,\qquad z'_{fr}=z_{fr}+2\pi m_f.
$$

각 경로의 주기적 관측은 동일하지만 일반적인 선형 최소제곱 초기화는 이 오프셋에 불변이지 않다. 예를 들어 절편 없는 $\mathbf X\boldsymbol\beta\simeq\mathbf z$에서 해는 $\mathbf X^+\mathbf z$이며 target에 공통 상수를 더하면 일반적으로 초기 파라미터가 달라진다. 이는 교육용 선형대수 설명이며 실제 전체 설계행렬을 대체하지 않는다.

상대 winding class의 canonicalization은

$$
\boxed{k_{fr}^{\rm rel}=k_{fr}-k_{f1}}.
$$

같은 family 내의 공통 정수 이동은 이 차분에 영향을 주지 않는다. 예컨대 $[1,1,2]$와 $[0,0,1]$은 동일한 상대 class이다. 하지만 **상대 class의 동일성은 초기화의 정수 규약에 관한 것이며, 두 연속 모델이나 모든 새 경로의 물리적 동등성을 뜻하지 않는다.**

![공통 정수 오프셋](figures/B3-04_common_offset.svg)

*그림 B3-4. 예시 target에 family-wide 공통 $2\pi$ 이동이 생긴 경우. 실제 원고의 경로별 측정값은 아니다.*

## B-3.6. Anchor-aware initializer의 핵심 아이디어

관측 대표 위상으로부터 절단선까지의 거리는

$$
d_{\rm cut}(\widehat\phi)=\pi-|\widehat\phi|.
$$

따라서 각 family에서 $|\widehat\phi|$가 가장 작은 경로를 anchor $a$로 선택하면 관측상 절단선에서 가장 멀다. 동률이면 원고의 route order를 사용한다. **정답 위상은 anchor 선택에 사용하지 않는다.**

그 다음 초기화의 선형 target을 절대값 대신 같은 family 안의 차이로 구성한다.

$$
z_{fr}-z_{fa}.
$$

공통 오프셋이 있다면

$$
(z_{fr}+2\pi m_f)-(z_{fa}+2\pi m_f)=z_{fr}-z_{fa}.
$$

따라서 차분 초기화는 family-wise 공통 정수 이동에 불변이다. Long 및 short family는 각각 기준점을 고른다. 이 차분은 공통적인 선형 target 오프셋을 없애는 **초기화의 조작**이며 최종 Bernoulli likelihood를 바꾸지 않는다. 개별 경로의 잘못된 상대 winding, 누락된 후보, 연속 파라미터의 약한 식별 가능성까지 해결하는 것은 아니다.

원고 Sec. III.E의 prospective E4는 후보 풀, 탐색 예산, likelihood, bounds, ridge grid, validation rule, 최종 L-BFGS-B를 유지하고 시작점만 변경했다. Sec. IV.E–G에 따르면 B3D failure는 E4 명목 조건 22/48 → 0/48, E5 frozen mismatch 18/48 → 2/48이었다(원고 보고값; 원본 기록 재실행 아님). E2의 사전 등록 exact-winding coverage gate는 실패했으며, 이후 상대 class 기준이 그 실패를 소급해서 없애는 것은 아니다. B-5에서 beam search와 시작점 구성, B-7에서 통계와 결과를 자세히 다룬다.

## B-3.7. 코드로 이해하는 정수 오프셋

교육용으로 $z=[\pi-0.0264+0.04,7,11]$ rad를 사용한다. 첫 경로의 명목값만 원고에서 가져온 근사값이며 나머지 경로와 잡음은 가상이다.

| 항목 | 경로 1 | 경로 2 | 경로 3 |
|---|---:|---:|---:|
| 관측에 대응하는 예시 target z | 3.155193 | 7.000000 | 11.000000 |
| 대표 위상 | −3.127993 | 0.716815 | −1.566371 |
| 후보 k | 1 | 1 | 2 |
| 상대 후보 k | 0 | 0 | 1 |
| 공통 이동 target | −3.127993 | 0.716815 | 4.716815 |

관측 대표값에서 절단선까지 가장 먼 anchor는 두 번째 경로이다. 양쪽 target을 그 경로에 대해 차분하면 모두 $[-3.844807,0,4]$ rad이다.

```python
import numpy as np

def wrap(theta):
    return (np.asarray(theta) + np.pi) % (2*np.pi) - np.pi

# Educational example: only the first nominal phase is source-inspired.
z = np.array([np.pi - 0.0264 + 0.04, 7.0, 11.0])
phi = wrap(z)
k = np.rint((z - phi) / (2*np.pi)).astype(int)

# Illustrate a first-route-zero convention applied to this candidate.
k_relative = k - k[0]
z_shift = phi + 2*np.pi*k_relative
anchor = np.argmin(np.abs(phi))
assert np.allclose(wrap(z_shift - z), 0.0)
assert np.allclose(z - z[anchor], z_shift - z_shift[anchor])
print(phi, k, k_relative, anchor)
print(z - z[anchor], z_shift - z_shift[anchor])

# Same training phases, different prediction for an unseen route.
A_train = np.array([1.0, 2.0])
assert np.allclose(wrap(2*np.pi*A_train), 0.0)
assert np.isclose(abs(wrap(2*np.pi*1.5)), np.pi)
```

**검증 범위:** 위 수치와 공통 이동의 상쇄, 새 경로의 원형 오차를 JavaScript 산술로 확인했다. NumPy 예제는 동일한 수학을 구현했지만 Python 실행 성공은 확인하지 않았다. Paper 1 원본 소스를 발췌한 코드가 아니며 실제 beam search를 구현하지 않는다.

## B-3.8. 개념 질문과 해설

**Q. What is phase wrapping, and why can a small perturbation cause a large numerical jump?**

> Ramsey measurements are periodic in phase. We represent the measured phase within a principal interval, usually from minus pi to pi. Near the boundary, a small perturbation can move the representative value to the other end of the interval. The physical phase changes only slightly, but the numerical representation changes by almost two pi.

**Q. If phases differing by two pi are physically equivalent, why does winding ambiguity matter?**

> They are equivalent for the same route. However, different model parameters can explain the same wrapped calibration data and predict different phases on a new route. The relevant question is whether the prediction transfers to unseen routes.

**Q. What was the numerical problem in the historical initializer?**

> The first long calibration route was close to the branch cut. A small perturbation could change the absolute integer convention and introduce a common offset into the linear initialization targets. This could change the starting parameters for the wrapped optimization.

**Q. How did the anchor-aware initializer address that problem?**

> The initializer chooses a cut-distant anchor from observed phases in each duration family and forms within-family phase differences. This cancels a common integer offset in the linear starting system. The candidate pool and final optimizer are kept unchanged. It doesn't remove every source of ambiguity.

## B-3.9. 복습 문제와 해설

1. $\theta=\pi+0.01$의 대표 위상과 정수 k는? → $-\pi+0.01,\ k=1$. 실제 상태는 연속적이다.
2. $\phi_1=\pi-0.01,\phi_2=-\pi+0.01$의 단순 차이와 circular error는? → $-2\pi+0.02$와 $+0.02$ rad. 단순 차이는 절단선의 좌표 효과를 포함한다.
3. 학습 경로의 위상 차이가 $2\pi k$라면 새 경로에서도 같은 예측인가? → 일반적으로 아니다. B-3.3의 새 경로는 $3\pi$ 차이이므로 원형 오차 크기가 $\pi$이다.
4. $[1,1,2]$와 $[0,0,1]$은 같은 상대 class인가? → 그렇다. 그렇지만 모든 경로의 물리적 모델이 동일하다고 주장할 수 없다.
5. 절단선에서 먼 anchor의 선택은 truth를 사용하는가? → 아니다. 관측 대표 위상의 절댓값이 가장 작은 경로를 고른다.
6. 공통 오프셋을 제거하면 모든 최적화가 성공하는가? → 아니다. 후보 class 누락, 경로별 오류, 연속 식별 문제, 유한 탐색과 최적화 한계가 남는다.

---

**실행 자료:** [단원별 계산 스크립트](code/B3_phase_wrapping.py) · [실행 안내](code/RUN.md) · [검증 기록](code/VERIFICATION.md).
