# Ramsey 측정과 위상 감김 — 연구 요약

**선행 지식 / Prerequisites:** [이동 위상](01_spin_phase.md)

**핵심 질문:** 같은 free evolution에서 분석 펄스만 바꾸어 어떻게 상대 위상을 추정하는가?

**핵심 결론 / Takeaway:** 같은 nominal $\phi$를 반복 준비하고 분석 펄스로 z 판독 확률을 바꾼다. 그 결과는 원 위의 방향을 알려 주지만 winding까지 결정하지는 못한다.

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

일반적인 Ramsey 실험에서는 두 번의 $\pi/2$ pulse를 사용한다. 장치의 판독 기준은 그대로 z축에 두고, 두 번째 펄스로 위상 정보를 판독 확률로 바꾼다.

![Ramsey pulse sequence and periodic probability](figures/02_ramsey_wrapping.svg)

| 단계 | 역할 |
|---|---|
| Initialization | 초기 상태 $|\uparrow\rangle$ 준비 |
| 첫 번째 $\pi/2$ pulse | 적도면의 중첩 상태 준비 |
| Free evolution | 동일한 이동 경로와 시간에서 상대 위상 $\phi$ 누적 |
| 두 번째 $\pi/2$ pulse | 분석 위상 $\alpha$에 따라 회전축 선택 |
| Readout | 회전 후 상태를 z-basis에서 한 번 판독 |

### 2.1. 어떤 위상이 고정되고 어떤 위상이 바뀌는가?

동일한 route, duration, 기준 주파수와 이상적인 제어 조건에서 **free evolution의 nominal phase $\phi$는 모든 분석 설정에서 같고, 각 shot에서 다시 준비된다.** 분석 위상을 바꾸기 위해 이동 시간이나 경로를 바꾸는 것은 아니다.

- $\phi$: free evolution에서 얻는 상대 위상 (추정 대상). 경로 또는 시간이 달라지면 일반적으로 달라진다.
- $\alpha$: 실험자가 선택하는 분석 방향 (알려진 제어 설정).
- $\hat\phi$: 반복 판독 결과로부터 얻는 대표 위상 추정값.

네 분석 위상은 한 shot 안에 연속하여 적용하는 네 펄스가 아니다. 각각 초기화부터 다시 시작하는 네 측정 설정이다. 실제 장치에서는 shot-to-shot noise, drift 등으로 $\phi_j=\phi_{\rm nominal}+\delta\phi_j$가 달라질 수 있고, 네 설정의 통계적 조건이 같도록 실험을 설계해야 한다. 위상 변동이 있다면 quadrature는 일반적으로 $\mathbb E[e^{i\phi_j}]$의 성분을 읽으며, 그 argument가 항상 위상의 산술평균인 것은 아니다. Paper 1의 nominal 합성 benchmark에서는 같은 route와 realization의 truth phase를 고정한 count model을 사용한다.

![Four independent Ramsey settings](figures/02_four_sequences.svg)

*각 행은 독립 반복 실험이다. 첫 pulse와 nominal free evolution은 고정하고 두 번째 pulse의 축을 바꾼다.*

### 2.2. 오른손 좌표계와 양자 회전 규약

이 단원 전체에서 $+\!z$는 $|\uparrow\rangle$, $-\!z$는 $|\downarrow\rangle$로 두며, $x\times y=z$인 오른손 좌표계를 사용한다. 양자 회전은 active rotation으로

$$
R_j(\theta)=e^{-i\theta\sigma_j/2}
$$

라고 정의한다. 양의 축 끝에서 원점을 보면 양의 회전은 반시계 방향이다. 따라서 $R_x(+\pi/2):+y\to+z$, $R_y(+\pi/2):+z\to+x$, $R_z(+\pi/2):+x\to+y$이다. 반대쪽에서 보면 화면상 회전 방향도 반대로 보인다.

Bloch vector $\mathbf r=(\langle\sigma_x\rangle,\langle\sigma_y\rangle,\langle\sigma_z\rangle)$에는 다음의 오른손 회전행렬이 작용한다. 양자 연산자 $R_j$와 3D 회전행렬 $\mathcal R_j$를 구분한다.

