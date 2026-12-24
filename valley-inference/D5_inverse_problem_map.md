# D-5. 역문제와 제약된 MAP 추정 (inverse problem, constrained MAP)

**선행 지식:** [D-3 대칭](D3_global_symmetry.md), [D-4 GP와 공분산](D4_gaussian_process.md), 다변량 Gaussian과 미분.

**핵심 질문:** 같은 valley splitting과 거의 같은 cosine 관측을 설명하는 여러 복소 경로 중 어떤 후보를 선택할 수 있는가?

**핵심 결론:** 관측의 가능도와 공간 prior를 결합하여 sign path와 연속 phase를 함께 최적화한다. 고정된 관측값에서 직접 계산한 실수부를 사용하는 plug-in 초기값은 일반적으로 joint MAP가 아니다. 최저 energy의 발견도 posterior 전체의 발견을 보장하지 않는다.

**근거 및 범위:** 연구 원고 *Recovering valley landscapes for coherent silicon shuttling by multimodal inference*, Methods V.C, Eqs. (1)–(2), Sec. II.C. 아래 두 점 예제는 독립적인 합성 계산이며 원래 lag-12 solver 또는 frozen benchmark의 재현이 아니다.

## D-5.1. Forward problem에서 inverse problem으로

고정 bare-valley basis에서 $\Delta_i=u_i+iv_i$이고 $r_i=|\Delta_i|>0$이라고 하자. Forward model은 coupling을 주었을 때 splitting $2r_i$ 및 folded 관측 $y_i$를 예측한다. Inverse problem은 관측에서 coupling을 추론한다.

최종 matched simulator에서 $r_i$를 정확히 조건화하고 $y_i=u_i/r_i+\epsilon_i$로 놓는다. $\boldsymbol\epsilon\sim\mathcal N(0,R)$이다. 여기서 $y$는 무차원 noisy cosine value이며 반드시 $[-1,1]$에 들어갈 필요는 없다. $r$의 측정 오차가 존재하는 실제 실험에는 별도 magnitude likelihood가 필요하다.

$\varphi_i\in[0,\pi]$, $s_i\in\{-1,1\}$로 분해하면

$$
u_i=r_i\cos\varphi_i,\quad v_i=s_i r_i\sin\varphi_i.
$$

$\varphi$는 folded angle이며 실제 complex phase는 이 범위에 갇힌 물리량이 아니다. $s$와 함께 복원한다. $v_i=0$인 점의 부호 라벨은 물리적으로 동일하다. 모든 $v_i$를 동시에 반사하는 전역 대칭은 [D-3](D3_global_symmetry.md)에서 설명했다. 비영인 기준 허수부의 부호를 하나 고정하여 대표를 선택할 수 있지만, 다른 물리적 부호 정보가 추가된 것은 아니다.

## D-5.2. Bayes 정리와 목적함수

Maximum likelihood (ML)는 $p(y|\theta)$, maximum a posteriori (MAP)는 $p(\theta|y)$를 최대화한다. 여기서 $\theta=(\varphi,s)$이다. 상수인 evidence $p(y)$를 제외하면

$$
-\log p(\theta|y)=-\log p(y|\theta)-\log p(\theta)+\mathrm{const}.
$$

동일한 Cartesian GP $K$를 두 성분에 두고 정확한 반지름으로 조건화한다. $H=\operatorname{diag}(1/r_i)$이면 Gaussian likelihood와 실수부 prior의 합은

$$
E_u=\frac12(y-Hu)^\top R^{-1}(y-Hu)+\frac12u^\top K^{-1}u.
$$

고정 $K,R,r$에서 정규화 항은 후보에 무관하다. 극좌표 변환의 Jacobian은 $\prod_i r_i$이며 반지름이 고정되었을 때 각도와 부호에 무관하다. 따라서 이 모델에서 균일한 angle measure에 대한 조건화된 밀도는 위 에너지로 비교할 수 있다. 일반적인 변수 변환에서 MAP는 좌표 불변이라는 뜻은 아니다.

[D-4](D4_gaussian_process.md)의 Gaussian conditioning을 사용하여 완전제곱하면

$$
C^{-1}=K^{-1}+H^\top R^{-1}H,\quad
m=C H^\top R^{-1}y,\qquad
E_u=\tfrac12(u-m)^\top C^{-1}(u-m)+\mathrm{const}.
$$

