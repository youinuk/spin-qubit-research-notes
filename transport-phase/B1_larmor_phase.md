# B-1. Larmor 세차운동과 이동 위상

**선행 지식 / Prerequisites:** [A-1](../background/A1_research_overview.md), [이동 위상 요약](review/01_spin_phase.md)

**핵심 결론 / Takeaway:** 고정축 모델에서 이동 위상은 각주파수의 시간 적분이며 왕복에서 상쇄되지 않는다.

**핵심 질문:** 이동하는 전자의 스핀에 왜 상대 위상이 누적되는가? Paper 1의 공간 적분과 물리적 스케일 $\gamma$는 어디서 나오는가?

**원고 근거:** `pra_r7.pdf`, Sec. II.A–B (pp. 2–3), Eqs. (1)–(3), Fig. 1(a) (p. 2), Appendix A. 아래 Zeeman 시간 진화의 유도는 해당 모델을 이해하기 위한 일반 양자역학 보충이다. 논문의 실제 경로별 위상이나 원본 소스 실행 결과와 교육용 예제는 구분한다.

## B-1.1. Zeeman Hamiltonian과 Larmor 주파수

전자 스핀의 각운동량과 자기 모멘트는

$$
\mathbf S=\frac{\hbar}{2}\boldsymbol\sigma,\qquad
\boldsymbol\mu_s=-g\mu_B\frac{\mathbf S}{\hbar}.
$$

따라서 $H_Z=-\boldsymbol\mu_s\cdot\mathbf B$에서

$$
\boxed{H_Z=\frac{g\mu_B}{2}\boldsymbol\sigma\cdot\mathbf B}
$$

를 얻는다. 유효 $g$를 스칼라로 단순화하고, 자기장이 $+z$ 방향이며 $gB>0$이라고 하면

$$
H_Z=\frac{g\mu_B B}{2}\sigma_z
=\begin{pmatrix}g\mu_B B/2&0\\0&-g\mu_B B/2\end{pmatrix}.
$$

![Zeeman splitting](figures/B1-01_zeeman.svg)

*그림 B1-1. 자기장으로 스핀 축퇴가 풀린다. 여기서는 $\sigma_z|\uparrow\rangle=+|\uparrow\rangle$의 규약을 사용한다.*

$$
E_\uparrow=\frac{g\mu_B B}{2},\qquad E_\downarrow=-\frac{g\mu_B B}{2},
\qquad E_Z=g\mu_B B.
$$

$$
\boxed{\omega_L=E_Z/\hbar,\qquad f_L=E_Z/h=\omega_L/(2\pi)}
$$

일반적으로 에너지 간격과 주파수의 크기는 $|g\mu_B B|$로 정의한다. 주파수는 Hz, 각주파수는 rad/s, 위상은 rad이다. Hz와 rad/s를 혼동하면 $2\pi$ 오차가 생긴다.

## B-1.2. 양자 상태의 상대 위상과 Larmor 세차운동

초기 상태를 $|+x\rangle=(|\uparrow\rangle+|\downarrow\rangle)/\sqrt{2}$로 놓는다. 슈뢰딩거 방정식에 따라

$$
|\psi(t)\rangle=e^{-iH_Zt/\hbar}|\psi(0)\rangle
=\frac{e^{-i\omega_Lt/2}|\uparrow\rangle+
e^{i\omega_Lt/2}|\downarrow\rangle}{\sqrt2}.
$$

전체 위상 $e^{-i\omega_Lt/2}$를 제거하면

$$
|\psi(t)\rangle\sim
\frac{|\uparrow\rangle+e^{i\phi(t)}|\downarrow\rangle}{\sqrt2},
\qquad \phi(t)=\omega_Lt=2\pi f_Lt.
$$

따라서

$$
\langle\sigma_x\rangle=\cos\phi,\qquad
\langle\sigma_y\rangle=\sin\phi,\qquad
\langle\sigma_z\rangle=0.
$$

![Bloch sphere 적도 회전](figures/display/B1-02_bloch_corrected.svg)

*그림 B1-2. 상대 위상이 달라지며 적도 위의 스핀 방향이 회전한다. 평면 투영 개념도.*

표시용 SVG는 중복 XML 속성을 제거한 사본이며 원본은 보존한다.

