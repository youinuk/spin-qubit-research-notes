# D-3. 전역 대칭과 국소 반사 (global symmetry, local reflection)

**선행 지식 / Prerequisites:** [D-1](D1_complex_valley_coupling.md), [D-2](D2_g_factor.md)

**핵심 결론 / Takeaway:** 전역 복소켤레는 관측과 valley-only 동역학을 보존하지만, 국소 반사는 같은 관측에서도 동역학을 바꿀 수 있다.

**핵심 질문:** 왜 두 valley landscape가 같은 관측량을 만들지만 서로 다른 shuttling excitation을 만들 수 있는가?

**원고 근거:** `Recovering_valley_landscapes_for_coherent_silicon_shuttling_by_multimodal_inference.pdf`, Sec. II.A, Fig. 1–2, Methods V.B. D-1의 고정 bare-valley basis 및 D-2의 cosine observation 규약을 유지한다. 아래 증명과 합성 계산은 교육용이며 연구의 frozen propagator를 실행한 결과가 아니다.

## D-3.1. 관측량의 두 후보

공통 에너지를 제외한 valley-only Hamiltonian은

$$
H_v(x)=\begin{pmatrix}0&\Delta(x)\\\Delta^*(x)&0\end{pmatrix}=u(x)\tau_x-v(x)\tau_y,
\quad \Delta=u+iv=re^{i\phi}.
$$

$E_{VS}=2r$, $c=\cos\phi=u/r$가 정확히 알려져 있고 $r>0$이면 $\Delta=r(c\pm i\sqrt{1-c^2})$이다. $r=30\,\mu$eV, $c=0.6$이면 $18\pm24i\,\mu$eV, splitting은 $60\,\mu$eV이다. $|c|=1$이면 두 후보가 합쳐지며 $r=0$에서는 위상 관측 자체가 정의되지 않는다.

![Folded complex coupling candidates](figures/D3-03_folded_candidates.svg)

*그림 D3-3. 두 후보의 magnitude와 cosine은 같다. 교육용 계산.*

## D-3.2. 동역학을 비교하는 기준

$x(t)$를 따라 $i\hbar\partial_t|\psi\rangle=H_v(x(t))|\psi\rangle$. 초기 순간 lower-valley eigenstate $|g_i\rangle$를 전파하고 최종 upper-valley eigenstate $|e_f\rangle$로 투영한다.

$$
Q_v=|\langle e_f|\mathcal U(t_f,t_i)|g_i\rangle|^2,
\quad \mathcal U=\mathcal T\exp[-(i/\hbar)\int H_v(t)dt].
$$

이는 valley-only excitation이며 spin fidelity와 동일하지 않다. 같은 고유값을 갖는 두 시간 의존 Hamiltonian도 고유기저의 변화가 다르면 전이 확률이 다를 수 있다.

## D-3.3. 전역 위상 회전: dynamics gauge

$\Delta'(x)=e^{i\theta}\Delta(x)$, $\theta$가 위치와 시간에 무관하다고 하자. $S_z=e^{i\theta\tau_z/2}=\operatorname{diag}(e^{i\theta/2},e^{-i\theta/2})$이면 $H'_v=S_zH_vS_z^\dagger$. 따라서 $\mathcal U'=S_z\mathcal U S_z^\dagger$, $|g_i'\rangle=S_z|g_i\rangle$, $|e_f'\rangle=S_z|e_f\rangle$ (각 고유벡터의 임의 전체 위상은 무관)이고

$$
Q_v'=|\langle e_f|S_z^\dagger S_z\mathcal U S_z^\dagger S_z|g_i\rangle|^2=Q_v.
$$

하지만 고정 basis의 측정 연산자와 규약을 유지하면 $c'=\cos(\phi+\theta)$이므로 일반적으로 관측값은 달라진다. 단순한 basis relabeling이라면 측정 연산자도 함께 변환해야 한다. 원고에서의 global-phase quotient는 valley-only dynamics quotient이지 fixed-basis measurement symmetry가 아니다.

## D-3.4. 전역 복소켤레: measurement symmetry와 dynamics quotient

$\Delta'(x)=\Delta^*(x)$이면 $u$는 유지되고 $v$만 반전된다. $r$와 $c$는 같다. 또한

$$
H_v(\Delta^*)=\tau_xH_v(\Delta)\tau_x,
\qquad \tau_x=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