여기서 $m=m_{\rm Re}$, $C=C_{\rm Re}$이다. 이 Gaussian은 원 제약을 적용하기 전의 실수부 계산에만 해당한다.

## D-5.3. 실제 연구의 joint target

허수부의 fixed-lag GP innovation을 $A,D=\mathrm{diag}(V_j)$라고 하면 원고 Eq. (1)은 다음과 같다.

$$
E(\varphi,s)=\frac12\left\|C^{-1/2}(u-m)\right\|^2+
\frac12\left\|D^{-1/2}Av\right\|^2.
$$

첫 항은 folded likelihood와 real GP prior를 합친 값이고, 둘째 항은 imaginary GP prior의 근사이다. 첫 항이 작다고 해서 둘째 항도 작다는 보장은 없다. 모든 후보에서 같은 $K,R,r,A,D$를 사용하면 최소 에너지 비교에서 상수는 제거할 수 있다. hyperparameter까지 추정한다면 log determinant 등 정규화 항도 고려해야 한다.

정확한 반지름, 동일한 prior 구조와 noise model에 조건화한 target이다. 실제 연구에서 raw experimental likelihood 및 magnitude uncertainty가 아직 규명되지 않은 점과 구별한다.

## D-5.4. Plug-in과 continuous profiling

Plug-in initializer는 예를 들어 $\varphi_i^{(0)}=\arccos(\operatorname{clip}(m_i/r_i,-1,1))$로 시작한다. 이 식은 교육용 초기값이다. 이후 그 각도를 고정한 채 부호만 비교할 수 있다. 그러나 $C$가 비대각이면 coordinate-wise clip 자체가 constrained real optimum을 보장하지 않으며, imaginary penalty도 반영하지 않는다.

고정 sign path에 대한 profile energy는

$$
E_\star(s)=\min_{\varphi\in[0,\pi]^N}E(\varphi,s).
$$

이론적 최솟값과 실제 finite multistart optimizer가 발견한 값은 구별한다. 동일한 초기값을 포함하여 개선만 수용하는 탐색이라면 발견한 profile energy는 plug-in energy 이하이다. 어떤 sign path가 유리한지는 각도를 움직이면 바뀔 수도 있다.

![Plug-in and profiled energy landscapes](figures/D5-01_profile_landscape.svg)

*그림 D5-1. 동일한 두 점 합성 관측에서 두 quotient sign path의 energy landscape. 점은 plug-in 초기값과 다중 시작점으로 얻은 profile 후보를 나타낸다. 원고의 연구 결과 그림이 아니다.*

## D-5.5. Gradient와 경계 조건

$P=C^{-1}$, $Q=A^\top D^{-1}A$로 정의한다. $a=P(u-m)$, $b=Qv$라 두면

$$
\frac{\partial E}{\partial\varphi_i}
=-r_i\sin\varphi_i\,a_i+s_i r_i\cos\varphi_i\,b_i.
$$

이는 chain rule이다. $u_j,v_j$의 각도 미분은 해당 좌표에서만 비영이지만 $a_i,b_i$는 전체 경로에 의존한다. 실제 계산은 역행렬을 명시적으로 만들지 않고 solve와 whitening으로 처리할 수 있다. 예제는 작은 행렬에 대해 solve를 사용한다.

내부해에서 $\nabla E=0$이 필요하다. 하한 $\varphi_i=0$에서는 $g_i\ge0$, 상한 $\varphi_i=\pi$에서는 $g_i\le0$이어야 한다. 이는 가능한 방향으로 에너지를 낮출 수 없어야 한다는 first-order KKT 조건이다. 정류점이나 KKT 충족만으로 전역 최소 또는 양의 정부호 Hessian이 보장되지 않는다. D-7에서 local mass 인증을 다룬다.

## D-5.6. 실행 예제: 두 점에서 보는 MAP

$r=(2,2)$ µeV, $x=(0,20)$ nm, $K_{ij}=\exp[-(x_i-x_j)^2/(2\cdot20^2)]$ µeV², $R=0.01I$, $y=(0.3,-0.1)$를 사용한다. 이 값은 D-4의 교육용 독립 잡음 예제와 같다. 허수부에는 두 점 전체 GP를 사용한다($Q=K^{-1}$). 첫 부호를 양수로 놓고 $(+,+)$와 $(+,-)$를 비교한다.

