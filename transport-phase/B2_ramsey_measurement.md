# B-2. Ramsey 간섭과 측정 모델

**선행 지식 / Prerequisites:** [B-1](B1_larmor_phase.md), [Ramsey 요약](review/02_ramsey_wrapping.md)

**핵심 결론 / Takeaway:** 분석 펄스가 상대 위상을 점유확률로 바꾸며 count likelihood는 주기적이다.

**핵심 질문:** 이동 중 누적된 상대 위상을 어떻게 측정 확률로 바꾸는가? 네 분석 방향은 어떤 정보를 주며, 유한 샷 데이터의 Bernoulli 가능도는 왜 필요한가?

**원고 근거:** `pra_r7.pdf` Sec. II.B, III.A–B, III.E (pp. 2–4), Sec. IV 및 Fig. 5. 원고는 네 분석 위상, 고정된 source-conditioned readout center/amplitude/acceptance, wrapped Bernoulli NLL, 관측 위상 기반 초기화를 명시한다. 아래의 회전 행렬, 구체적 사분면 측정 각도 및 예제 수치는 교육용 표준 모형이다. 기초 유도와 교육 예제는 원본 구현과 구별한다. 후속 R8 확인에서 실제 구현의 부호·파라미터를 대조했다.

## B-2.1. 상대 위상을 직접 읽기 어려운 이유

두 직교 상태

$$
|\psi_1\rangle=\frac{|\uparrow\rangle+|\downarrow\rangle}{\sqrt2},
\qquad
|\psi_2\rangle=\frac{|\uparrow\rangle-|\downarrow\rangle}{\sqrt2}
$$

는 상대 위상이 각각 $0,\pi$이다. 하지만 z축 측정에서는 모두 $P_\uparrow=P_\downarrow=1/2$이다. 일반적인 상태 $(|\uparrow\rangle+e^{i\phi}|\downarrow\rangle)/\sqrt2$에서도 $|e^{i\phi}|^2=1$이다.

![같은 z축 점유 확률](figures/B2-01_same_populations.svg)

*그림 B2-1. 서로 직교하는 상태가 동일한 z축 측정 통계를 보인다.*

상대 위상이 원리상 측정 불가능하다는 뜻이 아니다. 다른 측정 기저를 사용하면 위상 정보를 얻을 수 있다. 실제 판독이 z축에 대응할 때, 회전 펄스로 그 기저를 바꾼다.

## B-2.2. Ramsey 시퀀스의 두 π/2 펄스

![Ramsey 펄스 시퀀스](figures/B2-02_ramsey_sequence.svg)

*그림 B2-2. 첫 펄스는 중첩을 만들고, 자유 진화(여기서는 이동 포함)에서 위상이 누적되고, 두 번째 분석 펄스로 위상을 점유 확률로 바꾼다.*

실험에서 ESR/EDSR 구동으로 스핀을 회전시킬 수 있다. 지금은 펄스가 이상적이며 자유 진화 동안 고정된 z축을 가정한다. 예시 초기 상태는 $|\uparrow\rangle$이다. 실제 초기화 에너지 순서 및 펄스 라벨을 그대로 옮긴 것은 아니다.

## B-2.3. 회전 행렬에서 Ramsey fringe 유도

$\sigma_y^2=I$를 이용하면

$$
R_y(\theta)=e^{-i\theta\sigma_y/2}
=\cos(\theta/2)I-i\sin(\theta/2)\sigma_y.
$$

첫 번째 펄스:

$$
R_y(\pi/2)|\uparrow\rangle
=\frac1{\sqrt2}\begin{pmatrix}1&-1\\1&1\end{pmatrix}
\begin{pmatrix}1\\0\end{pmatrix}
=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}.
$$

자유 진화에서는 $R_z(\phi)=\exp(-i\phi\sigma_z/2)$를 적용한다. 공통 위상을 제거한 결과는

$$
|\psi_2\rangle\sim\frac1{\sqrt2}
\begin{pmatrix}1\\e^{i\phi}\end{pmatrix}.
$$

두 번째 펄스를 $R_y(-\pi/2)$로 정하면

