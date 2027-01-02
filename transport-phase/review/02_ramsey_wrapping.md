# Ramsey 측정과 위상 감김 — 연구 요약

**선행 지식 / Prerequisites:** [이동 위상](01_spin_phase.md)

**핵심 질문:** 같은 free evolution에서 분석 펄스만 바꾸어 어떻게 상대 위상을 추정하는가?

**핵심 결론 / Takeaway:** 분석 펄스로 펄스 전 Bloch vector의 성분을 z 판독 확률로 변환합니다. 이 확률로 상대 위상의 대표값을 추정할 수 있지만, 회전 횟수(winding)는 단독으로 결정할 수 없습니다.

개념과 계산을 복습하기 위한 요약 노트. 그림 및 수치는 교육용 예제와 연구 보고값을 구별한다.

## 1. 왜 위상을 직접 측정할 수 없는가?

```math
|\psi\rangle=\frac{|\uparrow\rangle+e^{i\phi}|\downarrow\rangle}{\sqrt{2}}
```

이 상태를 z축 기준으로 바로 측정하면 각 진폭의 절댓값 제곱을 얻습니다.

```math
P_{\uparrow}=P_{\downarrow}=\frac{1}{2}
```

문제는 상대 위상이 어떤 값이든 이 확률이 동일하다는 것입니다.

![02 z projection](figures/02_z_projection.svg)

*세 상태의 방향은 다르지만 z축 측정 확률은 모두 50%입니다.*

그렇다면 이론적으로 다른 방향에서 측정하면 어떨까요?

x축의 양의 고유상태는 다음과 같습니다.

```math
|+x\rangle=\frac{|\uparrow\rangle+|\downarrow\rangle}{\sqrt{2}}
```

이 방향으로 projective measurement를 한다고 가정하면 +x 결과의 확률은 다음과 같습니다.

```math
P_{+x}=|\langle+x|\psi\rangle|^2=\left|\frac{1+e^{i\phi}}{2}\right|^2
```

```math
P_{+x}=\frac{1+\cos\phi}{2}
```

이제 측정 확률이 상대 위상에 따라 달라집니다. **위상 정보를 측정 가능한 확률 정보로 변환한 것입니다.** 실제 Ramsey 실험에서는 중간 x축 측정이 아니라 두 번째 펄스와 마지막 z 판독으로 이 확률을 구현합니다. 그 과정은 2절에서 설명합니다.

## 2. 실제로 어떻게 측정 방향을 바꾸는가?

일반적인 Ramsey 실험에서는 두 번의 π/2 pulse를 사용합니다. 장치의 판독 기준은 z축으로 유지하고, 두 번째 펄스의 회전축을 바꾸어 free evolution에서 누적된 위상을 판독 확률로 변환합니다.

![02 ramsey wrapping](figures/02_ramsey_wrapping.svg)

| 단계 | 역할 |
|---|---|
| Initialization | 초기 스핀 상태 준비 |
| 첫 번째 π/2 pulse | +x 방향의 중첩 상태 준비 (이 단원의 규약) |
| Free evolution | 이동 중 상대 위상 φ 누적 |
| 두 번째 π/2 pulse | 분석 위상 α에 따라 회전축 선택 |
| Readout | 회전이 끝난 상태를 z-basis에서 판독 |

### 2.1. 분석 위상이 네 개면 free evolution도 네 가지인가?

아닙니다. 같은 경로, 이동 시간, 첫 펄스, 기준 주파수를 사용하는 이상적인 실험에서는 **free evolution 직후의 상태와 누적 위상 φ가 네 분석 설정에서 모두 같습니다.** 한 shot에서는 초기화 → 첫 펄스 → free evolution → 두 번째 펄스 → z 판독을 한 번씩 수행합니다. 다음 shot에서는 다시 초기화합니다.

![02 four sequences](figures/02_four_sequences.svg)

*각 행은 처음부터 반복하는 독립적인 측정 설정입니다. 분석 위상 α를 바꿀 때에는 두 번째 펄스만 바꿉니다.*