두 기저 상태의 점유 확률은 각각 $1/2$로 변하지 않지만 상대 위상은 계속 변한다. 그러므로 대각 Hamiltonian에서도 중첩 상태의 시간 진화가 일어난다. Ramsey 간섭이 이 위상 변화에 민감한 이유를 B-2에서 다룬다.

## B-1.3. 위치 의존 자기장과 이동 위상

$$
\mathbf B(x)=\mathbf B_{\rm ext}+\mathbf B_{\rm MM}(x).
$$

전자 위치 $x(t)$가 변하면 경험하는 주파수도 $f_L(x(t))$가 된다. 고정된 양자화축에서 스칼라 주파수로 기술하는 경우

$$
H_Z(t)=\frac{\hbar\omega_L(x(t))}{2}\sigma_z,\qquad
[H_Z(t_1),H_Z(t_2)]=0.
$$

$$
U(T)=\exp\left[-\frac{i\sigma_z}{2}\int_0^T\omega_L(x(t))\,dt\right].
$$

따라서 상대 위상은

$$
\boxed{\phi(T)=2\pi\int_0^T f_L(x(t))\,dt}.
$$

![공간적으로 변하는 자기장과 주파수](figures/B1-03_field_profile.svg)

*그림 B1-3. 위치 의존 주파수의 개념도. 실제 65점 실험 자료를 재현한 그림이 아니다.*

주의: Paper 1의 $f_L(x)$는 공개된 처리 주파수 프로파일이다. 원고의 기준 프레임·주파수 정의를 넘어서 이를 전체 실험실 Zeeman 주파수나 절대 자기장으로 직접 환산하지 않는다. 측정 구동 기준의 회전 프레임에서는 detuning 주파수가 위상 적분에 들어갈 수 있으며, 이 경우 기준 위상의 정의가 중요하다. 또한 자기장 방향이 변하는 일반적인 경우 $[H(t_1),H(t_2)]\ne0$일 수 있어 스칼라 적분만으로 전체 스핀 진화를 계산할 수 없다.

## B-1.4. 시간 적분에서 공간 적분으로: 왕복 경로

편도 거리 $L=x_b-x_a>0$, 속력 $v>0$, 정지 시간 없이 같은 속력으로 왕복한다고 하자. 편도에서 $dt=dx/v$이므로

$$
\phi_{\rm out}=\frac{2\pi}{v}\int_{x_a}^{x_b}f_L(x)\,dx.
$$

복귀에서는 $dx/dt=-v$이므로

$$
\phi_{\rm back}=2\pi\int_{x_b}^{x_a} f_L(x)\frac{dx}{-v}
=\frac{2\pi}{v}\int_{x_a}^{x_b}f_L(x)\,dx.
$$

![왕복 경로의 위상 누적](figures/B1-04_round_trip.svg)

*그림 B1-4. 왕복 이동에서 경로 방향과 속도 부호가 함께 바뀌므로 동역학적 위상은 상쇄되지 않는다.*

따라서

$$
\boxed{\phi_{\rm rt}=\frac{4\pi}{v}\int_{x_a}^{x_b}f_L(x)\,dx}.
$$

왕복 시간은 $t_{\rm rt}=2L/v$이므로

$$
\phi_{\rm rt}=2\pi\frac{t_{\rm rt}}{L}\int_{x_a}^{x_b}f_L(x)\,dx.
$$

위 식은 SI 단위 또는 서로 일치하는 시간·주파수 단위를 전제로 한다. 복귀 중 spin-echo 등의 펄스로 위상 진화를 반전시키면 다른 결과를 얻을 수 있다. 정지 시간이 있는 경로에는 그 시간 동안의 위상도 추가해야 한다.

## B-1.5. 실제 Paper 1의 Eq. (1)–(3)

원고는 $\theta_{\rm prof}=\gamma\int f_L(x)\,dx$를 사용한다. $f_L$을 MHz, 위치를 nm, 시간을 ns로 나타내므로

$$
1\,\mathrm{MHz}\cdot1\,\mathrm{ns}=10^{-3}.
$$

따라서 원고의 Eq. (2)는

$$
\boxed{\gamma_{\rm phys}=2\pi\times10^{-3}
\frac{t_{\rm round\,trip}[\mathrm{ns}]}{L[\mathrm{nm}]}}.
$$