[실행 코드](code/d5/D5_inverse_problem_map.py)는 각 sign path에 대해 plug-in energy, 161×161 grid minimum, 여러 초기점에서 projected gradient와 backtracking으로 얻은 최저 energy를 계산한다. 작은 grid는 독립 진단으로 유용하나 연속 전역 최적해의 증명은 아니다. 최적화는 단순한 교육용 알고리즘이며 연구 코드의 optimizer를 재현하지 않는다.

![Profile energy comparison](figures/D5-02_energy_comparison.svg)

*그림 D5-2. 각 부호 경로의 plug-in 및 profile energy 비교. 에너지는 생략된 공통 상수에 대한 상대적인 값이며 확률이 아니다.*

실제 실행 결과 (공통 상수 생략):

| Sign path | Plug-in | Grid minimum | Profile | Projected-gradient residual |
| --- | ---: | ---: | ---: | ---: |
| (+,+) | 2.386589 | 2.388351 | 2.384348 | 1.73e-7 |
| (+,−) | 9.731626 | 9.687656 | 9.685606 | 1.95e-7 |

두 경로 모두 초기값보다 낮은 에너지를 얻었다. 이 예제에서 순위는 유지되며, 다른 데이터에서는 순위가 바뀔 수 있다. 별도의 SciPy L-BFGS-B 계산에서도 동일한 두 최소값을 수치 정밀도 내에서 확인했다. 연속 전역 최적해를 증명하거나 연구의 frozen 결과를 재현한 것은 아니다.

[수치 출력](code/d5/outputs/D5_examples.json)에서 각도, energy, projected-gradient residual 및 grid 비교를 확인할 수 있다. 두 부호 후보의 likelihood가 같아지는 관측 대칭과 prior가 서로 다른 sign path에 선호도를 부여하는 효과를 구별한다.

## D-5.7. MAP와 posterior mass는 왜 다른가?

MAP는 밀도가 가장 높은 점을 선택한다. 여러 basin의 넓이가 다르면 최저 에너지 하나만으로 전체 확률 질량을 정할 수 없다. 예를 들어 1차원 Gaussian 모양의 두 basin에서 $E_1=0,h_1=100$, $E_2=1,h_2=1$이라면 국소 Gaussian 적분의 비율은 $\exp(-E_2)/\sqrt{h_2}$ 대 $\exp(-E_1)/\sqrt{h_1}$, 즉 약 3.68이다. 더 높은 최소 에너지의 두 번째 basin이 더 큰 근사 mass를 가질 수 있다. 이 예는 서로 충분히 분리된 내부 basin의 국소 근사이다.

후보가 누락되면 normalization 자체가 제한된 catalog에 대해 이루어진다. Beam width는 신뢰수준이 아니며, truth를 알고 있는 검증용 simulator와 실제 inference를 구별해야 한다.

## D-5.8. 연습문제와 해설

1. $r=2$이고 noisy $y=1.1$이면 오류인가? — Gaussian value-space noise에서는 가능하다. 초기화에서 clip할 수 있지만 원래 likelihood의 관측값을 임의로 바꾸면 다른 모델이 된다.
2. 실수부 posterior mean을 원에 투영한 값은 항상 joint MAP인가? — 아니다. 허수부 prior와 비대각 실수부 precision이 각도를 바꿀 수 있다.
3. 모든 $s$를 반전하면 energy는? — $v\to-v$, $u$는 동일하므로 quadratic imaginary prior에서 불변이다.
4. 왜 phase가 0일 때 gradient가 반드시 0이어야 하지는 않는가? — 하한에서 양의 gradient는 feasible 방향으로 energy가 증가한다는 뜻이다.
5. 가장 낮은 energy의 후보를 발견하면 모든 가능한 후보의 확률을 알 수 있는가? — 아니다. 발견되지 않은 basin, curvature, boundary, normalization이 남는다.
6. 실제 실험에서 $r$가 불확실하면? — magnitude observation의 likelihood, noise covariance 및 calibration을 명시하여 함께 추론해야 한다.

**실행 자료:** [계산 코드](code/d5/D5_inverse_problem_map.py) · [실행 안내](code/d5/RUN.md) · [검증](code/d5/VERIFICATION.md) · [출처](code/d5/provenance.csv).

**다음:** D-6에서는 sign path의 조합 폭발과 fixed-lag innovation을 이용한 유한 beam search, reflection 및 multistart mode discovery를 다룬다.