$$
|\psi_f\rangle\sim\frac12
\begin{pmatrix}1&1\\-1&1\end{pmatrix}
\begin{pmatrix}1\\e^{i\phi}\end{pmatrix}
=\frac12\begin{pmatrix}1+e^{i\phi}\\-1+e^{i\phi}\end{pmatrix}.
$$

따라서 Born rule로

$$
\boxed{P_\uparrow=\frac{|1+e^{i\phi}|^2}{4}=\frac{1+\cos\phi}{2}},
\qquad P_\downarrow=\frac{1-\cos\phi}{2}.
$$

![Ramsey 회전과 fringe](figures/B2-03_ramsey_evolution.svg)

*그림 B2-3. $\phi=\pi/3$인 예. 마지막 Bloch 벡터의 z 성분은 $\cos\phi$이며 y 성분은 $\sin\phi$이다. 그림은 투영이며 원고 실측값이 아니다.*

| $\phi$ | $P_\uparrow$ |
|---|---|
| 0 | 1 |
| $\pi/2$ | 0.5 |
| $\pi$ | 0 |
| $3\pi/2$ | 0.5 |
| $2\pi$ | 1 |

두 번째 펄스가 물리적으로 누적된 위상을 없애는 것이 아니다. 측정 기저를 바꾸어 위상 정보를 확률로 드러내는 것이다.

## B-2.4. 네 분석 방향과 atan2

단일 cosine 관측은 $\phi$와 $-\phi$를 구별하지 못한다. 예시 분석 방향 $\alpha$에서의 측정 연산자는

$$
M_\alpha=\cos\alpha\,\sigma_x+\sin\alpha\,\sigma_y.
$$

두 번째 펄스가 이 방향을 z축에 대응시키도록 설정하면

$$
P_\uparrow(\phi,\alpha)=\frac{1+\langle M_\alpha\rangle}{2}
=\frac{1+\cos(\phi-\alpha)}{2}.
$$

여기서 $\alpha$는 분석 **방향**의 각도로 정의했으며 실제 RF 펄스 위상은 장비 규약에 따라 부호 및 고정 오프셋이 다를 수 있다.

![네 방향과 cos/sin](figures/B2-04_quadratures.svg)

*그림 B2-4. 네 직교 방향의 측정으로 cosine 및 sine 성분을 추정한다.*

| $\alpha$ | $P_\uparrow$ |
|---|---|
| 0 | $(1+\cos\phi)/2$ |
| $\pi/2$ | $(1+\sin\phi)/2$ |
| $\pi$ | $(1-\cos\phi)/2$ |
| $3\pi/2$ | $(1-\sin\phi)/2$ |

반대 방향을 빼면

$$
C=P_0-P_\pi=\cos\phi,\qquad
S=P_{\pi/2}-P_{3\pi/2}=\sin\phi,
$$

$$
\boxed{\hat\phi=\operatorname{atan2}(S,C)}.
$$

atan2는 두 입력의 부호를 사용해 사분면을 판단한다. 보통 $[-\pi,\pi]$ 근처의 대표 위상을 반환하며 경계 포함 규약은 구현에 의존한다. 네 방향은 sine/cosine 성분을 구별하지만 $2\pi$ 정수 감김은 복원하지 못한다. $C=S=0$이면 방향 정보가 없다.

## B-2.5. 비이상적 판독 모델과 실제 원고의 측정 구조

공통 중심값 $a$와 진폭 $b\ge 0$을 사용하는 교육용 모형:

$$
\boxed{p(\phi,\alpha)=a+b\cos(\phi-\alpha)},\qquad
0\le a-b\le a+b\le1.
$$

![비이상적 Ramsey 신호](figures/B2-05_readout.svg)

*그림 B2-5. $a=0.5$, $b=0.35$와 이상적 신호의 비교. 실제 Paper 1 파라미터가 아니다.*

초기화·제어·판독 오류나 결맞음 감소 등이 중심 및 진폭에 영향을 줄 수 있다. 진폭 $b$는 peak-to-peak 차이 $2b$와 구별한다. 실제 contrast 정의는 문헌과 구현을 확인한다.