기준 편도 거리 77.76 nm, 편도 시간 96 ns로부터 속력은 $0.81\,\mathrm{nm/ns}=0.81\,\mathrm{m/s}$, 기준 왕복 시간은 192 ns이다. 따라서

$$
\gamma_{\rm phys}=2\pi\times10^{-3}\frac{192}{77.76}
\simeq0.0155140\,\mathrm{rad/(MHz\,nm)}.
$$

여기서 77.76 nm는 속력을 정의하는 기준 변위이고 모든 경로가 동일한 96 ns를 갖는다는 뜻은 아니다. 동일 속력 가족 안에서 각 경로 시간은 거리와 비례한다. `pra_r7.pdf` Sec. II.B의 Eq. (1)–(2)와 일치한다.

| 모형 | 주파수 프로파일의 사용 | $\gamma$ |
|---|---|---|
| B2 | 프로파일 적분 없이 다섯 개의 smooth-prefix correction 사용 | 해당 없음 |
| B3 | 공개 프로파일 적분 + 동일한 보정 구조 | 추정 |
| B4 | 공개 프로파일 적분 + 동일한 보정 구조 | 물리적 타이밍에 고정 |
| B3D | 긴·짧은 경로 가족에 각각 스케일 + 공유 보정 | $\gamma_L,\gamma_S$ 각각 추정 |
| B3T | B3D와 같지만 타이밍 비율 제약 | $\gamma_S=r_{\rm nominal}\gamma_L$ |

B4는 정적 합성 데이터 생성에 동일한 프로파일과 명목 타이밍을 사용했기 때문에 구성상 올바른 스케일을 갖는다. 독립 실험에서 해당 타이밍 법칙이 검증됐다는 의미가 아니다. B3T도 절대 스케일을 고정하는 것은 아니며, 두 스케일 사이의 관계만 제약한다.

**중요한 자료 구분:** 원고의 65점 주파수 프로파일은 공개된 실험 처리 자료이며, 위치 간격은 비균일하다. 독립 원시 측정 65개나 각 점의 오차막대를 제공하는 자료로 해석하지 않는다. 경로별 Ramsey 관측은 합성이다. 원고 Fig. 1(a)는 운용 구간 32.4–106.1 nm와 이 프로파일을 표시한다.

### 자료 출처와 연구 문제의 경계

Paper 1은 QuTech 원전의 Larmor-frequency 추출 알고리즘을 수정한 연구가 아니다. 공개된 65점 processed $f_L(x)$와 oscillation refit 자료, 공개 Ramsey trace에서 추정한 readout quality를 사용하여 **별도의 transport-phase calibration 역문제**를 구성한다. 경로 endpoint, 이동 시간, shot allocation, 모델 B2/B3/B4 및 이후 B3D/B3T는 연구 자체의 benchmark 설계이다. 각 경로의 truth phase는 프로파일 적분으로 계산하며, Ramsey count는 그 phase와 readout scenario를 이용해 생성한다. 따라서 실제 QuTech 경로별 위상을 새롭게 측정하거나 원전의 분석 실패를 재현한 것은 아니다.

Frozen static nominal 설정의 첫 long route는 $32.4\to38.07$ nm (왕복), 기준 편도 77.76 nm/96 ns이다. 원고 보고 nominal phase $3.11516$ rad는 $\pi$보다 약 0.02643 rad 작다. 이는 실험 기반 프로파일과 자체 경로/시간 설정의 결합에서 나타나는 branch-cut 근접성이다. 첫 관측 winding을 0으로 고정하는 코드는 이 truth phase를 생성하지 않는다. 합성 count에서 추정한 대표 위상을 lift하는 **후속 초기화 단계**에서 작동한다. 구체적 mechanism은 [B-5](B5_beam_search.md), 연구 기여 범위는 [B-7](B7_results_limitations.md) 참조.

근거: 원고 Sec. II 및 frozen route-generalization 설정의 evidence labels (released processed experimental data / source-conditioned measurement-quality scenario / synthetic scenario counts). Nominal phase는 원고 보고값이며 여기서 frozen profile 적분을 새로 실행하지 않았다.

## B-1.6. 코드 연결: 수치 적분의 최소 예제

