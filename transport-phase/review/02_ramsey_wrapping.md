# Ramsey 측정과 위상 감김 — 연구 요약

**선행 지식 / Prerequisites:** [이동 위상](01_spin_phase.md)

**핵심 결론 / Takeaway:** Ramsey 분석 방향과 winding ambiguity를 구별한다.

개념과 계산을 복습하기 위한 요약 노트. 그림 및 수치는 교육용 예제와 연구 보고값을 구별한다.

## 1. 왜 위상을 직접 측정할 수 없는가?

$$
|\psi\rangle=\frac{|\uparrow\rangle+e^{i\phi}|\downarrow\rangle}{\sqrt2}.
$$

이 상태를 z축 기준으로 바로 측정하면 각 진폭의 절댓값 제곱을 얻습니다.

$$
P_\uparrow=P_\downarrow=\frac12.
$$

문제는 상대 위상이 어떤 값이든 이 확률이 동일하다는 것입니다.


![02 z projection](figures/02_z_projection.svg)

*세 상태의 방향은 다르지만 z축 측정 확률은 모두 50%입니다.*


그렇다면 다른 방향에서 측정하면 어떨까요?

x축의 고유상태 $|+x\rangle=(|\uparrow\rangle+|\downarrow\rangle)/\sqrt2$를 이용하면

$$
P_{+x}=|\langle+x|\psi\rangle|^2
=\left|\frac{1+e^{i\phi}}{2}\right|^2
=\frac{1+\cos\phi}{2}.
$$

이제 측정 확률이 상대 위상에 따라 달라집니다. **위상 정보를 측정 가능한 확률 정보로 변환한 것입니다.**

## 2. 실제로 어떻게 측정 방향을 바꾸는가?

일반적인 Ramsey 실험은 두 번의 $\pi/2$ pulse를 사용합니다.


![02 ramsey wrapping](figures/02_ramsey_wrapping.svg)

*첫 펄스는 중첩을 준비하고 두 번째 펄스는 위상을 z축 판독 확률로 바꿉니다. 확률은 주기적입니다.*


| 단계 | 역할 |
|---|---|
| Initialization | 초기 스핀 상태 준비 |
| 첫 번째 $\pi/2$ pulse | 두 스핀 상태의 중첩 생성 |
| Free evolution | 이동 중 상대 위상 누적 |
| 두 번째 $\pi/2$ pulse | 측정하려는 방향의 성분을 z축으로 옮김 |
| Readout | 최종 스핀 상태 판독 |

같은 실험을 여러 번 반복합니다. 예를 들어 1,000회 중 750회 spin-up이면 추정 확률은 0.75입니다. 실제 참 확률이 0.75라고 해서 항상 정확히 750회가 나오는 것은 아닙니다.

### 분석 위상이 네 개면 펄스를 네 번 더 쏘는가?

아닙니다. 각 분석 위상마다 독립적으로 처음부터 Ramsey 실험을 반복합니다. 한 번의 실험에는 기본적으로 두 개의 $\pi/2$ pulse만 필요합니다.


![02 four sequences](figures/02_four_sequences.svg)

*네 분석 위상은 네 개의 별도 측정 설정입니다. 각 행을 독립적으로 반복합니다.*


분석 위상 $\alpha$는 적도면에서 어느 방향의 성분을 읽을지 정합니다. 여기서는

$$
|+_\alpha\rangle=\frac{|\uparrow\rangle+e^{i\alpha}|\downarrow\rangle}{\sqrt2},
\qquad
P_\alpha=\frac{1+\cos(\phi-\alpha)}{2}
$$

라는 관례를 사용합니다.

**측정 방향과 실제 펄스 회전축은 서로 다릅니다.** 예를 들어 +x 방향의 상태를 +z 방향으로 옮기려면 y축을 중심으로 회전시켜야 합니다.


![02 analysis rotation](figures/02_analysis_rotation.svg)

*이 부호 관례에서 y축 −π/2 회전이 +x를 +z로 옮깁니다.*


첫 pulse를 $R_y(+\pi/2)$로 두고 최종 spin-up을 판독하면 다음 표가 위 확률식과 일치합니다. $R_j(\theta)$는 j축 주위의 $\theta$ 회전을 뜻합니다.