$$
\begin{aligned}
\mathcal R_x(t)&=\begin{pmatrix}1&0&0\\0&\cos t&-\sin t\\0&\sin t&\cos t\end{pmatrix},\\
\mathcal R_y(t)&=\begin{pmatrix}\cos t&0&\sin t\\0&1&0\\-\sin t&0&\cos t\end{pmatrix},\\
\mathcal R_z(t)&=\begin{pmatrix}\cos t&-\sin t&0\\\sin t&\cos t&0\\0&0&1\end{pmatrix}.
\end{aligned}
$$

![Right-handed three-dimensional Bloch spheres for initialization, preparation and free evolution](figures/02_bloch_preparation_right_hand.svg)

*그림 2-A. 모든 구의 관찰 방향은 동일하다(원점에서 관찰자 방향 $(4,4,3)$). 화면의 오른쪽·위쪽 단위벡터를 각각 $\mathbf e_{\rm right},\mathbf e_{\rm up}$으로 두면 $\mathbf e_{\rm right}\times\mathbf e_{\rm up}=\hat{\mathbf n}_{\rm camera}$이다. +x는 왼쪽 아래, +y는 오른쪽 아래, +z는 위쪽에 투영된다. 주황색 곡선은 화면에서 임의로 그린 화살표가 아니라 오른손 3D 회전으로 계산한 실제 벡터 끝점의 궤적이다.*

예를 들어 초기 Bloch vector $(0,0,1)$에 $R_y(+\pi/2)$를 적용하고, 이어 $R_z(+\phi)$를 적용하면

$$
(0,0,1)\xrightarrow{\mathcal R_y(+\pi/2)}(1,0,0)
\xrightarrow{\mathcal R_z(\phi)}(\cos\phi,\sin\phi,0).
$$

Spinor로도 동일하다. $R_z(\phi)|+x\rangle$에서 global phase를 제거하면 $(|\uparrow\rangle+e^{i\phi}|\downarrow\rangle)/\sqrt2$가 된다. 여기서 signed $\phi$는 선택한 rotating-frame Hamiltonian의 부호 규약에 따른다. 양의 $f_L$ 크기만으로 모든 실험의 signed 회전 방향을 단정하지 않는다.

### 2.3. 분석 방향과 분석 펄스는 어떻게 다른가?

적도면의 분석 방향을 $\mathbf n_\alpha=(\cos\alpha,\sin\alpha,0)$라고 하자. 분석 방향에 해당하는 고유상태는

$$
|+_\alpha\rangle=\frac{|\uparrow\rangle+e^{i\alpha}|\downarrow\rangle}{\sqrt2}.
$$

두 번째 펄스 $U_\alpha$는 $\mathbf n_\alpha$를 $+z$로 보내는 회전이다. 이 단원의 minus-alpha 규약에서는 회전축이 $\mathbf n_\alpha\times\hat{\mathbf z}=(\sin\alpha,-\cos\alpha,0)$이고, 이 축 주위로 $+\pi/2$ 회전한다.

| 분석 위상 $\alpha$ | 읽는 성분 | 두 번째 pulse $U_\alpha$ |
|---|---|---|
| $0$ | $+x$ | $R_y(-\pi/2)$ |
| $\pi/2$ | $+y$ | $R_x(+\pi/2)$ |
| $\pi$ | $-x$ | $R_y(+\pi/2)$ |
| $3\pi/2$ | $-y$ | $R_x(-\pi/2)$ |

**측정 방향은 두 번째 펄스의 회전축과 다르며, 별도의 중간 x/y 측정은 없다.** 실제 과정은 $\rho\to U_\alpha\rho U_\alpha^\dagger$라는 coherent rotation 후 z readout이다. 이상적인 경우

$$
\begin{aligned}
P_\alpha&=\operatorname{Tr}(|\uparrow\rangle\langle\uparrow|U_\alpha\rho U_\alpha^\dagger)\\
&=\operatorname{Tr}(|+_\alpha\rangle\langle+_\alpha|\rho)\\
&=\frac{1+\mathbf n_\alpha\cdot\mathbf r}{2}
=\frac{1+\cos(\phi-\alpha)}{2}.
\end{aligned}
$$

즉, x/y-basis에서 직접 projective measurement한 것과 **확률이 동등**하다는 의미이지, 먼저 x/y 고유상태로 붕괴하고 그 상태에 펄스를 적용한다는 실험 순서가 아니다. 마지막 spin readout 한 번에 결과가 하나씩 얻어진다. 실제 readout이 완전한 projective measurement인지와 post-measurement state가 유지되는지는 장비 구현에 따라 다르다.