실제 장치에서는 자기장 요동, charge noise, drift 등으로 shot마다 누적 위상이 달라질 수 있습니다. 따라서 nominal phase가 같다는 것과 실제 shot의 phase가 항상 같다는 것은 다릅니다. 네 설정을 비교할 때에는 다른 제어 조건과 위상 변동의 통계가 같다는 가정이 필요합니다. Paper 1의 nominal 합성 count model에서는 같은 경로와 realization의 truth phase를 분석 설정에 공통으로 사용합니다. 실제 위상 변동이 있다면, 이상적인 동일 판독 조건에서 반복 실험의 quadrature는 평균 cosine과 평균 sine을 추정합니다. 이 두 값으로 얻는 방향은 위상의 원형 평균 방향이며, 일반적인 산술평균과는 다를 수 있습니다.

### 2.2. 오른손 좌표계에서 첫 펄스와 free evolution

이 단원의 규약은 +z = |↑⟩, −z = |↓⟩이며, 오른손 좌표계(x × y = z)를 사용합니다. 양의 회전은 해당 양의 축 끝에서 원점을 바라볼 때 반시계 방향입니다. 예를 들어 +90° 회전은 x축 주위에서 +y를 +z로, y축 주위에서 +z를 +x로, z축 주위에서 +x를 +y로 보냅니다.

Pauli 행렬을 사용한 양자 회전 연산자의 정의는 다음과 같습니다. 각도 t의 단위는 rad입니다.

```math
R_j(t)=e^{-it\sigma_j/2}
```

Bloch vector에는 이에 대응하는 3차원 active rotation 행렬이 작용합니다. 아래에서 R은 양자 상태에 작용하는 연산자, ℛ은 Bloch vector에 작용하는 실수 회전행렬입니다.

```math
\mathcal{R}_x(t)=\begin{pmatrix}
1 & 0 & 0 \\
0 & \cos t & -\sin t \\
0 & \sin t & \cos t
\end{pmatrix}
```

```math
\mathcal{R}_y(t)=\begin{pmatrix}
\cos t & 0 & \sin t \\
0 & 1 & 0 \\
-\sin t & 0 & \cos t
\end{pmatrix}
```

```math
\mathcal{R}_z(t)=\begin{pmatrix}
\cos t & -\sin t & 0 \\
\sin t & \cos t & 0 \\
0 & 0 & 1
\end{pmatrix}
```

초기 Bloch vector는 (0, 0, 1)입니다. 첫 펄스로 y축 주위 +90° 회전을 적용하면 (1, 0, 0)이 됩니다. 이어 free evolution에서 z축 주위 +60° 회전을 적용한다고 가정합니다.

```math
\mathbf{r}=(\cos\phi,\sin\phi,0)
```

```math
\phi=\frac{\pi}{3},\qquad
\mathbf{r}=\left(\frac{1}{2},\frac{\sqrt{3}}{2},0\right)
```

![Right-handed Bloch spheres: preparation and free evolution](figures/02_bloch_preparation_right_hand.svg)

*그림 2-A. 모든 패널은 원점에서 (4, 4, 3) 방향에 있는 동일한 관찰자에서 바라본 3차원 투영입니다. +x는 왼쪽 아래, +y는 오른쪽 아래, +z는 위로 투영됩니다. 주황색 곡선은 오른손 회전으로 계산한 상태 벡터 끝점의 궤적입니다. 화면에서 보이는 회전 방향은 관찰 방향에 따라 달라지지만 3차원 규약은 변하지 않습니다.*

양자 상태로도 같은 결과를 얻습니다. 첫 펄스 후 |+x⟩ 상태에 Rz(φ)를 적용하고 global phase를 제거하면 다음과 같습니다.

```math
|\psi\rangle=\frac{|\uparrow\rangle+e^{i\phi}|\downarrow\rangle}{\sqrt{2}}
```

여기서는 signed phase가 +60°인 교육용 예제를 선택했습니다. 실제 장치의 signed 회전 방향은 Hamiltonian과 rotating frame의 규약에 따라 결정됩니다.

### 2.3. 분석 방향의 성분을 읽는다는 것은 무슨 뜻인가?