| 분석 위상 | 측정 방향 | 두 번째 pulse |
|---|---|---|
| $0$ | $+x$ | $R_y(-\pi/2)$ |
| $\pi/2$ | $+y$ | $R_x(+\pi/2)$ |
| $\pi$ | $-x$ | $R_y(+\pi/2)$ |
| $3\pi/2$ | $-y$ | $R_x(-\pi/2)$ |

실제 장비의 구동 위상은 기준과 부호 관례에 따라 다르게 표기될 수 있습니다. 이 표는 실제 연구 구현을 확인한 결과가 아닙니다.

### P에서 A와 C는 무엇인가?

이상적 확률은 $P_\alpha=0.5+0.5\cos(\phi-\alpha)$입니다.

현실에서는 불완전한 초기화나 결맞음 감소, 판독 오류 등으로 확률이 0에서 1까지 완전히 진동하지 않을 수 있습니다.

$$
\boxed{P_\alpha=A+C\cos(\phi-\alpha)}
$$

A는 진동의 중심(center), C는 중심에서 극값까지의 진폭(amplitude)입니다. 이상적으로 A=C=0.5입니다.

예를 들어 A=0.5, C=0.3이면 최소 확률은 0.2, 최대 확률은 0.8입니다. Peak-to-peak는 0.6입니다.


![02 fringe](figures/02_fringe.svg)

*회색은 이상적 Ramsey fringe, 파란색은 진폭이 감소한 예시입니다.*


확률이 0과 1 사이에 있도록 A와 C를 정합니다. 진폭이 줄어도 cosine의 주기성은 그대로입니다. Paper 1은 공개 실험 자료에 근거한 중심값, 진폭, 측정 채택률(acceptance)을 사용합니다. 실제 수치와 likelihood 구현은 심화 단원에서 공부합니다.

## 3. 왜 여러 분석 위상을 사용하는가?

$\cos\phi=\cos(-\phi)$이므로 x축 측정만 하면 +φ와 −φ를 구별할 수 없습니다. y축 측정까지 하면 $\sin\phi$의 부호를 알아낼 수 있습니다.


![02 measurement axes](figures/02_measurement_axes.svg)

*x 성분은 같지만 y 성분은 반대인 두 상태. 두 방향의 정보를 얻으면 원 위의 방향을 구할 수 있습니다.*


| 분석 위상 | 이상적인 측정 확률 |
|---|---|
| $0$ | $(1+\cos\phi)/2$ |
| $\pi/2$ | $(1+\sin\phi)/2$ |
| $\pi$ | $(1-\cos\phi)/2$ |
| $3\pi/2$ | $(1-\sin\phi)/2$ |

따라서

$$
P_0-P_\pi=\cos\phi,\qquad P_{\pi/2}-P_{3\pi/2}=\sin\phi.
$$

두 성분으로부터 원 위의 방향을 구하는 함수가 atan2입니다. 실제 측정에서는 유한한 측정 횟수 때문에 이 값에도 오차가 있습니다.

## 4. 그래도 알 수 없는 것 — Phase wrapping

원 위의 최종 방향을 알더라도 몇 바퀴 회전했는지는 알 수 없습니다.

$$
\cos(\phi+2\pi k)=\cos\phi,\qquad
\sin(\phi+2\pi k)=\sin\phi.
$$

$k$는 정수입니다. 예를 들어 90°, 450°, 810°의 최종 상태는 같습니다.


![02 winding](figures/02_winding.svg)

*회전 횟수는 다르지만 마지막 스핀 방향과 모든 Ramsey 측정 확률은 동일합니다.*


대표 위상(wrapped phase)을 $[-\pi,\pi)$ 범위로 정하면

$$
\hat\phi=\operatorname{wrap}(\phi)=(\phi+\pi)\bmod 2\pi-\pi.
$$

실제 누적 위상은 $\phi=\hat\phi+2\pi k$입니다. 여기서 k를 winding integer라고 부릅니다.

| 용어 | 뜻 |
|---|---|
| Unwrapped phase | 누적 위상 |
| Wrapped phase | 한 주기 구간으로 표현한 대표 위상 |
| Winding integer | 대표 위상에 더한 2π의 정수배 k |
| Phase unwrapping | 관측과 여러 경로의 관계를 이용해 누적 위상을 추정하는 과정 |

### Branch cut은 물리적 불연속인가?

실제 위상이 $\pi-0.02$에서 $\pi+0.02$로 변했다고 합시다. 실제 변화는 +0.04 rad입니다.