이때 $C=p_0-p_\pi=2b\cos\phi$, $S=p_{\pi/2}-p_{3\pi/2}=2b\sin\phi$이다. 공통 $a$는 차분에서 제거되고, $b>0$인 경우 atan2의 각도는 공통 스케일에 불변이다. 유한 샷에서는 추정 잡음이 있으며, 진폭이 낮으면 각도 추정이 불안정해진다. $b=0$이면 위상 정보가 없다. 분석 방향마다 readout 응답이 다르거나 acceptance가 상태에 의존하면 단순 상쇄를 가정할 수 없다.

**원고가 직접 명시한 사항:** Paper 1 Sec. II.B와 III.A는 공개 실험 자료에 근거한 판독 중심·진폭·acceptance 파라미터, 네 분석 위상, wrapped Bernoulli NLL을 사용한다. 경로별 관측값은 합성이다. 원고 Sec. III.E에서는 관측에서 얻은 wrapped phase로 기준점을 고른다. 정확한 분석 각도, 판독 수치, 위상 추정 세부 수식은 이번에 확인한 본문에 명시되어 있지 않으므로 위의 교육용 규약을 실제 코드의 구현이라고 주장하지 않는다.


**R8 소스 확인 보완 (2026-12-09):** `observation.py L166–210` (R8 source reference; access not assumed) 및 `route_generalization_frozen.yaml L60–67` (R8 source reference; access not assumed), `mixed_duration.py L308–317` (R8 source reference; access not assumed)을 확인했다. 실제 코드의 분석 펄스 규약은

$
p=a+b\cos(\theta+\phi_0+\alpha)
$

이다. 위 교육용 분석 방향의 $-\alpha$와 부호가 반대다. 분석 위상은 $0,\pi/2,\pi,3\pi/2$, 설정값은 $a=0.3858272448979184$, $b=0.1610013531531465$, acceptance fraction 0.27581이다. 설정 주석은 공개 CV-Ramsey trace fit에 근거한 scenario임을 명시한다. 직접 측정한 장치 값이나 이번에 upstream refit을 재현한 수치가 아니다.

실제 quadrature 추정은 $C=(p_0-p_{180})/(2b)$, $S=(p_{270}-p_{90})/(2b)$이며 $\widehat\phi=\operatorname{wrap}[\operatorname{atan2}(S,C)-\phi_0]$이다. 관측 셀이 빠졌거나 accepted count가 0이면 likelihood-grid estimator로 fallback한다. 이 추정은 초기화/평가용이지 최종 likelihood를 바꾸지 않는다. 위의 교육용 그림과 예시는 기존 분석 방향 규약으로 유지한다.

## B-2.6. 단일 샷에서 count likelihood까지

한 번의 **수락된(accepted)** 판독에서 결과를 $Y=1$ 또는 $0$으로 기록한다고 하자. 조건부 성공확률 $p$인 독립 Bernoulli 모형에서

$$
P(Y=y\mid p)=p^y(1-p)^{1-y}.
$$

한 관측 셀(특정 경로와 분석 위상)에서 $n$번의 수락된 측정 중 $k$번이 1이면, 조건부 count likelihood는

$$
P(k\mid n,p)=\binom nk p^k(1-p)^{n-k}.
$$

조합 계수는 모델 파라미터에 의존하지 않으므로 최적화에서 생략할 수 있다. 경로 $r$, 분석 방향 $j$의 counts를 $n_{rj}, k_{rj}$, 예측 확률을 $p_{rj}(\boldsymbol\beta)$로 쓰면

$$
\boxed{\mathcal L_{\rm NLL}(\boldsymbol\beta)
=-\sum_{r,j}\left[k_{rj}\log p_{rj}(\boldsymbol\beta)
+(n_{rj}-k_{rj})\log(1-p_{rj}(\boldsymbol\beta))\right]}.
$$

여기서 $\boldsymbol\beta$는 경로 위상을 예측하는 모델의 파라미터를 일반적으로 나타낸다. 예를 들어 교육용 $p_{rj}=a+b\cos[\phi_r(\boldsymbol\beta)-\alpha_j]$이다. 동일한 확률의 독립 accepted shots라는 가정에서 이 count 식은 shot-level Bernoulli NLL과 파라미터 독립 상수만 다르다. 상태 의존 수락 또는 상관 샷이면 별도 관측 모델이 필요하다.