이는 시간에 무관한 **unitary** basis exchange이다. 따라서 위와 같은 전파 및 endpoint projector 변환으로 $Q_v'=Q_v$가 성립한다. 파동함수를 단순히 복소켤레하면 Schrödinger 방정식의 $i$도 반전되므로 그것을 같은 방향의 전파 증명으로 사용하지 않는다. 여기의 증명은 순수 off-diagonal valley Hamiltonian과 일관된 초기/최종 고유상태에 한정한다.

## D-3.5. 국소 반사: 관측값은 같지만 동역학은 다를 수 있다

구간 $I$에서만 $\Delta'=\Delta^*$, 나머지에서는 $\Delta'=\Delta$라 하자. 모든 점에서 $u,r,c$가 동일하다. $\operatorname{Im}\Delta=0$ 경계에서 반사하면 복소장 자체는 연속일 수 있다. 하지만 전 구간에서 동일한 하나의 $\tau_x$ 또는 항등행렬로 변환하는 것은 일반적으로 불가능하다. 시간 의존 basis 변환 $S(t)$의 정확한 Hamiltonian은 $S H S^\dagger+i\hbar\dot S S^\dagger$이며, 첫 항만 바꾼 국소 반사는 일반적으로 gauge 변환과 다르다. 불연속 $S$에는 경계에서 상태 매핑을 별도로 고려해야 한다.

또한

$$
[H_v(x_1),H_v(x_2)]=2i(v_1u_2-u_1v_2)\tau_z
=2ir_1r_2\sin(\phi_1-\phi_2)\tau_z.
$$

따라서 순간 에너지 간격만으로 time-ordered evolution을 정할 수 없다. 국소 반사는 상대적인 phase landscape와 고유기저 변화, 여러 위치에서의 전이 진폭의 간섭을 바꿀 수 있다. 항상 $Q_v$가 커진다는 뜻은 아니다.

![Synthetic landscape transformations](figures/D3-01_landscape_symmetries.svg)

*그림 D3-1. 합성 landscape의 Im Delta와 cosine. 전역/국소 복소켤레의 cosine은 reference와 겹친다. 상수 위상 회전은 일반적으로 cosine을 바꾼다.*

## D-3.6. Paper 3 Fig. 2의 의미

원고의 canonical y=0 row는 140 nodes이다. 원고는 의미 있는 sign freedom의 차수를 $2^{139}$, global conjugation을 quotient한 후 $2^{138}$ 정도라고 보고한다. 정확한 유효 차원은 허수부가 수치 분해능 내에서 0인 node에 따라 달라지며 GP prior나 beam admissibility가 모든 조합에 동일한 확률을 부여하는 것은 아니다.

Fig. 2의 Im Delta zero crossings는 158.01, 233.59, 302.40, 350.00 nm로 보고되어 있다. 그 사이의 I–III 구간을 각각 반사했다. 네 속도 1, 5.6, 10, 20 m/s에서 보고된 결과는 다음과 같다.

| 변환 | 관측 불변성 | 보고된 동역학 차이 |
| --- | --- | --- |
| Global conjugation | 동일 | global phase sweep과 합쳐 최대 절대 차이 2.9e-14 |
| Constant global phase | 일반적으로 cosine 변화 | 위와 같은 dynamics quotient |
| Local reflection I | 동일 | Qv 비율 3.21–7.05 |
| Local reflection II | 동일 | Qv 비율 2.21–3.86 |
| Local reflection III | 동일 | Qv 비율 1.00–1.07 |

원고의 수치 보고값이며 여기서 canonical HDF5, 원래 propagator 또는 Fig. 2를 재실행하지 않았다. Local reflections는 measurement-level alternatives이며 beam-admissible posterior samples라는 뜻이 아니다.

## D-3.7. 계산 및 실행 코드

[교육용 Python](code/d3/D3_global_symmetry.py)은 $r=2\,\mu$eV(합성), 길이 120 nm, 45 nm를 경계로 두 개의 sin² phase lobe를 사용한다. 첫 lobe의 위상만 부호 반전하는 예제이다. $\phi(x)=1.7\sin^2(\pi x/45)$ (0–45 nm), $-1.2\sin^2[\pi(x-45)/75]$ (45–120 nm). 전역 위상 회전은 0.73 rad이다. 양 끝에서 $\Delta$는 실수 양수이다(reference와 conjugate/local의 경우).

$H^2=r^2I$이므로 midpoint Hamiltonian을 한 step 동안 고정하면

$$
U_j=\cos(r_j\delta t/\hbar)I-i\sin(r_j\delta t/\hbar)H_j/r_j.
$$

$\hbar=0.6582119569\,\mu$eV ns이고 $\delta t=\delta x/v_s$ ns ($\delta x$ in nm, $v_s$ in m/s). 순차 행렬 곱으로 진화하며 초기/최종 고유벡터를 `np.linalg.eigh`로 구한다. 4800 steps에서 다음 값을 얻었다.