예를 들어 0, 15, 30 nm의 위치에서 각각 40, 60, 80 MHz인 **가상의 선형 프로파일**을 생각한다. 적분 면적은 1800 MHz·nm, 왕복 위상은 약 27.9253 rad이다. 이는 위에 유도한 $\gamma$를 적용한 교육용 수치이며 원고의 경로별 결과가 아니다.

```python
import numpy as np
from scipy.integrate import trapezoid

# Educational example, not the original Paper 1 implementation.
x_nm = np.array([0.0, 15.0, 30.0])
f_mhz = np.array([40.0, 60.0, 80.0])
reference_length_nm = 77.76
reference_oneway_ns = 96.0
speed_nm_per_ns = reference_length_nm / reference_oneway_ns

gamma_phys = 2.0 * np.pi * 1e-3 * 2.0 / speed_nm_per_ns
area = trapezoid(f_mhz, x=x_nm)  # MHz nm
phase_rad = gamma_phys * area
roundtrip_ns = 2.0 * (x_nm[-1] - x_nm[0]) / speed_nm_per_ns
assert np.isclose(phase_rad, 2*np.pi*1e-3*60*roundtrip_ns)
print(gamma_phys, phase_rad, roundtrip_ns)
```

코드 핵심은 다음과 같다.

1. 주파수와 위치의 단위를 MHz와 nm로 유지한다.
2. 위치 배열을 명시하여 비균일 간격에서도 적분할 수 있게 한다.
3. 왕복 계수 2와 단위 변환 $10^{-3}$, 각주파수 변환 $2\pi$를 각각 한 번만 반영한다.
4. 일정한 속도에서 선형 프로파일의 평균 주파수로 계산한 시간 적분과 비교한다.

실제 Paper 1 코드에서 사용하는 보간, 경로별 nuisance parameter, 보정 기저, 적분 구현 및 최적화는 B-4–B-6에서 원본 소스를 확인한 뒤 분석한다. 위 코드는 원본 파일에서 발췌한 것이 아니며 이번 세션에서 Python으로 실행하지 않았다. 숫자는 식을 직접 계산하여 확인했다.


**R8 소스 확인 보완 (2026-12-09):** 위 trapezoid는 교육용 예제이다. 실제 `routes.py L40–150` (R8 source reference; access not assumed)는 PchipInterpolator를 사용하고 그 antiderivative의 양 끝점 차이로 공간 적분을 계산한다. Profile 범위 밖 extrapolation은 허용하지 않는다. B-6.2 참조.

## B-1.7. 개념 질문과 해설

**Q. Why does a moving electron accumulate a spin phase in a micromagnet device?**

> The electron experiences a position-dependent Zeeman splitting. In the fixed-axis approximation, this changes its Larmor frequency along the trajectory. The relative spin phase is the time integral of the angular frequency.

**Q. Why does the phase not cancel on an out-and-back trajectory?**

> The direction of motion changes, but time still runs forward. If the electron follows the same path at the same speed and there is no refocusing pulse, the dynamical phase accumulates on both legs.

**Q. What does the scale parameter gamma represent in the calibration model?**

> It converts the spatial integral of the Larmor-frequency profile into a transport phase. For a constant-speed round trip, it is determined by the travel time per unit distance, with the appropriate unit conversion. The free-scale model estimates it, while the fixed-scale model uses the nominal physical timing.

**Q. When does the scalar phase model break down?**

> If the magnetic-field direction changes appreciably, the spin Hamiltonians at different times may not commute. Then a scalar phase integral is not sufficient to describe the full spin dynamics. Additional effects such as spin–valley mixing also require a more complete model.

## B-1.8. 연습문제와 학습 목표

- $H_Z$에서 $E_Z$, $\omega_L$, $f_L$을 직접 유도한다.
- 점유 확률이 일정해도 상대 위상이 바뀔 수 있음을 설명한다.
- 왕복 위상이 두 배가 되는 이유를 적분의 부호로 설명한다.
- 96 ns, 77.76 nm와 $10^{-3}$에서 $\gamma_{\rm phys}$를 계산한다.
- B3/B4의 차이와 B3D/B3T의 차이를 구별한다.
- 스칼라 위상 근사의 한계와 실제 데이터/합성 관측의 구별을 설명한다.

---

**실행 자료:** [단원별 계산 스크립트](code/B1_larmor_phase.py) · [실행 안내](code/RUN.md) · [검증 기록](code/VERIFICATION.md).