분석 방향은 **두 번째 펄스 직전 Bloch vector에서 어느 방향의 투영값을 최종 z 판독 확률에 반영할지**를 정하는 방향입니다. 실제로 그 방향에서 중간 측정을 한다는 뜻은 아닙니다.

예를 들어 α = 0일 때에는 두 번째 펄스로 y축 주위 −90° 회전을 적용합니다. 임의의 펄스 전 Bloch vector를 (x, y, z)라고 하면, 오른손 회전행렬에 따라 다음과 같이 바뀝니다.

```math
(x',y',z')=(-z,y,x)
```

즉, **펄스 전의 x 성분이 펄스 후의 z 성분이 됩니다.** 이때 x는 공간 위치가 아니라 Pauli 행렬 σx의 기댓값, 즉 Bloch vector의 x 좌표입니다. 마지막 z 판독에서 얻는 spin-up 및 spin-down 확률은 다음과 같습니다.

```math
P_{\uparrow}=\frac{1+x}{2},\qquad
P_{\downarrow}=\frac{1-x}{2}
```

한 번의 shot에서는 ↑ 또는 ↓ 결과 하나만 얻습니다. 여러 번 반복했을 때 두 결과의 확률 차이로 펄스 전의 x 성분을 추정할 수 있습니다.

```math
P_{\uparrow}-P_{\downarrow}=x
```

따라서 +x 방향의 분석은 펄스 전 x 성분을 판독 통계로 알아내는 것입니다. x-basis에서 먼저 상태를 +x 또는 −x로 붕괴시키는 과정은 없습니다. x-basis 직접 측정과 결과의 확률은 같지만, 실제 실험에서는 coherent rotation을 한 뒤 z-basis로 한 번만 판독합니다.

일반적인 분석 위상 α에서는 다음 적도면 방향을 정의합니다.

```math
\mathbf{n}_{\alpha}=(\cos\alpha,\sin\alpha,0)
```

두 번째 펄스는 이 방향을 +z로 보내도록 선택합니다. 회전축은 분석 방향과 수직이며 다음과 같습니다.

```math
\mathbf{n}_{\alpha}\times\hat{\mathbf{z}}=(\sin\alpha,-\cos\alpha,0)
```

이 축 주위 +90° 회전 후에는 다음 관계가 성립합니다.

```math
z'=\mathbf{n}_{\alpha}\cdot\mathbf{r}=x\cos\alpha+y\sin\alpha
```

| 분석 위상 α | 분석 방향 (투영 기준) | 최종 z′에 옮겨지는 펄스 전 성분 | 두 번째 pulse |
|---|---|---|---|
| 0° | +x | x | Ry(−90°) |
| 90° | +y | y | Rx(+90°) |
| 180° | −x | −x | Ry(+90°) |
| 270° | −y | −y | Rx(−90°) |

이 표의 방향 열은 직접 측정하거나 회전하는 축이 아니라, 펄스 후 z 판독에 대응하는 **펄스 전 Bloch vector의 투영 방향**입니다. x = cos φ, y = sin φ인 이상적인 적도면 상태를 대입하면 기존 노트의 확률식을 얻습니다.

```math
P_{\alpha}=\frac{1+z'}{2}=\frac{1+\cos(\phi-\alpha)}{2}
```

### 2.4. 계산 예제: φ = +60°에서 네 가지 분석 펄스

네 설정에서 공통인 펄스 전 상태는 (1/2, √3/2, 0)입니다.

**α = 0°:** 두 번째 펄스 Ry(−90°)를 적용합니다.

```math
\mathbf{r}'_0=
\begin{pmatrix}
0 & 0 & -1 \\
0 & 1 & 0 \\
1 & 0 & 0
\end{pmatrix}
\begin{pmatrix}
1/2 \\
\sqrt{3}/2 \\
0
\end{pmatrix}
```

따라서 회전 후 벡터는 다음과 같습니다.

```math
\mathbf{r}'_0=\begin{pmatrix}
0 \\
\sqrt{3}/2 \\
1/2
\end{pmatrix}
```

회전 후에는 yz 평면에 있고 +z에서 잰 극각은 60°입니다. z-basis에서 판독합니다.

```math
P_{\uparrow}=\cos^2(30^\circ)=\frac{3}{4}=0.75
```