### 2.4. 계산 예제: 동일한 $\phi=+\pi/3$에서 네 가지 분석 펄스

첫 pulse를 $R_y(+\pi/2)$, free evolution을 $R_z(+\pi/3)$로 두면, 네 분석 설정 모두 두 번째 펄스 직전의 이상적인 상태는

$$
\mathbf r=\left(\frac12,\frac{\sqrt3}{2},0\right).
$$

**$\alpha=0$: $R_y(-\pi/2)$를 적용한다.**

$$
\mathbf r'_0=
\begin{pmatrix}0&0&-1\\0&1&0\\1&0&0\end{pmatrix}
\begin{pmatrix}1/2\\\sqrt3/2\\0\end{pmatrix}
=\begin{pmatrix}0\\\sqrt3/2\\1/2\end{pmatrix}.
$$

회전 후에는 yz 평면에 있는 순수 상태이며, +z에서 잰 극각은 $60^\circ$이다. 이 상태를 바로 z-basis에서 판독한다. $P_\uparrow=(1+r'_z)/2=\cos^2(60^\circ/2)=3/4$. 펄스 전에 +x 또는 -x로 붕괴하지 않는다.

**$\alpha=\pi/2$: $R_x(+\pi/2)$를 적용한다.**

$$
\mathbf r'_{\pi/2}=
\begin{pmatrix}1&0&0\\0&0&-1\\0&1&0\end{pmatrix}
\begin{pmatrix}1/2\\\sqrt3/2\\0\end{pmatrix}
=\begin{pmatrix}1/2\\0\\\sqrt3/2\end{pmatrix}.
$$

회전 후 xz 평면에 있으며 극각은 $30^\circ$이다. 같은 z-basis에서 $P_\uparrow=(1+\sqrt3/2)/2=(2+\sqrt3)/4\simeq0.933013$을 얻는다.

![Four three-dimensional right-handed Bloch spheres showing the second pulses](figures/02_bloch_analysis_right_hand.svg)

*그림 2-B. 모든 패널에 같은 3D 카메라와 같은 free-evolution vector를 사용한다. 회색 점선은 펄스 전 상태, 주황색은 계산된 회전 경로, 파란색은 펄스 후이자 판독 직전의 상태, 녹색은 z 성분이다. 벡터는 중간 측정 없이 연속적으로 회전한다.*

| $\alpha$ | 회전 후 Bloch vector | 극각 | $P_\uparrow$ | 1,000 shot 중 ↑ 기대 횟수 |
|---|---|---:|---:|---:|
| $0$ | $(0,\sqrt3/2,1/2)$ | $60^\circ$ | 0.750000 | 750 |
| $\pi/2$ | $(1/2,0,\sqrt3/2)$ | $30^\circ$ | 0.933013 | 933.013 |
| $\pi$ | $(0,\sqrt3/2,-1/2)$ | $120^\circ$ | 0.250000 | 250 |
| $3\pi/2$ | $(1/2,0,-\sqrt3/2)$ | $150^\circ$ | 0.066987 | 66.987 |

기대 횟수는 실제 측정된 정수 count가 아니다. 이상적인 독립 shot이라면 $K_\alpha\sim\operatorname{Binomial}(N_\alpha,P_\alpha)$이고, $K_\alpha/N_\alpha$로 확률을 추정한다. 1,000번 반복하더라도 750회가 반드시 나오는 것은 아니다.

### 2.5. 장비에서는 분석 위상을 어떻게 설정하는가?

공명하는 이상적 rotating frame에서 ESR/EDSR 구동을 다음 규약으로 표현할 수 있다.

$$
H_{\rm drive}=\frac{\hbar\Omega}{2}
(\cos\beta\,\sigma_x+\sin\beta\,\sigma_y).
$$

Pulse area $\Omega\tau=\pi/2$는 회전각, 구동 위상 $\beta$는 적도면 회전축을 정한다. 이 규약과 위의 측정 방향 정의에서는 두 번째 펄스의 $\beta=\alpha-\pi/2$이다. 첫 펄스의 축을 +y로 고정했으므로 그 구동 위상은 $\pi/2$이다. 실제 제어기는 microwave/IQ 신호의 상대 위상 또는 frame update를 통해 축을 구현할 수 있다. **$\alpha$는 사후에만 사용하는 숫자가 아니라, 분석 펄스 선택을 위해 설정하는 제어량**이다. 장치의 구동 위상 기준, LO convention 및 판독 라벨에 따라 실제 설정값은 달라진다. 이 그림과 표는 특정 QuTech 장비 waveform의 검증 결과가 아니다.

### 2.6. 이상적 확률의 중심 A와 진폭 C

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

따라서 $\hat\phi=\operatorname{atan2}(P_{\pi/2}-P_{3\pi/2},P_0-P_\pi)$로 대표 위상을 얻는다. 위의 $60^\circ$ 예제에서는 $\operatorname{atan2}(\sqrt3/2,1/2)=\pi/3$이다. $A,C$가 네 설정에 공통이고 $C>0$이면 각 차를 $2C$로 나누어 quadrature를 얻을 수 있다. 실제 측정에서는 유한 count의 오차 때문에 추정 위상이 달라진다. 두 quadrature가 모두 0이면 방향은 정의되지 않는다.

### Paper 1 구현의 부호 규약

여기까지는 $P_\alpha=A+C\cos(\phi-\alpha)$라는 교육용 규약이다. [B-2](../B2_ramsey_measurement.md)의 R8 observation model은 $p_\alpha=A+C\cos(\theta+\phi_0+\alpha)$를 사용한다. 이때 $P_0-P_\pi=2C\cos(\theta+\phi_0)$, $P_{3\pi/2}-P_{\pi/2}=2C\sin(\theta+\phi_0)$이다. 따라서 sine 차분의 순서가 반대이며, 복원된 phase에는 공통 readout phase $\phi_0$가 포함된다. $\theta$를 구하려면 해당 offset을 고려해야 한다. 단순한 부호 전환을 실제 장치 펄스의 확인 결과로 해석하지 않는다. Paper 1에서 route-level Ramsey counts는 공개 실험 기반 조건을 사용하여 생성한 합성 관측이다.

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


이것이 Paper 1이 관측한 경로의 위상만 맞추지 않고 새로운 경로의 예측을 평가하는 이유입니다. 실제 Fig. 1(b)는 첫 long route의 nominal wrapped phase가 branch cut에 가깝다는 점을 보여 줍니다. [다음 요약 단원](03_constraints_initialization.md)에서 이 문제가 초기화에 어떻게 영향을 미치는지 다룬다.

## 6. 직접 확인

3D 그림 및 회전/확률 검산은 [재생성 스크립트](generate_ramsey_bloch.mjs)로 수행할 수 있다. [실행 및 출처 기록](FIGURE_SOURCES.md)을 참고한다. 다음은 winding 불변성을 확인하는 별도의 학습용 코드이다. 실행 전에 출력이 어떻게 될지 예상해 본다.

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


## 7. 연습문제와 해설

0. 같은 route에서 분석 위상을 0°에서 90°로 바꾸면 free evolution도 바뀌는가? — 이상적인 동일 조건에서는 바뀌지 않는다. 두 번째 pulse를 바꾸며, 실제 shot별 noise는 별도이다. 중간 x/y 측정은 없다.
1. z축 판독에서 상대 위상을 알 수 없는 이유는? — 진폭의 절댓값 제곱만 관측한다. 두 번째 $\pi/2$ pulse는 적도 방향 정보를 z축 확률로 변환한다.
2. 이상적인 $\phi=\pi/3$에서 네 분석 확률과 회전 후 좌표는? — 2.4절 표 참조. $P_0,P_\pi$는 $-\pi/3$에서도 같지만 $P_{\pi/2},P_{3\pi/2}$가 서로 바뀐다. 오른손 규약의 양의 $R_z$는 +x에서 +y 방향이다.
3. $5\pi/2,-3\pi/2$의 representative phase와 winding? — 모두 $\pi/2$, winding은 1과 -1. 최종 상태의 주기적 판독으로 구별하지 못한다.
4. $\pi-0.01$에서 $\pi+0.01$로 이동하면? — 대표 위상은 $\pi-0.01$에서 $-\pi+0.01$로 바뀌지만 실제 변화량은 0.02 rad이다. 새 경로에서 예측 차이가 $2\pi$ 정수배가 아닐 때 상태 예측이 달라질 수 있다.

심화: [B-2](../B2_ramsey_measurement.md), [B-3](../B3_phase_wrapping.md).

