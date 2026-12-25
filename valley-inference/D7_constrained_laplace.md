# D-7. Hessian과 제약된 Laplace 근사 (constrained Laplace approximation)

**선행 지식:** [D-5 제약 MAP](D5_inverse_problem_map.md), [D-6 다중 모드 발견](D6_beam_search_multimodal.md), 다변량 Gaussian 적분과 Taylor 전개.

**핵심 질문:** 발견된 여러 joint mode의 상대적인 posterior mass를 어떻게 평가하며, 위상 경계에 위치한 해는 왜 특별한 처리가 필요한가?

**핵심 결론:** 최저 energy만으로 mode mass를 결정할 수 없다. Exact Hessian과 경계 조건이 국소 적분에 영향을 미치며, 정규화된 finite-catalog posterior는 미발견 basin의 확률을 보장하지 않는다.

**근거와 범위:** 연구 원고 *Recovering valley landscapes for coherent silicon shuttling by multimodal inference*, Sec. II.E, Methods V.F, Eqs. (1)–(2). 아래 유도는 해당 원고의 constrained-Laplace 설명을 이해하기 위한 일반 수학 및 독립 교육용 계산이다. 원본 구현의 tolerance, active-set 분류, deduplication 및 mass 계산 코드는 독립적으로 확인하거나 실행하지 않았다.

## D-7.1. MAP에서 국소 확률 질량으로

[D-5](D5_inverse_problem_map.md)와 같이 고정 magnitude와 sign path $s$에서 $\varphi\in[0,\pi]^N$의 energy $E(\varphi,s)$를 최소화한다. 모드 $k$의 위치를 $\varphi_k$, 에너지를 $E_k$로 두자. Gaussian prior와 likelihood를 결합한 unnormalized density는 $\exp(-E)$이다. 공통 상수는 후보 간 질량 비율에서 소거된다.

MAP는 가장 높은 density의 위치를 찾지만, basin의 질량은 density의 적분이다. 좁고 깊은 basin과 넓고 조금 얕은 basin을 비교하면 후자가 더 큰 질량을 가질 수 있다.

$$
w_k\simeq \int_{\mathcal B_k\cap[0,\pi]^N}\exp[-E(\varphi,s_k)]\,d\varphi.
$$

여기서 $\mathcal B_k$는 해당 모드의 국소 영역이다. 일반 Laplace 근사는 모드 주변에서 energy를 2차식으로 근사하고 적분 영역을 적절하게 연장한다. 적분이 잘 분리된 basin으로 근사되는 조건, 좌표의 measure, 경계, 비Gaussian shape를 고려해야 한다.

## D-7.2. Exact Hessian 유도

$u_i=r_i\cos\varphi_i$, $v_i=s_i r_i\sin\varphi_i$, $P=C_{\rm Re}^{-1}$, $Q=A_{\rm Im}^\top D_{\rm Im}^{-1}A_{\rm Im}$으로 쓴다.

$$
E=\tfrac12(u-m)^\top P(u-m)+\tfrac12v^\top Qv.
$$

$J_u=\operatorname{diag}(-r_i\sin\varphi_i)$, $J_v=\operatorname{diag}(s_i r_i\cos\varphi_i)$, $a=P(u-m)$, $b=Qv$이면

$$
g=\nabla E=J_u a+J_v b.
$$

$u_i''=-u_i$, $v_i''=-v_i$이다. 위 gradient를 다시 미분하면

$$
\boxed{\mathcal H=J_u P J_u+J_v Q J_v
-\operatorname{diag}(u\odot a+v\odot b)}.
$$

$\odot$는 원소별 곱이다. 앞의 두 항은 Gauss–Newton 형태로 PSD이지만 마지막 residual-curvature 항은 부호가 정해져 있지 않다. 따라서 Gauss–Newton이 PD라고 해서 exact Hessian도 PD인 것은 아니다. Hessian은 GP covariance 자체가 아니라 folded angle에 대한 energy의 곡률이다. 각도 단위 rad를 사용한다.

## D-7.3. Stationarity, KKT와 certification

Interior minimum에서는 $g=0$ 및 local minimum의 second-order 조건을 확인한다. 원고는 acceptable stationary point와 positive-definite exact Hessian을 요구한다. 음의 고유값은 해당 interior stationary point가 최소점이 아님을 나타낸다. PD는 엄격한 국소 최소의 충분조건이지만 global minimum이나 완전한 mode discovery를 보장하지 않는다.

Box constraint $0\le\varphi_i\le\pi$에서는 feasible 방향만 허용된다.

| 위치 | first-order KKT |
| --- | --- |
| interior | $g_i=0$ |
| lower bound 0 | $g_i\ge0$ |
| upper bound $\pi$ | $g_i\le0$ |