**α = 90°:** 두 번째 펄스 Rx(+90°)를 적용합니다.

```math
\mathbf{r}'_{\pi/2}=
\begin{pmatrix}
1 & 0 & 0 \\
0 & 0 & -1 \\
0 & 1 & 0
\end{pmatrix}
\begin{pmatrix}
1/2 \\
\sqrt{3}/2 \\
0
\end{pmatrix}
```

따라서 회전 후 벡터는 다음과 같습니다.

```math
\mathbf{r}'_{\pi/2}=\begin{pmatrix}
1/2 \\
0 \\
\sqrt{3}/2
\end{pmatrix}
```

회전 후에는 xz 평면에 있고 극각은 30°입니다. 동일한 z-basis에서 판독합니다.

```math
P_{\uparrow}=\cos^2(15^\circ)=\frac{2+\sqrt{3}}{4}\simeq0.933013
```

![Right-handed Bloch spheres: four analysis pulses](figures/02_bloch_analysis_right_hand.svg)

*그림 2-B. 네 패널은 동일한 관찰 방향과 펄스 전 상태를 사용합니다. 회색 점선은 펄스 전 벡터, 주황색은 연속 회전 경로, 파란색은 펄스 후 벡터, 녹색은 최종 z 성분입니다. 중간 x/y 판독은 없습니다.*

| α | 회전 후 Bloch vector (x′, y′, z′) | 극각 | P↑ | P↓ |
|---|---|---:|---:|---:|
| 0° | (0, √3/2, 1/2) | 60° | 0.750000 | 0.250000 |
| 90° | (1/2, 0, √3/2) | 30° | 0.933013 | 0.066987 |
| 180° | (0, √3/2, −1/2) | 120° | 0.250000 | 0.750000 |
| 270° | (1/2, 0, −√3/2) | 150° | 0.066987 | 0.933013 |

각 설정에서 1,000 shot을 수행하면 spin-up의 기대 횟수는 각각 750, 약 933, 250, 약 67입니다. 실제 count는 확률적으로 달라집니다. 이 네 확률로부터 φ를 추정하는 방법은 3절에서 다룹니다. [그림 생성 및 검산 코드](generate_ramsey_bloch.mjs)는 위 회전과 확률을 계산합니다.

### 2.5. 분석 위상은 실제 장비에서 어떻게 설정하는가?

공명하는 이상적인 rotating frame에서 ESR/EDSR 구동 Hamiltonian을 다음과 같이 정의할 수 있습니다.

```math
H_{\mathrm{drive}}=\frac{\hbar\Omega}{2}(\cos\beta\,\sigma_x+\sin\beta\,\sigma_y)
```

펄스 면적 Ωτ는 회전각, 구동 위상 β는 xy 평면에서의 회전축을 결정합니다. 이 예제에서 분석 방향 α와 두 번째 펄스의 구동 위상 β는 다음 관계를 가집니다.

```math
\Omega\tau=\frac{\pi}{2},\qquad\beta=\alpha-\frac{\pi}{2}
```

예를 들어 α = 0°이면 β = −90°로 설정하여 −y축 주위 +90° 회전, 즉 Ry(−90°)를 구현합니다. α = 90°이면 β = 0°로 설정하여 Rx(+90°)를 구현합니다. 분석 위상은 단순한 사후 분석 변수가 아니라, 두 번째 펄스의 회전축을 선택하는 실험 설정입니다. 실제 장비의 microwave/IQ 구동 위상 기준과 부호에 따라 숫자 표기는 달라질 수 있습니다.

이 단원의 그림과 계산은 minus-alpha 규약의 교육용 예제입니다. Paper 1의 R8 count model은 plus-alpha 규약과 공통 phase offset을 사용하므로, 실제 코드의 sine 차분 순서는 반대입니다. 구체적인 위상 복원식은 3절에서 비교합니다. 자세한 구현 규약은 [B-2](../B2_ramsey_measurement.md)를 참고합니다. 이는 QuTech 장비의 실제 pulse waveform을 검증한 결과가 아닙니다.

### P에서 A와 C는 무엇인가?

