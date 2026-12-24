# D-4. Gaussian process와 공분산 (covariance)

**선행 지식 / Prerequisites:** [D-1 복소 valley coupling](D1_complex_valley_coupling.md), [D-2 관측 모형](D2_g_factor.md), [D-3 반사 모호성](D3_global_symmetry.md), 다변량 Gaussian 분포와 선형대수.

**핵심 결론 / Takeaway:** GP는 공간적으로 연결된 복소 결합 후보에 확률적 구조를 부여한다. 잠재장 공분산과 관측 잡음 공분산은 별개이며, 공간 prior가 folded observation의 정확한 대칭을 관측 정보로 바꾸는 것은 아니다.

**근거:** Paper 3, *Recovering valley landscapes for coherent silicon shuttling by multimodal inference* (2026-11-22), Sec. II.F, Methods V.C/H, Eqs. (1)–(2). 일반 GP 유도는 교육용이며 원본 archive 구현을 재실행한 것이 아니다. 공개 이론 참고: Rasmussen & Williams, [Gaussian Processes for Machine Learning](https://gaussianprocess.org/gpml/), Ch. 2, 4.

## D-4.1. 왜 공간적 prior가 필요한가?

D-3에서 $r_i=|\Delta(x_i)|$ 및 $c_i=\cos\phi_i$를 정확히 알더라도

$$
u_i=r_ic_i,\qquad v_i=s_i r_i\sqrt{1-c_i^2},\quad s_i\in\{-1,+1\}
$$

이므로 여러 sign path가 가능하다. 점별 측정만 보면 두 부호의 가능도는 같다. 그러나 양자점이 연속적으로 이동하면 인접 위치의 파동함수가 겹치고, 동일한 계면 무질서의 영향을 받을 수 있다. 가까운 위치의 결합이 관련되어 있다는 가정을 공간 prior로 표현한다. 이는 실험적으로 측정된 새로운 관측이 아니라, 물리적으로 동기를 부여한 통계적 모형이다.

## D-4.2. Gaussian process 정의

실수 함수 $f(x)$에 대해 임의 유한한 입력 $x_1,\ldots,x_N$에서의 벡터가

$$
\mathbf f=(f(x_1),\ldots,f(x_N))^\top\sim\mathcal N(\mathbf m,K),
\qquad K_{ij}=k(x_i,x_j)
$$

를 만족하는 함수 분포를 Gaussian process라 한다. 평균 함수 $m(x)$와 양의 준정부호 공분산 함수 $k$가 이를 정한다. GP는 하나의 smooth curve가 아니라 가능한 함수들의 확률 분포이다.

Squared-exponential (SE, RBF) kernel:

$$
k(x,x')=\sigma_f^2\exp[-(x-x')^2/(2\ell_f^2)].
$$

$\sigma_f$는 각 성분의 표준편차(여기서는 µeV), $\ell_f$는 공간 길이척도(nm). $K$의 단위는 µeV²이고 상관계수는 무차원이다. $\ell_f$에서 correlation은 $e^{-1/2}\approx0.607$, $2\ell_f$에서는 $e^{-2}\approx0.135$이다. $\ell_f$는 일반적으로 dot radius와 동일한 물리량이 아니다. SE prior는 매우 매끄러운 함수에 가중치를 주며, 실제 계면·유효 양자점 물리가 이 kernel family로 충분히 설명되는지는 별도 문제다.

![SE covariance and sample functions](figures/D4-01_gp_prior.svg)

*그림 D4-1. 합성 입력의 correlation curve 및 GP sample. 같은 난수 방향에서 length scale 변화가 함수의 공간 구조에 미치는 영향을 비교한다.*

## D-4.3. 복소 latent field

$\Delta=u+iv$에서 실수부와 허수부를 독립이고 같은 zero-mean GP로 놓는 교육용/등록 simulator 구조를 생각하자.

$$
\mathbf u,\mathbf v \stackrel{\rm independent}{\sim}\mathcal N(0,K).
$$