Projected-gradient residual $\|\varphi-\operatorname{clip}(\varphi-g,0,\pi)\|_\infty$는 first-order 조건의 수치 진단이다. 이것만으로 local mass 인증을 대신할 수 없다. Strongly active 방향에서는 양의 inward linear slope가 있으며, weakly active 방향에서는 그 기울기가 0에 가깝다. 2차 충분조건은 feasible critical cone과 관련되므로 모든 경계 최소점에 full Hessian PD가 수학적으로 필요하다고 단정하지 않는다. 아래 교육용 적분식은 PD인 quadratic 모델에 한정한다.

## D-7.4. Interior Laplace factor

$\delta=\varphi-\varphi_k$로 놓고 interior stationary point에서

$$
E(\varphi_k+\delta,s_k)\simeq E_k+\tfrac12\delta^\top\mathcal H_k\delta.
$$

PD 행렬 $\mathcal H_k=LL^\top$로부터 Gaussian 적분을 하면

$$
w_k^{\rm int}\simeq e^{-E_k}(2\pi)^{N/2}(\det\mathcal H_k)^{-1/2}.
$$

실제 비교에는 $\log w=-E_k+\tfrac N2\log(2\pi)-\tfrac12\log\det\mathcal H_k$를 사용한다. determinant를 직접 계산하기보다 Cholesky diagonal의 log 합을 사용한다. 작은 고유값은 큰 폭을 의미하지만, 그 방향에서 Taylor 근사나 basin 분리가 나쁠 수도 있다. 음의 고유값에 절댓값을 취해 임의로 질량을 부여하는 것은 정당한 interior Laplace 계산이 아니다.

![Curvature and mode mass](figures/D7-01_mode_mass.svg)

*그림 D7-1. 합성된 두 분리 basin의 local quadratic 모형. 최소 energy와 근사 질량의 순위가 다를 수 있다. 두 곡선의 전체 적분은 국소 근사 질량이다.*

## D-7.5. 하나의 active boundary: inward slope와 erfc

하한에서 안쪽 변위 $z\ge0$를 쓰고, 상한에서는 $z=-\delta_i$로 방향을 뒤집는다. Strongly active boundary는 inward slope $g_a>0$이다. 다른 좌표 $\eta$가 interior이고 충분히 넓은 경우 국소 energy는

$$
E\simeq E_k+g_a z+\tfrac12(hz^2+2z b^\top\eta+\eta^\top M\eta).
$$

$M$을 PD로 두고 $\eta$를 완전제곱하여 적분하면 effective curvature $h_*=h-b^\top M^{-1}b$가 남는다. $h_*>0$이면

$$
I(g_a,h_*)=\int_0^\infty e^{-g_a z-h_*z^2/2}\,dz
=\sqrt{\frac{\pi}{2h_*}}\operatorname{erfcx}\left(\frac{g_a}{\sqrt{2h_*}}\right).
$$

$\operatorname{erfcx}(x)=e^{x^2}\operatorname{erfc}(x)$는 scaled complementary error function이다. 전체 근사 질량은

$$
w_k\simeq e^{-E_k}\frac{(2\pi)^{(N-1)/2}}{\sqrt{\det M}}I(g_a,h_*).
$$

이 식은 다른 경계와 basin 절단을 무시한 국소 반공간 적분이다. $g_a=0$이면 해당 방향에서 Gaussian 전체 질량의 절반이다. $g_a>0$이면 단순한 1/2 correction보다 작은 값이 되며, $g_a/\sqrt{h_*}\gg1$이면 $I\simeq1/g_a$이다. Large argument에서 $e^{x^2}$와 erfc를 별도로 계산하면 overflow/underflow가 생길 수 있다.

![One-sided mass correction](figures/D7-02_boundary_mass.svg)

*그림 D7-2. 양의 inward slope에 따른 one-sided mass 감소. 단순 절반 correction은 slope가 0인 경우에만 맞으며, 큰 slope에서는 선형 항이 지배한다.*

## D-7.6. 여러 active boundaries

여러 강한 active 좌표 $z_i\ge0$에 대한 leading asymptotic은 $g_i>0$이며 typical displacement $1/g_i$에서 quadratic terms가 작을 때

$$
\int_{z_i\ge0}\exp(-g^\top z-\tfrac12z^\top H_* z)\,dz
\ \simeq\ \prod_i\frac1{g_i}.
$$

여기서 $H_*$는 자유 방향을 적분한 effective curvature이다. 이 근사는 finite gradient에서 정확한 orthant integral이 아니다. Gradient가 작거나 경계 간 coupling이 강하면 상관된 truncated Gaussian 등의 별도 적분이 필요하다. 예컨대 gradient가 0인 correlated 2D Gaussian에서 positive orthant probability는 항상 1/4가 아니다. 원고 Methods V.F는 여러 strongly active constraints에서 등록 boundary-Laplace asymptotic을 사용한다고 설명하지만, exact implementation 및 certification thresholds는 확인되지 않았다.

## D-7.7. 실행 예제와 검증

[실행 코드](code/d7/D7_constrained_laplace.py)는 D-5와 같은 2-node synthetic target의 exact Hessian을 analytic gradient의 central difference로 검산한다. 일반 1D 및 2D quadratic 모형에서는 one-sided 적분을 Gauss–Legendre quadrature와 비교한다. NumPy와 Python 표준 math만 사용한다. Large scaled-erfc argument는 asymptotic expansion으로 안정화한다.