**왜 단순 위상 최소제곱 대신 NLL인가?** 실제 관측은 각도가 아닌 이진 샷 또는 counts이다. 서로 다른 $n$과 $p$에서 측정 분율의 분산은 $p(1-p)/n$으로 다르고, 위상 추정에는 원형 경계가 있다. Wrapped likelihood는 원래 확률 모델에 맞춰 이 정보를 사용한다. atan2는 이해하기 쉬운 대표 위상 추정이지만 최종 통계 적합과 동일하다고 가정하지 않는다.

**Paper 1의 적합:** Sec. III.A는 wrapped Bernoulli NLL에 다섯 smooth correction 계수에 대한 ridge penalty를 추가하고 scale은 penalize하지 않는다고 명시한다. 정확한 정규화/계수는 코드를 확인하기 전 가정하지 않는다. 검증에서는 accepted shot당 Bernoulli NLL로 ridge strength를 선택한다. 최종 최적화 및 후보 초기화는 B-5–B-6에서 분석한다.

## B-2.7. Attempted shots와 accepted shots

- Attempted: 시도한 총 판독 횟수.
- Accepted: 관측 수락 기준을 통과한 횟수. $n$은 조건부 count likelihood의 분모이다.
- $k$: accepted 가운데 1로 기록된 횟수. 수락 실패를 스핀 다운 측정으로 간주하지 않는다.

원고 Sec. III.B의 mixed-duration 비교는 B3D/B3T에서 동일한 총 시도 샷 수 131072와 같은 관측 테이블을 사용한다. 장시간 전용 contextual 조건은 56개 관측 셀, mixed 조건은 92개이다. 동일 총 예산에서 명목상 셀당 시도 샷 수 비율은 $56/92=0.6087$이다. 따라서 long-only와 mixed를 직접 비교해 샷 효율을 주장할 수 없지만, 같은 mixed 관측을 공유한 B3D/B3T 비교에는 그 차이가 없다. 각 셀의 실제 accepted 수는 관측 및 배분 규칙에 따르므로 이 비율을 실제 개별 샷 수로 단정하지 않는다.

## B-2.8. Python 예제: 네 count에서 위상을 추정한다

교육용 $a=0.5,\ b=0.35,\ \phi=0.8$ rad, 분석 방향 $0,\pi/2,\pi,3\pi/2$ 및 각각 1000 accepted shots를 사용한다. $k$는 기대 count를 반올림한 값이며 실제 난수 실험 결과가 아니다.

| 분석 방향 | 확률 $p$ | 예제 count $k$ |
|---|---|---|
| 0 | 0.743847 | 744 |
| $\pi/2$ | 0.751075 | 751 |
| $\pi$ | 0.256153 | 256 |
| $3\pi/2$ | 0.248925 | 249 |

$C=0.488,\ S=0.502$이므로 atan2 위상은 약 0.799539 rad이다.

```python
import numpy as np
from scipy.special import xlogy
from scipy.optimize import minimize_scalar

# Educational quadrature convention; not the released fitter.
alpha = np.arange(4) * np.pi / 2
a, b = 0.5, 0.35
phi_true = 0.8
n = np.full(4, 1000)  # Accepted shots per analysis phase
p_true = a + b * np.cos(phi_true - alpha)
k = np.rint(n * p_true).astype(int)  # Rounded expected counts
q = k / n

# Quadrature estimate of the principal phase
C = q[0] - q[2]
S = q[1] - q[3]
phi_quad = np.arctan2(S, C)

# Count-weighted Bernoulli negative log likelihood
def nll(phi):
    p = a + b * np.cos(phi - alpha)
    return -np.sum(xlogy(k, p) + xlogy(n - k, 1 - p))

fit = minimize_scalar(nll, bounds=(-np.pi, np.pi), method='bounded')
print(k, phi_quad, fit.x)
assert abs(phi_quad - phi_true) < 0.002
assert np.isclose(nll(phi_true), nll(phi_true + 2*np.pi))
```