이상적인 확률식은 다음과 같습니다.

```math
P_{\alpha}=0.5+0.5\cos(\phi-\alpha)
```

현실에서는 불완전한 초기화나 결맞음 감소, 판독 오류 등으로 확률이 0에서 1까지 완전히 진동하지 않을 수 있습니다.

```math
P_{\alpha}=A+C\cos(\phi-\alpha)
```

A는 진동의 중심(center), C는 중심에서 극값까지의 진폭(amplitude)입니다. 이상적으로 A = C = 0.5입니다.

예를 들어 A = 0.5, C = 0.3이면 최소 확률은 0.2, 최대 확률은 0.8입니다. Peak-to-peak는 0.6입니다.

![02 fringe](figures/02_fringe.svg)

*회색은 이상적 Ramsey fringe, 파란색은 진폭이 감소한 예시입니다.*

확률이 0과 1 사이에 있도록 A와 C를 정합니다. 진폭이 줄어도 cosine의 주기성은 그대로입니다. Paper 1은 공개 실험 자료에 근거한 중심값, 진폭, 측정 채택률(acceptance)을 사용합니다. 실제 수치와 likelihood 구현은 심화 단원에서 공부합니다.

## 3. 왜 여러 분석 위상을 사용하는가?

cos φ = cos(−φ)이므로 +x 방향에 해당하는 분석 설정만으로는 +φ와 −φ를 구별할 수 없습니다. +y 방향에 해당하는 분석 펄스를 사용하면 sin φ의 부호도 알아낼 수 있습니다. 두 설정 모두 실제 판독은 z-basis에서 수행합니다.

![02 measurement axes](figures/02_measurement_axes.svg)

*x 성분은 같지만 y 성분은 반대인 두 상태. 두 방향의 정보를 얻으면 원 위의 방향을 구할 수 있습니다. 그림의 x/y 측정 확률은 2.3절에서 설명한 펄스 전의 유효 측정 확률입니다.*

| 분석 위상 α | 이상적인 spin-up 확률 |
|---|---|
| 0° | (1 + cos φ)/2 |
| 90° | (1 + sin φ)/2 |
| 180° | (1 − cos φ)/2 |
| 270° | (1 − sin φ)/2 |

이상적인 경우 반대 방향의 확률을 서로 빼면 두 성분을 얻습니다. 아래에서 확률의 아래첨자는 분석 위상(rad)을 뜻합니다.

```math
P_0-P_{\pi}=\cos\phi
```

```math
P_{\pi/2}-P_{3\pi/2}=\sin\phi
```

### 3.1. 측정 확률에서 대표 위상을 복원하기

2절의 일반적인 교육용 확률 모델에서는 중심 A와 진폭 C가 네 설정에 공통이라고 가정합니다. C > 0이면 다음 두 정규화된 차분으로 cosine 및 sine 성분을 추정할 수 있습니다. 진폭 C와 혼동하지 않도록 두 차분을 X와 Y로 표기합니다.

```math
X=\frac{P_0-P_{\pi}}{2C},\qquad
Y=\frac{P_{\pi/2}-P_{3\pi/2}}{2C}
```

공통 중심 A는 차분에서 소거됩니다. 이상적인 고정 위상에서는 X = cos φ, Y = sin φ입니다. 이 두 성분을 이용해 대표 위상을 구합니다.

```math
\hat{\phi}=\mathrm{atan2}(Y,X)
```

atan2는 (X, Y)의 사분면을 고려해 방향을 반환하는 함수입니다. 2.4절의 60° 예제에서는 A = C = 0.5이므로 다음과 같습니다.

```math
X=0.75-0.25=\frac{1}{2},\qquad
Y=\frac{\sqrt{3}}{2}
```

```math
\hat{\phi}=\mathrm{atan2}\left(\frac{\sqrt{3}}{2},\frac{1}{2}\right)=\frac{\pi}{3}
```

