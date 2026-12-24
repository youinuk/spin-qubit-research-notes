## D-1. 복소 intervalley coupling의 실험적 측정

**학습 순서 변경:** 사용자 요청에 따라 Part C를 보류하고 D-1부터 진행한다. Part C의 목차와 미작성 상태는 유지한다. D-1에서 필요한 최소 valley 물리를 먼저 설명하며, 자세한 spin–valley Hamiltonian은 Part C에서 다룬다.

**근거:** Paper 3, *Recovering valley landscapes for coherent silicon shuttling by multimodal inference* (2026-11-22), Fig. 1, Sec. I, II.A–B, V.A–C, Data Availability. 실험 원전은 [Volmer et al., arXiv:2603.01844v3](https://arxiv.org/html/2603.01844v3), Sec. II–III, Appendix D–F 및 valley-splitting 측정 원리 [Volmer et al., npj Quantum Information 10, 61 (2024)](https://www.nature.com/articles/s41534-024-00852-7)이다. 2024년 논문은 측정 기법의 설명에 사용하며 Paper 3의 canonical dataset과 동일하다고 주장하지 않는다. 아래 기본 2준위 유도와 숫자 예제는 학습용이다.

### D-1.1. Valley와 spin의 구별

Bulk Si의 conduction band에는 여섯 valley가 있다. 일반적인 (001) strained Si/SiGe quantum well에서는 성장 방향의 ±z valley가 낮은 에너지에 위치하여 두 valley 모델을 구성할 수 있다. Valley는 결정 운동량의 에너지 최소점에 대응하며 스핀 up/down과 다른 자유도다.

![여섯 valley](figures/D1-01_six_valleys.svg)

*그림 D1-1. 운동량 공간 개념도. 실제 band structure 계산 아님.*

계면의 원자 수준 변화와 alloy disorder는 서로 다른 valley의 Bloch 상태 사이 결합을 일으킬 수 있다. 고정된 valley basis에서 intervalley matrix element를 $\Delta=\langle+z|V|-z\rangle=re^{i\phi}$로 정의한다. r은 에너지 단위의 크기, φ는 결합의 상대 복소 위상이다. Paper 1의 누적 spin phase와 다르다.

### D-1.2. Valley splitting의 유도

공통 diagonal energy를 제거하고 두 z-valley의 diagonal energy가 같다는 effective model을 쓰면

$$
H_v=\begin{pmatrix}0&\Delta\\\Delta^*&0\end{pmatrix},\qquad
\det(H_v-EI)=E^2-|\Delta|^2=0.
$$

따라서 $E_g=-r,\ E_e=r$이고

$$
\boxed{E_{\rm VS}=2r=2|\Delta|}.
$$

![Valley splitting](figures/D1-02_valley_splitting.svg)

*그림 D1-2. Common energy를 제거한 두 준위.*

예시 r=30 μeV이면 splitting은 60 μeV. 이는 Paper 3의 leading valley-only model에 필요한 기본 물리이며 Paper 2의 phenomenological 4-level ansatz를 미시적으로 정당화한 것이 아니다.

### D-1.3. Valley phase는 고유상태를 결정한다

$r>0$일 때 다음 고유상태를 선택할 수 있다.

$$
|g\rangle=(|+z\rangle-e^{-i\phi}|-z\rangle)/\sqrt2,\quad
|e\rangle=(|+z\rangle+e^{-i\phi}|-z\rangle)/\sqrt2.
$$

φ=0, π/2, π의 ground states는 각각 $(|+z\rangle-|-z\rangle)/\sqrt2$, $(|+z\rangle+i|-z\rangle)/\sqrt2$, $(|+z\rangle+|-z\rangle)/\sqrt2$. 동일한 r이어도 고정 기저에서 상태 구성이 달라진다. 절대 phase는 기저 규약에 의존할 수 있으며 global symmetry는 D-3에서 다룬다. r=0이면 phase와 instantaneous eigenbasis가 유일하게 정해지지 않는다.

### D-1.4. Valley landscape와 이동 중 동역학

$$
\Delta(x)=r(x)e^{i\phi(x)}=\mathrm{Re}\,\Delta(x)+i\,\mathrm{Im}\,\Delta(x).
$$

![공간에 따른 valley landscape](figures/D1-03_landscape.svg)

*그림 D1-3. 가상 smooth complex field. 실제 canonical trace 또는 GP realization 아님.*

전자 이동 $x(t)$에 따라 Hamiltonian과 instantaneous eigenbasis가 변한다. 빠른 상태 변화가 excitation으로 이어질 수 있다. 간단히 고정 φ와 양의 r(x)를 고려하면 $H_v(x)=r(x)M$ (M 고정)이라 서로 가환하고, 처음 ground eigenstate에 있으면 gap 크기가 변해도 이 고립된 모델에서는 transition이 없다. 반면 φ(x)가 변하면 eigenbasis가 변한다. 상세한 nonadiabatic dynamics는 D-8 및 C-2에서 다룬다.

Paper 3의 $Q_v$는 초기 lower valley state에서 시작한 valley-only coherent evolution의 최종 upper-valley occupation이다. 전체 spin fidelity나 실측 spin decoherence와 같지 않다.

### D-1.5. 실험에서 무엇을 측정하는가?

Paper 3는 Volmer 등의 동일 소자 재구성 자료를 재분석하며 직접 새 실험을 수행하지 않았다. 원전 arXiv:2603.01844v3의 핵심 기법은 spin-entangled pair의 한 전자를 conveyor 방식으로 이동시키고, 정지한 기준 전자와 비교하는 것이다.

![Spin-pair measurement](figures/D1-04_metrology.svg)

*그림 D1-4. 이동 → 대기 → 복귀 → Pauli spin blockade 판독 개념도. 실제 전극 구조나 모든 pulse stage의 재현이 아니다.*

**Magnitude channel:** spin–valley anticrossing의 위치를 magnetic field sweep으로 찾는다. Leading resonance는 $E_Z\simeq E_{\rm VS}$, $E_Z=g\mu_B B$이므로 $r\simeq g\mu_B B_{\rm res}/2$. 예를 들어 g=2, B_res=0.5 T이면 E_VS≈57.88 μeV (μ_B≈57.88 μeV/T). 이는 간단한 공명 근사이며 실제 분석은 anticrossing과 신호 fitting을 사용한다. 2024 원전은 이 측정 원리를 소개한다.

**g-factor channel:** 분리된 두 전자의 Zeeman energy 차이를 측정한다. 교환을 무시한 singlet–triplet subspace의 개념적 유도는

$$
|S\rangle=(|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle)/\sqrt2,\quad
|T_0\rangle=(|\uparrow\downarrow\rangle+|\downarrow\uparrow\rangle)/\sqrt2.
$$

$$
\varphi_W=(\mu_B B/\hbar)\,\delta g\,\tau_W,\qquad
P_S=(1+\cos\varphi_W)/2,\qquad
\nu_{ST}=(\mu_B B/h)|\delta g|.
$$

여기서 이상적 $P_S$는 pure singlet initialization, negligible exchange, fixed gradient의 단순 예제이며 실제 측정은 contrast, phase offset, dephasing, shuttle phases 등을 포함한다. Wait time τ_W를 sweep하여 frequency를 추출하면 정지 위치에서의 두 전자 g-factor 차이의 절댓값을 얻는다. Paper 1의 단일 spin Ramsey와 달리 두 spin의 상대 Zeeman precession을 probe로 활용한다. 원전은 FFT peak와 valley component selection을 사용한다. 진동 주파수가 주는 정보는 g의 절대값이 아니라 차이의 크기이며, 이를 곧바로 raw valley phase라고 할 수 없다.

### D-1.6. 두 채널을 결합하면 무엇을 알 수 있는가?

Paper 3 Fig. 1의 leading effective observable은

$$
E_{\rm VS}=2r,\qquad g=g_0-g_\tau\cos\phi\sin2\theta_B.
$$

$g_\tau$는 해당 모델의 계수, $\theta_B$는 magnetic-field orientation이다. 기저/valley eigenstate 규약에 따라 sign convention이 달라질 수 있다. 원전 Eq. (5)의 $g_\pm=g_0\pm\delta g_{\max}\cos\phi$와 연결되며 상세 유도 및 측정 감도는 D-2에서 다룬다. 고정된 비영 계수 $G=g_\tau\sin2\theta_B$와 알려진 g0를 가정한 이상적 채널에서 $c=\cos\phi=(g_0-g)/G$이다. Raw 실험 $\delta g$를 이 식에 아무 전처리 없이 대입하는 것은 아니다.

$$
\mathrm{Re}\,\Delta=rc,\qquad
\mathrm{Im}\,\Delta=\pm r\sqrt{1-c^2}.
$$

![두 관측이 남기는 두 후보](figures/D1-05_folded_observation.svg)

*그림 D1-5. r=30 μeV, c=0.6의 교육용 예제.*

E_VS=60 μeV 및 cosφ=0.6이면 Re Δ=18 μeV, Im Δ=±24 μeV. $\phi=\pm\arccos(0.6)=\pm0.927295$ rad(또는 [0,2π) 표현). 두 후보 모두 정확히 같은 두 관측을 만든다. c=±1이면 후보가 하나로 합쳐지고 r=0이면 phase 자체가 정의되지 않는다. 노이즈가 없는 ideal inversion의 이야기이며 실제 불확실성은 별도로 다뤄야 한다.


**D-2 원전 확인 보완:** Woods의 일반 leading expression은 $\cos(\phi_v-\arg g_\tau)$를 사용하며 normal-valley-splitting 및 small-field 근사이다. D-1의 단순 cosine은 기준 위상을 고정한 folded channel이다. Paper 3 Introduction의 synthetic-SOC 기원 설명과 원전의 intrinsic Dresselhaus/orbital coupling 유도 사이의 차이는 D-2.2에 기록했다.

### D-1.7. Paper 1과 Paper 3의 모호성 차이

Paper 1은 전체 spin phase의 2π periodic equivalence $\theta=\hat\theta+2\pi k$를 다뤘다. Paper 3는 magnitude와 even-in-phase channel에서 $\phi$와 $-\phi$를 구별하지 못한다. Folded phase $\vartheta=\arccos c\in[0,\pi]$라 두면 $\mathrm{Im}\,\Delta=s r\sin\vartheta,\ s=\pm1$이다. 한 위치에서 두 해가 생기며 여러 위치에서 조합적 sign path ambiguity가 된다. D-3에서 global quotient와 local reflection을 구별한다.

### D-1.8. 실제 실험 데이터와 재구성 데이터의 차이

![Measurement provenance](figures/D1-06_data_provenance.svg)

*그림 D1-6. 실험 관측에서 complex reconstruction까지의 처리 층. 원고 V.A와 원전 Appendix D/E를 바탕으로 한 개념도.*

원전은 dominant peak 선택과 row normalization, inverse cosine을 거쳐 후보를 만들고 spatial continuity cost를 이용해 하나의 complex path를 선택한다. 따라서 archived complex HDF5는 raw g-like signal이 아니라 이미 branch가 선택된 처리 결과다.

Paper 3는 원래 소자와 재구성을 재분석한 6 measured rows (y=+18,+12,+6,0,−6,−12 nm) 및 central canonical row 140 nodes를 보고한다. 원전 v3 Sec. III.4의 phase reconstruction 본문은 −12~+12 nm의 다섯 scanlines를 설명하며, Paper 3는 archived six-row replay를 보고한다. 이 범위 차이를 그대로 기록한다. HDF5 원본 파일이나 checksum을 이번 절에서 직접 검사하지 않았으므로 +18 row의 원전 본문/아카이브 차이를 독립 확인한 것은 아니다.

Paper 3의 실험 재분석은 deterministic reconstruction의 search-budget sensitivity를 점검한다. Processed HDF5에서 계산한 cosφ를 raw observable처럼 사용하여 새 experimental likelihood를 추론하면 이전의 reconstruction/normalization을 재사용하는 circularity가 생긴다. Calibrated experimental posterior를 만들려면 raw pre-normalization g-factor-like values, mapping, measurement covariance와 magnitude likelihood가 필요하다.

별도 known-truth simulator에서는 관측 모형이 알려져 있으며 최종 gate에서 retained-node magnitude를 exact로 조건화한다. 이 조건에서 얻은 posterior precision을 실제 실험의 오차막대로 해석하지 않는다. Simulator noise와 GP, reconstruction, Qv 결과는 D-4–D-9에서 다룬다.

원본 source archive: [Zenodo 18792772](https://doi.org/10.5281/zenodo.18792772). Paper 3 원고가 명시한 reproduction archive: [Zenodo 23125285](https://doi.org/10.5281/zenodo.23125285). 원고는 upstream canonical HDF5를 재배포하지 않는다고 명시한다. 이번에 원전 arXiv HTML 및 원고를 읽었으나 두 archive의 file/manifest를 다운로드하거나 검증하지 않았다.

### D-1.9. Python으로 이해하는 복소수 후보 (교육용)

```python
import numpy as np

E_vs = 60.0  # microelectronvolts
r = E_vs / 2
c = 0.6
phi = np.arccos(c)
for sign in [1, -1]:
    delta = r * np.exp(1j * sign * phi)
    H = np.array([[0, delta], [delta.conjugate(), 0]])
    energies = np.linalg.eigvalsh(H)
    print(delta, energies, energies[1] - energies[0])
    assert np.isclose(delta.real / abs(delta), c)
    assert np.isclose(energies[1] - energies[0], E_vs)
```

예상 출력(반올림): (18+24j) [-30,30] 60 및 (18−24j) [-30,30] 60. 계산을 수식으로 확인했다. 원본 Paper 3의 코드 발췌가 아니며 NumPy 실행은 이번에 확인하지 않았다.

### D-1.10. 개념 질문과 해설

**Q. What is complex intervalley coupling?**

> It is the off-diagonal coupling between the two low-energy silicon valleys. Its magnitude determines half of the valley splitting, while its phase determines the composition of the valley eigenstates in a fixed basis.

**Q. How do you obtain information about the valley phase experimentally?**

> The source experiment combines local valley-splitting measurements with valley-dependent g-factor measurements using shuttled spin pairs. The leading g-factor model depends on the cosine of the valley phase. This gives phase information, but it does not determine the sign of the imaginary part of the coupling.

**Q. Why is measuring valley splitting alone insufficient?**

> Valley splitting determines the magnitude of the coupling, but not how the valley eigenstates rotate along the shuttle trajectory. Different phase landscapes can have the same splitting and produce different nonadiabatic dynamics.

**Q. Does the inference study constitute a new direct measurement of complex coupling?**

> No. The study reanalyzes an archived reconstruction and examines its ambiguity and search sensitivity. A matched known-truth simulator is used to test multimodal inference. The experimental noise covariance is still needed for a calibrated experimental posterior.

### D-1.11. 복습 문제

1. Valley와 spin의 차이? → 결정 운동량 valley와 spin projection은 별개 자유도.
2. E_VS=60 μeV이면 r? → 30 μeV.
3. r이 같고 φ가 다르면 energy splitting과 eigenstate는? → splitting 동일, 고정 basis의 eigenstate 구성은 달라질 수 있다.
4. cosφ=0.6, r=30의 두 후보? → 18±24i μeV.
5. ST oscillation frequency로 직접 얻는 것은? → 두 전자의 Zeeman energy 차이의 크기/h (ideal fixed-gradient limit).
6. Archived HDF5가 raw g measurement인가? → 아니다. 전처리 및 branch selection을 거친 complex reconstruction.
7. Q_v는 전체 spin infidelity인가? → 아니다. Valley-only final upper-valley population.

**검증 범위:** Paper 3 2026-11-22 원고와 원전 v3 HTML 및 2024 metrology paper를 확인했다. 기본 물리 유도와 예제는 교육용이며 그림은 새로 작성한 개념도이다. Paper 3 원본 source 및 HDF5/manifest를 직접 확인하지 않았고 NumPy 예제를 실행하지 않았다. 기존 연구 및 release 파일 변경 없음.

---