**실행 검증:** 동일한 예제 계산을 Python/NumPy/SciPy로 실행했다. 반올림 count는 [744, 751, 256, 249], quadrature estimate는 0.799538634987202 rad, bounded scalar optimizer는 0.7995405618126683 rad을 반환했다. NLL의 $2\pi$ 이동 불변성도 확인했다. 이 예제는 단일 위상·알려진 판독 파라미터의 교육용 계산이며 실제 Paper 1의 branch search, ridge, nuisance anchor, 최종 L-BFGS-B 적합을 재현하지 않는다. bounded scalar optimizer는 일반적인 다중 모드 likelihood에서 전역 최적을 보장하지 않는다.

## B-2.9. 다음 절과의 연결: 왜 winding이 필요한가?

모든 정수 $k$에서

$$
p(\phi+2\pi k,\alpha)=p(\phi,\alpha)
$$

이므로 단일 경로의 모든 분석 방향에 대한 count likelihood도 같은 값이다. 샷을 무한히 늘려도 이 대칭 자체는 사라지지 않는다. 여러 경로를 물리 모델로 연결하면 상대 감김을 제한할 수 있지만, 유일한 파라미터 복원이 보장되는 것은 아니다. 다음 B-3에서는 절단선, winding 정수, circular error 및 예측 전이 문제를 공부한다.

## B-2.10. 개념 질문과 해설

**Q. Why do you need two π/2 pulses in a Ramsey experiment?**

> The first pulse prepares a spin superposition. During free evolution or shuttling, the two spin components acquire a relative phase. The second pulse converts that phase into a population difference that we can read out.

**Q. Why use four analysis phases?**

> They give information about both the cosine and sine components of the phase. This helps determine the principal phase and its quadrant. But the measurement is still periodic, so it cannot determine the absolute winding number by itself.

**Q. Why use a Bernoulli likelihood rather than fitting the estimated phases directly?**

> Each accepted readout is binary. The likelihood works directly with the observed counts and the model's predicted probabilities, including the different shot counts. It also respects the periodic measurement model.

**Q. Are the route-level Ramsey observations measured data?**

> No. The benchmark uses a released Larmor-frequency profile and source-conditioned readout parameters. The route-level Ramsey observations were synthetic, so the results are a simulation benchmark, not a new device experiment.

## B-2.11. 복습 문제와 해설

1. 첫 펄스만 적용하고 z축 판독하면 왜 누적 위상이 관측되지 않는가? → 각 스핀 성분의 절댓값 제곱은 $1/2$이며 상대 위상이 사라진다. 분석 펄스로 측정 기저를 바꿔야 한다.
2. 같은 분석 방향에서 $\phi=\pi/3,-\pi/3$을 구별할 수 있는가? → cosine만으로는 불가능하다. sine에 민감한 분석 방향을 추가한다.
3. $\phi=0.8,\ \phi=0.8+2\pi$의 네 확률은 다른가? → 모두 같다. 단일 경로의 절대 감김은 이 관측만으로 식별되지 않는다.
4. $a$가 이동하더라도 공통 중심값이면 왜 차분에 영향을 주지 않는가? → 반대 방향의 확률에 같은 $a$가 들어가므로 차감 시 상쇄된다. 방향마다 다른 중심값을 가정하면 성립하지 않는다.
5. 각 셀의 accepted shot 수가 다를 때 왜 같은 비율의 관측이라도 통계적 정보량이 다를 수 있는가? → 분율의 표본 분산은 $p(1-p)/n$이다. NLL에서 counts가 가중치 역할을 한다.

**근거와 범위:** `pra_r7.pdf` Sec. II.B, III.A–B, III.E 및 IV.H. 일반 양자역학과 Bernoulli 통계에서 유도한 보충 설명, 예시 각도, 판독 수치, 그림 및 Python 예제는 교육용이다. 후속 R8 소스 대조로 부호 및 판독 설정을 확인했다. 원본 benchmark 전체 재실행은 하지 않았다. 기존 연구 릴리스와 원고를 변경하지 않았다.

---

**실행 자료:** [단원별 계산 스크립트](code/B2_ramsey_measurement.py) · [실행 안내](code/RUN.md) · [검증 기록](code/VERIFICATION.md).