그런데 두 번째 값을 대표 구간 안에 넣으려면 $2\pi$를 빼야 하므로 $-\pi+0.02$가 됩니다.

대표 위상의 숫자만 거의 $2\pi$만큼 점프했습니다. 원 위의 스핀 방향은 조금만 변했습니다.


![02 branch cut](figures/02_branch_cut.svg)

*왼쪽은 원 위의 작은 변화, 오른쪽은 대표 위상의 수치적 점프입니다. 각도는 가독성을 위해 과장한 모식도입니다.*


자동차가 179°에서 181°로 방향을 바꾸었는데 이를 −179°로 표기했다고 해서 358° 회전한 것이 아닌 것과 같습니다.

## 5. 어차피 2π 차이는 같은 상태인데 왜 연구할까?

$$
|\psi(\phi+2\pi)\rangle=|\psi(\phi)\rangle.
$$

같은 경로에서 정확히 2π 차이가 나는 두 위상은 스핀 상태가 동일합니다. Virtual Z 보정도 마찬가지입니다. 단일 큐비트의 무조건부 $R_z$ 회전에서는 $R_z(\theta+2\pi)=-R_z(\theta)$이지만 전체 부호는 global phase이므로 관측 결과가 같습니다.

문제는 **그 위상을 이용해 새 경로의 위상을 예측하는 모델을 만들 때** 발생합니다.

간단한 모델 $\phi(L)=\gamma L$에서 길이 1인 보정 경로의 실제 위상이 $\pi/2$라고 합시다. 두 모델 모두 같은 Ramsey 측정을 설명할 수 있습니다.

| | 참 모델 A | 다른 모델 B |
|---|---:|---:|
| Scale $\gamma$ | $\pi/2$ | $5\pi/2$ |
| 보정 경로 L=1 | $\pi/2$ | $5\pi/2$ |
| 새 경로 L=0.5 | $\pi/4$ | $5\pi/4$ |

보정 경로에서는 2π 차이지만 새 경로에서는 π 차이입니다. 이때는 물리적 위상 및 virtual Z 보정에 문제가 생길 수 있습니다.


![02 transfer error](figures/02_transfer_error.svg)

*두 모델은 보정 경로에서 구별되지 않지만 새 경로에서는 서로 다른 위상을 예측합니다.*


이것이 Paper 1이 관측한 경로의 위상만 맞추지 않고 새로운 경로의 예측을 평가하는 이유입니다. 실제 Fig. 1(b)는 첫 long route의 nominal wrapped phase가 branch cut에 가깝다는 점을 보여 줍니다. 1.3에서 이 문제가 초기화에 어떻게 영향을 미치는지 공부합니다.

## 6. 직접 확인

다음은 실제 연구 코드가 아닌 학습용 코드이다. 실행 전에 출력이 어떻게 될지 예상해 본다.

```python
import numpy as np

phi = np.array([np.pi / 2, 5 * np.pi / 2])
wrapped = (phi + np.pi) % (2 * np.pi) - np.pi
p_x = (1 + np.cos(phi)) / 2
p_y = (1 + np.sin(phi)) / 2

print(wrapped)
print(p_x)
print(p_y)
```


## 연습문제와 해설

1. z축 판독에서 상대 위상을 알 수 없는 이유는? — 진폭의 절댓값 제곱만 관측한다. 두 번째 $\pi/2$ pulse는 적도 방향 정보를 z축 확률로 변환한다.
2. 이상적인 $\phi=\pi/3$에서 $P_0,P_\pi$는? — $3/4,1/4$. $-\pi/3$도 같다. $\alpha=\pi/2$ 측정은 sine 부호를 구별한다 (minus-alpha 규약).
3. $5\pi/2,-3\pi/2$의 representative phase와 winding? — 모두 $\pi/2$, winding은 1과 -1. 최종 상태의 주기적 판독으로 구별하지 못한다.
4. $\pi-0.01$에서 $\pi+0.01$로 이동하면? — 대표 위상은 $\pi-0.01$에서 $-\pi+0.01$로 바뀌지만 실제 변화량은 0.02 rad이다. 새 경로에서 예측 차이가 $2\pi$ 정수배가 아닐 때 상태 예측이 달라질 수 있다.

심화: [B-2](../B2_ramsey_measurement.md), [B-3](../B3_phase_wrapping.md).