각 Cartesian 성분의 분산은 $\sigma_f^2$이므로 $\mathbb E|\Delta|^2=2\sigma_f^2$. 따라서 complex RMS amplitude와 component scale을 혼동하면 factor $\sqrt2$가 생긴다. 이 isotropic prior는 전체 conjugation과 일정한 위상 회전에 불변이다. 관측 모형은 그 중 일부 대칭만 유지한다(D-3).

고정된 magnitude에서 $u=r\cos\phi$, $v=sr\sin\phi$로 parameterize하면 두 성분은 더 이상 독립 Gaussian 표본처럼 자유롭게 움직이지 않는다. prior와 magnitude 조건, 관측을 합친 문제이다.

## D-4.4. 관측 잡음과 latent covariance 구별

Paper 3의 최종 matched-simulator gate는 retained magnitude $r_i$를 정확히 조건화한다. 그때 folded channel은

$$
\mathbf y=H\mathbf u+\boldsymbol\epsilon,
\quad H=\operatorname{diag}(1/r_i),\quad
\boldsymbol\epsilon\sim\mathcal N(0,R).
$$

$H$는 µeV⁻¹, $\mathbf y$는 무차원 cosine 관측이다. $R$은 이 value-space observation noise의 covariance로 무차원 제곱 단위이다. 잡음은 latent field와 독립으로 가정한다. Gaussian noise를 직접 $\phi$에 더하거나 noisy cosine을 먼저 clip/arccos 하는 모형과 동일하지 않다. $r_i=0$에서는 이 관측식이 정의되지 않으며 별도 관측 모형이 필요하다.

| covariance | 의미 | 공간 길이척도 |
| --- | --- | --- |
| $K$ | latent Cartesian coupling 성분의 공간 covariance | $\ell_f$ |
| $R$ | 측정 오차 또는 등록 simulator noise의 공간 covariance | $\ell_n$ |
| $S=HKH^\top+R$ | folded 관측의 주변 covariance | 두 효과의 합 |
| $C_{\rm Re}$ | 선형 실수부 조건부 covariance | 입력 및 관측에 따라 결정 |

같은 $K$에서 $R$의 off-diagonal을 바꾸면 관측 정보의 조합이 달라진다. 예를 들어 두 점에서 같은 분산의 오차가 양의 상관관계 $\rho$를 갖는다면 차분의 분산은 $2\sigma_n^2(1-\rho)$, 평균의 분산은 $\sigma_n^2(1+\rho)/2$이다. 상관이 크다고 모든 방향의 불확실성이 작아지는 것은 아니다.

## D-4.5. Gaussian conditioning 유도

먼저 선형 Gaussian 부분만 분리한다. 평균이 0인 $\mathbf u$와 관측 $\mathbf y$의 결합분포는

$$
\begin{pmatrix}\mathbf u\\\mathbf y\end{pmatrix}
\sim \mathcal N\left(0,\begin{pmatrix}K&KH^\top\\HK&HKH^\top+R\end{pmatrix}\right).
$$

$S=HKH^\top+R$라 두고, $\mathbf w=\mathbf u-KH^\top S^{-1}\mathbf y$를 정의하면

$$
\operatorname{Cov}(\mathbf w,\mathbf y)=KH^\top-KH^\top S^{-1}S=0.
$$

공동 Gaussian이므로 $\mathbf w$와 $\mathbf y$는 독립이다. 따라서

$$
\boxed{\mathbf m_{\rm Re}=KH^\top S^{-1}\mathbf y},
\qquad
\boxed{C_{\rm Re}=K-KH^\top S^{-1}HK}.
$$

이것은 Paper 3 Eq. (2)와 같은 algebra이다. 단, 알려진 $r$로 $H$를 고정한 **실수부 Gaussian 부분의 조건화**이다. $r_i^2=u_i^2+v_i^2$라는 원 제약, sign path, 비선형 phase profiling까지 포함한 최종 posterior가 이 Gaussian 하나라는 뜻은 아니다. $m_{\rm Re}$가 $[-r_i,r_i]$를 벗어날 수도 있으므로 물리적 원 제약을 이후 단계에서 다룬다.