즉, 네 설정에서 얻은 z 판독 확률만으로 원래 적도면 방향 60°를 복원했습니다. 실제 유한 shot에서는 count를 통해 확률을 추정하므로 X와 Y가 정확히 단위원 위에 있지 않을 수 있습니다. 두 차분이 모두 0이면 방향은 정의되지 않습니다. 진폭이 0이면 위상 정보가 없으며, 진폭이 작을수록 추정은 불안정해질 수 있습니다. 공통 판독 응답이라는 가정이 깨지면 단순 차분으로 보정할 수 없습니다.

### 3.2. Paper 1 구현에서는 왜 sine 차분의 부호가 반대인가?

앞의 교육용 규약은 cos(φ − α)입니다. 실제 R8 observation model은 아래와 같이 +α 규약과 공통 phase offset을 사용합니다. 구현의 표기에 맞추어 중심을 a, 진폭을 b로 씁니다. θ는 경로 위상이고 φ₀는 공통 판독 위상입니다.

```math
p_{\alpha}=a+b\cos(\theta+\phi_0+\alpha)
```

따라서 b > 0인 경우 이 모델의 cosine 및 sine 성분을 추정하는 차분은 다음과 같습니다.

```math
X=\frac{p_0-p_{\pi}}{2b},\qquad
Y=\frac{p_{3\pi/2}-p_{\pi/2}}{2b}
```

이상적으로 X = cos(θ + φ₀), Y = sin(θ + φ₀)입니다. 공통 offset을 빼고 대표 구간으로 변환하여 경로 위상 추정값을 얻습니다.

```math
\hat{\theta}=\mathrm{wrap}\left(\mathrm{atan2}(Y,X)-\phi_0\right)
```

wrap은 4절에서 정의합니다. **90°와 270°의 차분 순서가 교육용 규약과 반대**라는 점이 핵심입니다. 실제 구현의 이 추정은 초기화·평가용이며, 최종 count likelihood와 동일한 최적화가 아닙니다. 관측이 누락되거나 accepted count가 0인 경우의 처리는 [B-2](../B2_ramsey_measurement.md)를 참고합니다. Paper 1의 경로별 Ramsey count는 공개 실험 기반 조건을 사용해 생성한 합성 관측입니다. 이 부호 규약만으로 QuTech 실험 장비의 실제 pulse waveform을 확정할 수 없습니다.

## 4. 그래도 알 수 없는 것 — Phase wrapping

원 위의 최종 방향을 알더라도 몇 바퀴 회전했는지는 알 수 없습니다.

```math
\cos(\phi+2\pi k)=\cos\phi
```

```math
\sin(\phi+2\pi k)=\sin\phi
```

k는 정수입니다. 예를 들어 90°, 450°, 810°의 최종 상태는 같습니다.

![02 winding](figures/02_winding.svg)

*회전 횟수는 다르지만 마지막 스핀 방향과 모든 Ramsey 측정 확률은 동일합니다.*

대표 위상(wrapped phase)을 [−π, π) 범위로 정하면 다음과 같습니다.

```math
\hat{\phi}=\mathrm{wrap}(\phi)=((\phi+\pi)\bmod 2\pi)-\pi
```

실제 누적 위상은 다음과 같습니다. 여기서 k를 winding integer라고 부릅니다.

```math
\phi=\hat{\phi}+2\pi k
```

| 용어 | 뜻 |
|---|---|
| Unwrapped phase | 누적 위상 |
| Wrapped phase | 한 주기 구간으로 표현한 대표 위상 |
| Winding integer | 대표 위상에 더한 2π의 정수배 k |
| Phase unwrapping | 관측과 여러 경로의 관계를 이용해 누적 위상을 추정하는 과정 |

### Branch cut은 물리적 불연속인가?

실제 위상이 π − 0.02에서 π + 0.02로 변했다고 합시다. 실제 변화는 +0.04 rad입니다.

그런데 두 번째 값을 대표 구간 안에 넣으려면 2π를 빼야 하므로 −π + 0.02가 됩니다.

대표 위상의 숫자만 거의 2π만큼 점프했습니다. 원 위의 스핀 방향은 조금만 변했습니다.

![02 branch cut](figures/02_branch_cut.svg)

*왼쪽은 원 위의 작은 변화, 오른쪽은 대표 위상의 수치적 점프입니다. 각도는 가독성을 위해 과장한 모식도입니다.*

