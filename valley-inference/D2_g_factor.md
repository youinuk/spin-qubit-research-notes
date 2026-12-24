# D-2. g-factor와 valley phase의 관계

**선행 지식 / Prerequisites:** [D-1](D1_complex_valley_coupling.md)

**핵심 결론 / Takeaway:** leading g-factor 관측의 기준 위상, 자기장 방향과 noise 변환을 구별한다.

**핵심 질문:** 왜 g-factor가 valley phase의 cosine에 의존하는가? 그 식의 적용 조건은 무엇이며 왜 folded observation의 잡음 처리가 중요한가?

**근거:** Paper 3 (2026-11-22) Introduction, Fig. 1, Methods V.C/H; [Volmer et al., arXiv:2603.01844v3](https://arxiv.org/html/2603.01844v3) Sec. II, III.1–4, Appendix D/F; [Woods et al., PRL 136, 206201 (2026)](https://doi.org/10.1103/rd84-5g2x), 공개 [arXiv:2412.19795](https://arxiv.org/html/2412.19795) Eqs. (3), (5)–(9). 아래 projection 및 angular sensitivity의 유도는 해당 이론을 D-1의 basis 규약으로 이해하기 위한 교육용 전개이다. Paper 3가 이 microscopic Hamiltonian을 직접 계산했다고 주장하지 않는다.

## D-2.1. g-factor의 의미

전자 spin magnetic moment는 $\boldsymbol\mu_s=-g\mu_B\mathbf S/\hbar$이며 $H_Z=-\boldsymbol\mu_s\cdot\mathbf B=(g\mu_B/2)\mathbf B\cdot\boldsymbol\sigma$이다. $E_Z=g\mu_B B$ (양의 g), $f_L=g\mu_B B/h$이다. g는 무차원이다. 자유 전자의 g는 약 2.0023이나 결정 및 confinement/SOC 때문에 effective g가 달라진다.

![Zeeman splitting](figures/D2-01_zeeman.svg)

*그림 D2-1. 동일 B에서 g에 따른 gap 변화. 개념도.*

## D-2.2. Spin–orbit interaction과 intervalley Zeeman coupling

SOC의 일반적인 구조는 $H_{\rm SO}\propto\boldsymbol\sigma\cdot(\nabla V\times\mathbf p)$이다. Woods 이론은 Si/SiGe의 intervalley Dresselhaus SOC $D(k_x,k_y)=k_x\sigma_x-k_y\sigma_y$를 포함한다. SOC와 magnetic vector potential coupling에 의한 2차 virtual orbital process를 Schrieffer–Wolff projection으로 제거하면 Eq. (5)의 intervalley Zeeman term이 등장한다. 이는 실제 orbital excitation을 의미하지 않는다.

![Virtual orbital process](figures/D2-02_virtual_process.svg)

*그림 D2-2. 2차 유효 결합의 개념도.*

**원고와 원전의 충돌:** Paper 3 Introduction은 g-factor channel이 micromagnet array의 synthetic SOC에서 나온다고 설명한다. 그러나 Volmer의 실험 해석이 이용하는 Woods 이론의 cosine g-factor term은 intrinsic Dresselhaus SOC와 orbital magnetic coupling에서 유도된다. 이 둘을 동일 기원으로 설명할 근거는 확인되지 않았다. Part C의 micromagnet gradient와 구별한다. 추후 Paper 3 Introduction의 수정 검토 항목으로 기록하며 이번에는 연구 원고를 변경하지 않는다.

## D-2.3. 왜 cosine인가? Valley operator의 expectation

D-1의 규약으로

$$
H_v=r\begin{pmatrix}0&e^{i\phi}\\e^{-i\phi}&0\end{pmatrix}
=r(\cos\phi\,\tau_x-\sin\phi\,\tau_y).
$$

$$
|g\rangle=\frac{1}{\sqrt2}\binom{1}{-e^{-i\phi}},\qquad
|e\rangle=\frac{1}{\sqrt2}\binom{1}{e^{-i\phi}}.
$$

$$
\langle g|\tau_x|g\rangle
=-\tfrac12(e^{-i\phi}+e^{i\phi})=-\cos\phi,\quad
\langle e|\tau_x|e\rangle=\cos\phi.
$$

![Valley pseudospin](figures/D2-03_pseudospin.svg)

*그림 D2-3. Valley Bloch equator에서 x축 projection. 실제 공간의 spin 방향이 아니다.*

Woods Eq. (5)의 intervalley Zeeman term을 D-1 convention으로 변환하고 $g_\tau$를 실수로 만드는 기준을 택하면

$$
H_{\rm IZ}=\frac{\mu_Bg_\tau}{2}\tau_x(B_y\sigma_x+B_x\sigma_y).
$$

Ground valley에 투영하면 $\tau_x\mapsto-\cos\phi$, excited에서는 $+\cos\phi$다. 따라서 ground spin Hamiltonian은

$$
H_Z^{(g)}=\frac{\mu_B}{2}[(g_0B_x-g_\tau B_y\cos\phi)\sigma_x+
(g_0B_y-g_\tau B_x\cos\phi)\sigma_y].
$$

이 식은 전체 4-level theory가 아니라 normal-regime projection을 이해하기 위한 표현이다.

## D-2.4. 왜 sin(2θB)인가?

$B_x=B\cos\theta_B,\ B_y=B\sin\theta_B$. $\theta_B$는 [100] 결정축에 대한 in-plane field angle이다. Zeeman splitting은 spin coefficient 벡터 norm에 비례한다.

$$
g_{\rm eff}^{(g)}=\sqrt{g_0^2-2g_0g_\tau\cos\phi\sin2\theta_B+g_\tau^2\cos^2\phi}.
$$

$|g_\tau|\ll g_0$의 1차 근사에서

$$
g^{(g)}\simeq g_0-g_\tau\cos\phi\sin2\theta_B,\qquad
g^{(e)}\simeq g_0+g_\tau\cos\phi\sin2\theta_B.
$$

![Field orientation](figures/D2-04_field_angle.svg)

*그림 D2-4. 자기장 각도와 leading angular sensitivity.*

0°, 90°에서 leading modulation은 0, 45°, 135°에서 절댓값 최대. 자기장 각도를 바꾸면 감도가 달라지지만 이 한 항의 cosine reflection ambiguity 자체는 사라지지 않는다.

실제 Woods Eq. (9)는 $g_\pm\simeq g_0\mp|g_\tau|\cos(\phi_v-\phi_g)\sin2\theta_B$이며 $\phi_g=\arg g_\tau$. 즉 두 coupling 사이 relative phase를 관측한다. D-1의 상단 비대각 Δ convention과 Woods의 Δτ_- convention은 동일 표기가 아니므로 일관되게 변환해야 한다. Woods의 g_+는 ground, Volmer의 v_-는 ground라는 label 차이도 있다. 여기서는 g/e로 표시한다. 기준을 고정하여 $\phi_g=0$으로 놓아 Paper 3의 cosine channel을 이해한다.

Woods Eq. (9)는 normal-valley-splitting regime $|\Delta|\gg\varepsilon_{\rm sv}$, small-field g 정의 및 $|g_\tau|\ll g_0$ 조건에서 유도된다. 매우 작은 gap에서는 일반 Eq. (8) 등 더 완전한 모델이 필요하다. Volmer의 finite-field 측정에 이 leading relation을 적용하는 것은 해당 실험 해석이며 Paper 3가 그 미시적 유효성을 새로 증명하지는 않는다.

## D-2.5. 실제로 관측되는 것은 g 자체가 아닌 차이의 크기

Volmer Sec. II/III.1–2: $\nu_{ST}=(\mu_B B/h)|g_i-g_s|$로 정지 reference와 mobile dot의 차이를 측정한다. 두 valley occupation configuration 때문에 두 frequency peak가 나타날 수 있으며 원전은 dominant component, nearly constant average, mirror symmetry를 분석한다. 특정 configuration을 항상 고정된 ground valley로 식별한다고 가정하지 않는다.

교육용 예시: $g_i=2.002,\ g_{s,g}=2-0.001\cos\phi,\ g_{s,e}=2+0.001\cos\phi$이면 $\Delta g_g=0.002+0.001\cos\phi,\ \Delta g_e=0.002-0.001\cos\phi$이고 평균은 0.002이다. 이 숫자는 실측값이 아니다. $g_i$가 항상 두 mobile g보다 큰 경우로 제한한 예시다. 실제 원전은 reference 및 occupation pattern의 여러 가능성을 검토한다.

원전은 dominant trace 선택/일부 manual correction, row별 normalization to [-1,1], arccos 및 continuity-based branch selection을 사용한다. 따라서 raw Δg를 직접 cosφ로 보지 않는다. 이 처리 결과인 HDF5를 raw likelihood로 재사용하면 circularity가 생긴다.

## D-2.6. Cosine 관측의 sensitivity와 noise

$G=g_\tau\sin2\theta_B$로 두면 $g=g_0-G\cos\phi$. $\partial g/\partial\phi=G\sin\phi$이다. 실수축 $\phi=0,\pi$ 근처는 phase sensitivity가 작고 $\phi=\pi/2$ 근처가 크다. $c=\cos\vartheta$에 대해 $\vartheta=\arccos c$로 변환하면

$$
\frac{d\vartheta}{dc}=-\frac{1}{\sqrt{1-c^2}},\qquad
\sigma_\vartheta\approx\frac{\sigma_c}{\sqrt{1-c^2}}.
$$

![Folded noise sensitivity](figures/D2-05_folded_noise.svg)

*그림 D2-5. 교육용 $\sigma_c=0.025$의 국소 linear uncertainty propagation.*

| c | folded angle (deg) | approximate σθ (rad) |
|---:|---:|---:|
| 0 | 90.00 | 0.02500 |
| 0.60 | 53.13 | 0.03125 |
| 0.95 | 18.19 | 0.08006 |
| 0.99 | 8.11 | 0.17722 |

값은 직접 산술 계산했다. |c|≈1이면 선형 근사가 깨지고 noise가 관측값을 [-1,1] 밖으로 보낼 수 있다. Clipping, normalization 또는 censoring은 서로 다른 likelihood를 만든다. 이 표는 실제 posterior uncertainty가 아니다. 동일한 g/cosine noise를 독립 동일분산 phase noise로 대체하면 일반적으로 다른 정보 구조를 가정하게 된다. Sign switching이 일어나는 real-axis crossing 주변에서 특히 중요하다.

## D-2.7. 왜 g-factor 분포가 bimodal인가?

Disorder-dominated regime에서 complex Δ의 Cartesian 성분이 zero-mean equal-variance independent Gaussian이면 한 점의 phase가 uniform이다. $\vartheta=\arccos(\cos\phi)$도 [0,π] uniform이다. $c=\cos\vartheta$의 density는 change of variables로

$$
p(c)=p_\vartheta(\arccos c)\left|\frac{d\vartheta}{dc}\right|
=\frac1{\pi\sqrt{1-c^2}},\quad -1<c<1.
$$

![Arcsine density](figures/D2-06_arcsine.svg)

*그림 D2-6. Uniform phase가 cosine으로 변환되면 양 끝에 집중하는 arcsine distribution. 노이즈 없는 이상적 예제.*

Volmer Sec. III.2의 g-factor bimodality와 관련된 근거다. Noise에 의해 양 끝의 sharp cutoff가 완화되고 arccos 처리 후 phase accumulation/funnel-like trace가 나타날 수 있다고 원전 Appendix F는 설명한다. 이는 공간적인 disorder distribution의 설명이지 measurement uncertainty를 직접 측정한 결과가 아니다.

## D-2.8. Paper 3가 실제로 채택한 observation model

원전 Appendix F는 cosine/g-factor correction에 2.5% width, 100 nm correlation length의 Gaussian noise를 넣어 crosstalk 등 미모델링 효과를 모사한다. Paper 3 Methods V.C는 source-correlated folded/value-space convention을 사용하며 principal matched gate에서 100 nm model, exact retained-node magnitude를 조건화한다.

개념적 수식은 $y_i=\mathrm{Re}\Delta_i/r_i+\epsilon_i$이며 $\boldsymbol\epsilon$은 covariance R을 갖는다. $H=\operatorname{diag}(1/r_i)$로 두면 $\mathbf y=H\mathbf u+\boldsymbol\epsilon$, $\mathbf u=\mathrm{Re}\boldsymbol\Delta$. 이는 r이 알려져 있을 때 Cartesian real component에 대한 선형 모델이다. Paper 3 Eq. (2)의 GP conditioning은 D-4/5에서 이어서 다룬다. 2.5%/100 nm는 등록된 simulator convention이며 실제 raw measurement covariance에서 직접 추정된 수치라고 할 수 없다. Source implementation의 정확한 normalization, sampling/retention 및 covariance 생성 코드는 이번에 열지 못했으므로 주장하지 않는다. 17.3 nm의 latent field correlation과 100 nm observation correlation은 다른 양이다.

## D-2.9. 개념 질문과 해설

**Q. Why does the g-factor depend on the valley phase?**

> The intervalley Zeeman term depends on the valley pseudospin. Projecting it onto the two valley eigenstates gives opposite cosine expectations. In the leading normal-valley-splitting regime, this results in a valley-dependent g-factor modulation.

**Q. What is the role of magnetic field orientation?**

> In the leading Dresselhaus-based model, the modulation contains a sin(2 theta_B) factor. Changing the in-plane field orientation changes the measurement sensitivity, but does not resolve the reflection ambiguity of the cosine channel.

**Q. Why is it problematic to assume independent Gaussian noise directly in the valley phase?**

> The phase is obtained through a nonlinear inverse cosine transformation. The same noise in the measured cosine value produces much larger phase uncertainty near the real axis. The spatial covariance of the observation also matters.

**Q. Is the 100-nm noise correlation a measured property of the device?**

> No. It is the source-correlated simulator convention used for matched validation. A calibrated experimental posterior requires the raw pre-normalization observation and its measured covariance.

## D-2.10. 복습

1. g-factor는 무엇인가? → magnetic field와 Zeeman splitting 사이의 무차원 계수.
2. 왜 ground/excited g modulation 부호가 반대인가? → valley τx 기대값이 −cosφ와 +cosφ.
3. θB=0°에서 leading phase modulation은? → 0.
4. 두 field angle을 사용하면 반드시 ImΔ 부호가 결정되는가? → 아니다. 동일 cosine에 amplitude만 바꾸는 측정은 여전히 even.
5. 왜 real axis 근처에서 phase noise가 커지는가? → arccos derivative의 절댓값이 커짐; 경계 근처 linear approximation은 실패할 수 있음.
6. 100 nm는 latent GP correlation인가? → 아니다. principal observation-noise correlation. latent field scale과 구별.
7. 실제 이론의 g-factor term이 micromagnet에서 반드시 기원하는가? → 아니다. 확인한 Woods term은 Dresselhaus SOC와 orbital magnetic coupling 기원.

**확인 범위:** Paper 3 원고, Volmer v3 HTML, Woods 공개 이론 원고 및 PRL 서지정보 확인. 산술 예제를 계산했으며 원본 Paper 3 numerical code/manifest와 실측 covariance는 미확인. 그림은 교육용 개념/계산 그림. Paper 3 Introduction의 synthetic-SOC attribution과 원전의 이론 차이를 기록하고 원고나 연구 release는 수정하지 않았다. 

---