실제 계산은 역행렬을 직접 만드는 대신 Cholesky factorization $S=LL^\top$ 및 triangular solve를 사용한다. 예제에서는 NumPy solve를 사용한다. 대칭성 및 positive definiteness를 점검하며, jitter가 필요하면 추가 크기를 명시한다(물리 noise와 구별).

![Linear Gaussian conditioning](figures/D4-02_conditioning.svg)

*그림 D4-2. 합성 cosine 입력에 대해 같은 latent covariance와 서로 다른 관측 noise correlation으로 얻은 실수부 선형 조건부 평균 및 95% 주변 Gaussian interval. 이 interval은 최종 valley posterior 또는 Qv interval이 아니다.*

## D-4.6. 작은 수치 예제

두 점 $x=(0,20)$ nm, component scale 1 µeV, latent length scale 20 nm이면

$$
K=\begin{pmatrix}1&e^{-1/2}\\e^{-1/2}&1\end{pmatrix}\,\mu{\rm eV}^2.
$$

$r=(2,2)$ µeV, $H=I/2$, $\mathbf y=(0.3,-0.1)$, noise std 0.1을 사용한다. 먼저 independent noise $R=0.01I$와 correlated noise $R=0.01\begin{pmatrix}1&0.8\\0.8&1\end{pmatrix}$를 비교한다. [실행 코드](code/d4/D4_gaussian_process.py)는 각각 $S,m,C$를 출력하고 posterior covariance가 symmetric PSD이며 prior covariance보다 PSD 순서에서 작거나 같음을 검사한다.

실행 결과 (평균 단위 µeV, 공분산 고유값 단위 µeV²):

| Noise correlation | 조건부 평균 $m_1,m_2$ | $C_{\rm Re}$ 고유값 (오름차순) |
| --- | --- | --- |
| 0 | 0.558230, −0.167947 | 0.036309, 0.039028 |
| 0.8 | 0.583450, −0.200608 | 0.007841, 0.068912 |

[전체 수치 결과](code/d4/outputs/D4_examples.json). 한 eigen-direction에서는 더 좁아지고 다른 방향에서는 더 넓어지는 것을 확인할 수 있다.

Correlation $\rho=0.8$이면 평균 방향의 noise variance는 독립 경우의 1.8배, 차분 방향은 0.2배이다. 따라서 각각의 정보량이 달라진다. 이것은 관측 noise correlation이 주어졌다는 조건부 계산이며 실제 장치의 noise covariance를 측정한 것이 아니다.

## D-4.7. 허수부의 fixed-lag GP innovation

$K$를 사용한 전체 Gaussian prior energy는 $\frac12\mathbf v^\top K^{-1}\mathbf v$이다. 위치 순서를 고정하고 Gaussian conditional recursion으로 쓰면, 앞선 점들 $P_j$에 대해

$$
W_j=K_{j,P_j}K_{P_j,P_j}^{-1},
\quad V_j=K_{jj}-W_jK_{P_j,j},
\quad v_j|v_{P_j}\sim\mathcal N(W_jv_{P_j},V_j).
$$

빈 predecessor 집합에서는 mean 0, variance $K_{jj}$. $A$의 대각은 1이고 predecessor 위치에는 $-W_j$를 두면 $A\mathbf v$가 innovation vector이다. $D=\operatorname{diag}(V_j)$로 쓰면

$$
\frac12\|D^{-1/2}A\mathbf v\|^2
=\frac12\sum_j\frac{(v_j-W_jv_{P_j})^2}{V_j}.
$$

전체 predecessor를 쓰면 정확한 Gaussian factorization이다. 최근 $L$개만 사용하는 fixed-lag representation은 일반 SE GP에 대해서는 근사이다. Paper 3은 registered lag 12를 사용한다. 이는 상관 길이가 12 nm라는 뜻이 아니며, grid spacing과 kernel의 길이척도는 별개이다. $V_j$가 매우 작거나 수치적으로 음수가 되면 안정적인 factorization 및 jitter/conditioning을 점검해야 한다.

![Full and fixed-lag innovation weights](figures/D4-03_innovations.svg)