자동차가 179°에서 181°로 방향을 바꾸었는데 이를 −179°로 표기했다고 해서 358° 회전한 것이 아닌 것과 같습니다.

## 5. 어차피 2π 차이는 같은 상태인데 왜 연구할까?

```math
|\psi(\phi+2\pi)\rangle=|\psi(\phi)\rangle
```

같은 경로에서 정확히 2π 차이가 나는 두 위상은 스핀 상태가 동일합니다. Virtual Z 보정도 마찬가지입니다. 단일 큐비트의 무조건부 z 회전에서는 다음 관계가 성립하지만 전체 부호는 global phase이므로 관측 결과가 같습니다.

```math
R_z(\theta+2\pi)=-R_z(\theta)
```

문제는 **그 위상을 이용해 새 경로의 위상을 예측하는 모델을 만들 때** 발생합니다.

간단한 모델 φ(L) = γL에서 길이 1인 보정 경로의 실제 위상이 π/2라고 합시다. 두 모델 모두 같은 Ramsey 측정을 설명할 수 있습니다.

| | 참 모델 A | 다른 모델 B |
|---|---:|---:|
| Scale γ | π/2 | 5π/2 |
| 보정 경로 L=1 | π/2 | 5π/2 |
| 새 경로 L=0.5 | π/4 | 5π/4 |

보정 경로에서는 2π 차이지만 새 경로에서는 π 차이입니다. 이때는 물리적 위상 및 virtual Z 보정에 문제가 생길 수 있습니다.

![02 transfer error](figures/02_transfer_error.svg)

*두 모델은 보정 경로에서 구별되지 않지만 새 경로에서는 서로 다른 위상을 예측합니다.*

이것이 Paper 1이 관측한 경로의 위상만 맞추지 않고 새로운 경로의 예측을 평가하는 이유입니다. 원고 Fig. 1(b)는 자체 합성 benchmark에서 첫 long route의 nominal wrapped phase가 branch cut에 가깝다는 점을 보여 줍니다. [다음 요약 단원](03_constraints_initialization.md)에서 이 문제가 초기화에 어떻게 영향을 미치는지 다룹니다.

## 6. 직접 확인

3D 회전과 네 분석 확률은 [그림 생성 및 검산 코드](generate_ramsey_bloch.mjs)로 확인할 수 있습니다. [실행 및 출처 기록](FIGURE_SOURCES.md)을 참고합니다. 다음은 실제 연구 코드가 아닌 winding 불변성 확인용 코드입니다. 실행 전에 출력이 어떻게 될지 예상해 봅니다.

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

1. 같은 경로에서 분석 위상을 0°에서 90°로 바꾸면 free evolution도 바뀌는가? — 이상적인 동일 조건에서는 바뀌지 않습니다. 두 번째 pulse를 바꾸며, 실제 shot별 noise는 별도입니다. 중간 x/y 측정은 없습니다.
2. z축 판독에서 상대 위상을 알 수 없는 이유는? — 적도면 상태를 바로 판독하면 진폭의 절댓값 제곱만 관측합니다. 두 번째 π/2 pulse는 펄스 전의 적도 성분을 최종 z축 판독 확률로 변환합니다.
3. 이상적인 φ = π/3에서 네 분석 확률은? — 0.75, 약 0.933, 0.25, 약 0.067입니다. −π/3에서도 0°와 180° 확률은 같지만 90°와 270° 확률은 서로 바뀝니다 (minus-alpha 규약). 회전 후 좌표는 2.4절 표를 참고합니다.
4. 5π/2, −3π/2의 representative phase와 winding은? — 모두 π/2, winding은 각각 1과 −1입니다. 최종 상태의 주기적 판독으로 구별하지 못합니다.
5. π − 0.01에서 π + 0.01로 이동하면? — 대표 위상은 π − 0.01에서 −π + 0.01로 바뀌지만 실제 변화량은 0.02 rad입니다. 새 경로에서 예측 차이가 2π의 정수배가 아닐 때 상태 예측이 달라질 수 있습니다.

심화: [B-2](../B2_ramsey_measurement.md), [B-3](../B3_phase_wrapping.md).