두 분리 interior basin의 예: $E_1=0,h_1=100$, $E_2=1,h_2=1$. 질량비 $w_2/w_1=10e^{-1}\simeq3.679$, 정규화 질량은 약 (0.214, 0.786)이다. 낮은 energy의 basin이 적은 mass를 갖는 예다.

2D one-boundary 예제: $g_a=3$, $h=4$, $M=2$, $b=1.2$. Schur complement는 $h_*=3.28$이다. 코드에서는 자유방향을 해석적으로 적분한 공식과 원래 두 방향을 직접 quadrature한 결과를 비교한다. 또한 독립적인 큰 slope 1D 적분과 $1/g$ 극한을 검산한다. 원고 결과가 아닌 합성 계산이다.

실행 결과:

| 검증 항목 | 결과 |
| --- | ---: |
| Exact Hessian과 central difference 최대 절대 차이 | 2.44e-9 |
| 두 interior basin의 질량비 | 3.6787944117 |
| 정규화 질량 (basin 1, basin 2) | (0.213730, 0.786270) |
| 2D one-boundary 해석 적분 | 0.472165982784213 |
| 독립 2D quadrature | 0.472165982784266 |
| 최대 절대 차이 (위 2D 적분) | 5.31e-14 |

1D inward slope 0, 1, 3, 10, 100의 해석 적분도 독립 quadrature와 상대 허용오차 1e-10 이내에서 일치한다. 이는 국소 quadratic 적분의 검증이며 비선형 연구 posterior 전체의 정확성 검증은 아니다.

[계산 결과](code/d7/outputs/D7_examples.json).

## D-7.8. Finite-catalog posterior와 HPD

인증된 중복 없는 joint mode 집합을 $\mathcal C$라 두고

$$
p_k=\frac{\exp(\log w_k)}{\sum_{j\in\mathcal C}\exp(\log w_j)}.
$$

Log-sum-exp로 계산하면 수치적으로 안정하다. 동일 sign path에 속하는 서로 다른 continuous basin은 질량을 합산하되 동일한 joint mode를 중복 count하지 않는다. 전역 conjugation quotient와 real-axis sign 중복도 고려한다. 같은 sign path라는 이유만으로 다른 continuous basin을 하나의 Hessian으로 대체하지 않는다.

Path HPD는 path별 aggregate mass를 내림차순으로 누적하여 목표 질량에 처음 도달하는 집합을 만든다. Discrete probability에서는 목표보다 큰 질량이 포함될 수 있고 ties에 대한 규칙이 필요하다. 이는 주어진 finite catalog의 질량이다. True basin이 발견되지 않았다면 매우 정밀한 Hessian도 그 질량을 회복하지 못한다. Missing modes에 대한 보장이나 frequentist coverage로 자동 해석하지 않는다.

원고 Sec. II.E는 seeds 101–120에서 path HPD 50/90/95% coverage가 각각 98/100 traces이고 95% all-five seed group coverage가 18/20이라고 보고한다. 세 nominal level의 동일한 coverage는 graded calibration의 증거가 아니다. 두 95% miss는 discovery failure로 분석되었다. 이는 원고 보고값이며 해당 seed block을 여기서 다시 실행하지 않았다. Diagnostic oracle insertion은 discovery와 weighting 문제를 구분하기 위한 것으로 production validation에 포함되지 않는다.

## D-7.9. 연습문제와 해설

1. Exact Hessian과 Gauss–Newton의 차이는? — nonlinear mapping의 residual-curvature 항 유무이다.
2. Interior Hessian의 음의 고유값에 절댓값을 취해 질량을 계산해도 되는가? — 아니다. 국소 최소 인증을 우회하는 근거가 없다.
3. 하한에서 $g_i>0$이면 KKT 위반인가? — 아니다. 안쪽 이동으로 energy가 증가한다.
4. 왜 경계에서 무조건 절반의 Gaussian mass를 주면 안 되는가? — inward linear slope와 다른 방향의 correlation, 다른 경계가 적분에 영향을 준다.
5. Schur complement의 의미는? — coupling된 자유 방향을 적분했을 때 남는 effective curvature이다.
6. Beam width와 HPD level의 관계는? — 전자는 탐색 예산이며 후자는 발견된 질량의 누적 기준이다.
7. 모드 누락과 잘못된 local mass 계산을 어떻게 구분할까? — known-truth diagnostic에서 truth-like basin의 존재 여부를 먼저 확인하고, 별도 oracle comparator로 발견 실패와 weighting 실패를 분리한다.

**실행 자료:** [Python](code/d7/D7_constrained_laplace.py) · [실행 안내](code/d7/RUN.md) · [검증](code/d7/VERIFICATION.md) · [출처](code/d7/provenance.csv).

**다음:** D-8에서 인증된 mode의 질량 및 constraint-preserving phase fluctuations를 valley-only dynamics의 $Q_v$ uncertainty로 전파한다.