*그림 D4-3. 교육용 SE covariance에서 full recursion과 lag-3 recursion의 innovation matrix 및 특정 sign path의 energy를 비교한다. 원래 연구의 lag-12 solver를 재현한 것이 아니다.*

실행 예제의 full innovation energy와 direct solve energy는 각각 0.45564081338017626, 0.4556408133801761로 일치한다. lag-3 energy는 0.536190325139909로 다르다. 이는 유한 lag가 정확한 SE prior의 energy를 일반적으로 유지하지 않음을 보여 주는 합성 예제이다.

이 representation은 이전 부호 선택에 따라 다음 $v_j$의 innovation penalty가 달라지는 이유를 설명한다. Beam search 및 joint MAP에서 이 구조를 사용할 수 있지만 finite lag와 beam budget은 독립된 근사이다.

## D-4.8. Paper 3의 등록 설정 및 해석 한계

Methods V.C는 Appendix-F-aligned known-truth simulator의 Cartesian SE-GP construction과 component scale $\sqrt{0.5}\times61.4\,\mu{\rm eV}$, latent spatial scale 약 17.3 nm를 보고한다. Folded/value-space channel은 등록된 2.5% correlated source-noise convention, 최종 matched gate의 noise correlation model은 100 nm이다. 이들은 각각 다른 역할의 scale이다. 해당 noise kernel의 정확한 정규화·생성 구현은 원본 archive를 확인하기 전 단정하지 않는다.

Sec. II.F의 prior-scale misspecification diagnostic은 생성 scale을 17.3 nm로 고정하고 inference scale만 변경한다. 원고 보고값: 17.3 nm에서 26/50 quotient-sign recovery, 18.2 nm에서 22/50, 30 및 60 nm에서 0/50. 이 비교는 **plug-in initializer**의 prior-scale sensitivity이며 final v3 전체 posterior의 robustness 또는 Matérn 등 kernel family robustness가 아니다. 독립적인 device valley-splitting autocorrelation에서 보고된 dot radius $18.2\pm0.2$ nm는 관련 물리적 정보이나 GP length parameter와 자동으로 동일시할 수 없다.

이 수치는 원고 보고값으로만 기록한다. 원고에서 제공하는 empirical/reconstruction data, 원본 likelihood 및 release 재현은 별도 확인 대상이다. $K,R$의 선택이 실제 장치에서 타당하다는 결론도 내리지 않는다.

## D-4.9. 개념 질문과 연습문제

1. GP는 단일 곡선인가? — 아니다. 모든 유한한 점 집합에 대한 일관된 다변량 Gaussian 분포이다.
2. SE에서 두 점이 $\ell_f$만큼 떨어지면 상관계수는? — $e^{-1/2}$.
3. $\sigma_f$가 component std이면 complex RMS는? — 두 성분 독립·동일 분산에서 $\sqrt2\sigma_f$.
4. 왜 noise covariance의 length scale과 latent covariance의 length scale이 다른가? — 하나는 실제 latent field의 공간 변화에 대한 prior이고 다른 하나는 관측 오차의 상관 구조이다.
5. $H=I$이고 $R\to0$이면 양의 정부호 $K$에서 조건부 결과는? — 평균 $\mathbf y$, covariance 0. 반대로 $R=tI$, $t\to\infty$이면 prior로 돌아간다.
6. Gaussian 실수부 posterior 하나로 전체 sign ambiguity가 해소되는가? — 아니다. 원 제약과 부호 경로 및 허수부 prior가 남는다.
7. full predecessor recursion과 fixed lag의 차이? — full은 정확한 factorization이고 finite lag는 장거리 conditional dependence를 생략한다.
8. 100 nm를 quantum dot radius로 해석할 수 있는가? — 아니다. 등록된 관측 noise model의 scale이다.

**실행 자료:** [D-4 Python](code/d4/D4_gaussian_process.py) · [실행 안내](code/d4/RUN.md) · [검증 기록](code/d4/VERIFICATION.md) · [출처](code/d4/provenance.csv).

**다음:** D-5에서 $u=r\cos\phi$, $v=sr\sin\phi$를 넣어 Eq. (1)의 joint target, 제약된 MAP와 continuous profiling을 도출한다.