| Velocity (m/s) | Reference Qv | Global conjugation | Global rotation | Local reflection |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 3.11005e-7 | 3.11005e-7 | 3.11005e-7 | 1.13770e-7 |
| 5.6 | 6.81668e-5 | 6.81668e-5 | 6.81668e-5 | 7.91691e-5 |
| 10 | 0.00250425 | 0.00250425 | 0.00250425 | 0.00174154 |
| 20 | 0.03627518 | 0.03627518 | 0.03627518 | 0.01100036 |

![Valley excitation comparison](figures/D3-02_dynamics_comparison.svg)

*그림 D3-2. 합성 계산. global curves는 numerical precision 내에서 겹친다. Local reflection은 속도에 따라 효과가 다르다. 실제 Paper 3 Fig. 2 데이터가 아니다.*

전역 변환의 최대 절대 차이는 1.72e-15 이하이고 2400→4800 steps refinement의 최대 절대 차이는 5.99e-7 이하이다. 이는 이 합성 입력에 대한 absolute convergence check이며, 아주 작은 Qv의 상대 정확도나 모든 입력에 대한 수렴 보장은 아니다. [검증 기록](code/d3/VERIFICATION.md), [출처표](code/d3/provenance.csv), [실행 안내](code/d3/RUN.md).

## D-3.8. 추론 문제와 연결

관측을 동일하게 만드는 모든 후보가 같은 downstream decision을 만드는 것이 아니다. 전역 복소켤레는 여기에서 branch 비교의 중복이지만, 국소 반사는 그렇지 않을 수 있다. 따라서 단일 최적 후보 근처의 국소 Gaussian uncertainty만으로 다른 reflection basin을 놓칠 수 있다. D-4에서는 GP prior가 공간적으로 연결된 후보의 상대적인 개연성을 어떻게 제한하는지 다룬다. GP prior 자체가 관측의 정확한 reflection ambiguity를 물리적으로 제거한다는 뜻은 아니다.

## D-3.9. 개념 질문과 해설

**Q. Why can measurement-equivalent valley landscapes produce different shuttling outcomes?**

> The splitting fixes the magnitude of the complex intervalley coupling, while the leading g-factor channel measures an even function of its phase. Local reflections can preserve both observables yet change the spatial variation of the valley eigenbasis, and hence the time-ordered evolution. Global conjugation, in contrast, is a constant unitary equivalence of the valley-only Hamiltonian. That is why we need to retain potentially dynamics-relevant local alternatives rather than report only a single deterministic reconstruction.

**Q. Is a constant global phase rotation a measurement symmetry?**

> Not in the fixed measurement basis in general. It preserves the valley-only excitation probability under a consistent transformation of the initial state and final projector, but changes the cosine observation unless the measurement convention is also transformed or the phase shift is special.

## D-3.10. 연습문제와 해설

1. $\Delta=18+24i\,\mu$eV일 때 splitting 및 cosine은? conjugate도 같은가?
2. 전역 complex conjugation을 구현하는 unitary는 무엇이며, 왜 $Q_v$가 동일한가?
3. constant phase rotation은 왜 $Q_v$를 보존하지만 cosine을 일반적으로 보존하지 않는가?
4. 국소 반사 전후 $E_{VS}$가 모든 위치에서 동일하면 왜 $Q_v$가 달라질 수 있는가?
5. Fig. 2의 local reflections를 posterior sample이라고 부를 수 있는가?

**자가 점검:** 1. 60 µeV, 0.6, 동일. 2. $\tau_x$, 전체 propagator와 endpoint 고유상태를 같은 constant unitary로 변환. 3. $S_z$에 의한 동역학 등가와 fixed-basis observation의 변화는 별개. 4. 시간 의존 기저와 noncommuting Hamiltonian, transition amplitude interference가 달라질 수 있다. 5. 아니다. measurement-level alternatives이며 admissibility/weight는 별도 추론 문제이다.

**확인 범위:** 첨부 원고 Sec. II.A, Fig. 1–2, Methods V.B 및 기존 D-1/D-2. 교육용 분석 및 수치 계산, 7 tests, 3 SVG 생성과 해시 재검증 완료. 원고가 명시한 공개 archive DOI 10.5281/zenodo.23125285의 파일은 이번에 접근하지 못했으므로 실제 source function 분석, frozen data/propagator 재실행 및 연구 Fig. 2 재현은 미확인. 이 수치와 그림은 교육용 예제이다. 원본 연구 release는 변경하지 않았다.