# R2-1. 전체 7단계 실행 흐름, 순방향 위상 적분(`routes.py`) 및 합성 Ramsey 관측(`observation.py`)

> **선행 지식:** [B-1](../../B1_larmor_phase.md), [B-2](../../B2_ramsey_measurement.md), [B-6](../../B6_likelihood_optimization.md).  
> **핵심 질문:** 실제 실험 자료와 합성 benchmark를 어떻게 구분하고, 계산의 각 단계를 연결하는가?  
> **핵심 결론:** 공개된 processed profile과 source-conditioned readout은 입력이며, route-level truth와 count는 별도 자체 benchmark에서 생성한다.

---

## 1. 시뮬레이션 전체 흐름 (7단계 지도)

Paper 1의 대표 실행 스크립트 `scripts/run_e4_anchor_aware.py`의 `run_seed()` 함수는 **한 번의 합성 실험(seed 1개)** 을 아래 7단계로 실행합니다. 아래는 단일 seed의 계산 흐름을 개념적으로 순서화한 지도입니다.

| 단계 | 무엇을 하는가? | 핵심 코드 진입점 | 설계 의도 (왜 필요한가?) |
| :---: | :--- | :--- | :--- |
| **① 입력 준비** | 공개 65점 $f_L(x)$ 표, 경로 집합, 판독 품질($C, A, \eta$) 로드 | `routes.py::EffectiveProfile`, `pilot.py::build_route_sets` | 공개 자료에 근거한 거리·주파수·시간·판독 스케일의 benchmark 구성 |
| **② 정답 위상 계산** | PCHIP 적분으로 각 경로의 참 위상 $\theta_r^{\mathrm{true}}$ 계산 | `routes.py::profile_route_phase_rad` | 가상 데이터를 만들고 최종 오차를 채점할 합성 truth 생성 |
| **③ 가상 Ramsey 측정** | 참 위상에서 2단계 이항분포로 spin-up 횟수(counts) 생성 | `observation.py::simulate_aggregated_ramsey` | 자체 설정한 유한 샷 예산(131,072)과 source-conditioned 수락률($\eta \approx 27.6\%$) 반영 |
| **④ Nuisance 고정** | 별도 **nuisance anchor 5개(`a01..a05`)** 로 $(\delta x, \delta f, \phi_0)$ 1회 추정·고정 | `nuisance.py::fit_common_nuisance_anchor` | 비교 대상 모든 모델(B3D/B3T 등)에 동일한 기준 오차 조건 제공 |
| **⑤ $2\pi$ 바퀴 후보 생성** | 4각도 quadrature로 대표위상 $\hat{\phi}_r \in [-\pi, \pi)$ 추출 → 계열별 beam search로 **unwrapped 후보 $z_r = \hat{\phi}_r + 2\pi k_r$** 생성 | `observation.py::estimate_wrapped_route_phase_quadrature`, `e2/mixed_duration.py::prepare_pair_pool` | 주기적 Ramsey 관측만으로는 알 수 없는 정수 바퀴 수 $k_r$ 후보군 구성 (비교 모델·초기화가 **해당 train/final pool 공유**) |
| **⑥ 선형 초기값 + NLL 최적화** | 각 unwrapped 후보 $z_r$로 ridge 최소제곱 **초기값** $(\gamma^{(0)}, c^{(0)})$ 계산 및 bounds 적용 → **원본 counts의 Bernoulli NLL + $\lambda\|c\|^2$** 를 `L-BFGS-B`로 최적화 | `e2/mixed_duration.py::fit_mixed_from_pool`, `e4/anchor_aware.py::fit_mixed_from_pool_anchor_aware` | **Paper 1의 핵심 대조 지점:** Historical(절대 $z_r$) vs Anchor-aware(절단선에서 먼 **branch anchor** 기준 차분 $z_r - z_a$) |
| **⑦ $\lambda$ 선택·재학습 및 평가** | Validation NLL/accepted shot으로 최적 $\lambda$ 선택 → `train+val` 재학습 → **보지 않은 테스트 경로 4개(`L:r03, r06, r09, r12`)** 에서 circular RMSE 평가 ($>0.3\,\text{rad}$이면 실패) | `e2/mixed_duration.py::select_lambda_and_refit_mixed`, `oracle_transfer_rmse` | 보정 모델이 새로운 경로에도 잘 전이(generalization)되는지 판정 |

> **핵심 구분 — 코드에 등장하는 두 종류의 "Anchor"**
> 1. **Nuisance anchor (Step ④, `a01..a05`):** 학습 경로와 분리된 5개 전용 경로에서 기준 오차 $(\delta x, \delta f, \phi_0)$를 미리 추정·고정하기 위한 경로.
> 2. **Branch anchor (Step ⑥, `e4/anchor_aware.py`):** 학습 경로들(`L:r01..`, `S:r01..`) 중 관측 대표위상이 $\pm\pi$ 절단선에서 가장 먼 경로를 골라 차분 기준으로 삼는 초기화 기준 경로. **핵심 개선은 branch anchor 기준 design과 target의 동시 차분입니다.**

![그림 R2.1-1. Paper 1 단일 seed 실행의 7단계 전체 파이프라인과 두 종류의 anchor 구분](figures/r2.1_01_workflow_7steps.svg)

> **그림 R2.1-1 설명:** `scripts/run_e4_anchor_aware.py::run_seed()`의 전체 데이터·연산 흐름도.  
> - **위쪽 행 (Step 1→4):** **파란 박스(Step 1, 2)** 는 공개 65점 $f_L(x)$ 프로파일로부터 참 위상 $\theta_r^{\mathrm{true}}$를 적분하는 결정론적 준비 단계, **주황 박스(Step 3)** 는 131,072 attempted shots로 합성 Ramsey count를 샘플링하는 단계, **보라 박스(Step 4)** 는 별도 5개 nuisance anchor(`a01..a05`)로 $(\delta x, \delta f, \phi_0)$를 고정하는 단계다.  
> - **아래쪽 행 (Step 5→7):** **청록 박스(Step 5)** 는 공유 unwrapped 후보군(pair pool) 생성, **빨간 박스(Step 6)** 는 Paper 1의 핵심 실험 대조(Historical vs Anchor-aware 선형 초기값 + 공통 Bernoulli NLL 최적화), **연초록 박스(Step 7)** 는 validation $\lambda$ 선택, 재학습 및 4개 unseen 테스트 경로의 circular RMSE($>0.3\,\text{rad}$ 실패 판정) 평가 단계다.  
> - **하단 빨간 배너:** Step 4의 nuisance anchor와 Step 6의 branch anchor가 서로 다른 역할임을 명시한다.

---

## 2. 공개 실험 데이터 vs 합성 벤치마크의 정확한 경계 (Step ①)

자료 해석에서 가장 먼저 구분할 것은 **무엇이 공개 QuTech 실험 기반 자료이고, 무엇이 합성 시뮬레이션인가**입니다.

### 2.1 어떤 논문의 어떤 데이터를 가져왔는가?
* **주 원전:** QuTech (TU Delft, Vandersypen 그룹) **De Smet et al. (2026)**, *"Spin qubit operations by conveyor-mode shuttling"* (`arXiv:2606.21452`, Zenodo `20413160`).
* **보조 원전:** **De Smet et al. (2025)**, *"High-fidelity single-spin shuttling in silicon"* (*Nature Nanotechnology*, Zenodo `14680253`) — conveyor 타이밍, virtual-Z 보정, Ramsey 판독 품질 스케일 참고.
* **왜 이 데이터를 썼는가?** 임의의 가짜 함수 대신, 실험 그룹이 실제 미세 자석(micromagnet) Si/SiGe 채널에서 공개한 거리(32~106 nm), 주파수(35~80 MHz), 시간(수십~수백 ns), 판독 품질 스케일을 참고해 현실적인 보정 알고리즘 벤치마크를 구성하기 위해서입니다.

### 2.2 공개 입력, 가공 자료 및 판독 설정
1. **`Supplimentary_J/larmor_freq.csv` (65-point Larmor profile):**
   * 경로마다 따로 있는 파일이 아니라, **약 $0.23\text{--}158.61\,\text{nm}$ 길이의 1차원 셔틀링 채널 1개 위의 65개 위치 $x$에서 주어진 단일 주파수 프로파일 $f_L(x)$** 입니다.
   * Paper 1의 모든 왕복 경로(`r01`~`r13`)는 **이 하나의 프로파일 위에서** 공통 출발점 $x_0 = 32.4\,\text{nm}$부터 서로 다른 끝점($38.07\text{--}106.11\,\text{nm}$)까지 왕복 적분을 계산합니다.
2. **`Supplimentary_J/diabaticity_distance.npz` (21개 oscillation scan) $\rightarrow$ E5 `0.4416 MHz RMS`의 기원:**
   * 같은 Zenodo 아카이브 안에 21개 위치($32.4\text{--}145.8\,\text{nm}$, $5.67\,\text{nm}$ 간격)의 시간 진동 데이터가 별도로 들어 있습니다.
   * 공개 진동 trace의 재피팅 결과인 21개 주파수 요약값을 Step 0 점검(`source_discrepancy.py`)에서 불러와 65점 CSV와 비교했습니다. 이 함수는 원시 진동을 직접 재피팅하는 함수가 아니라 두 처리 자료를 정합하는 함수입니다. 정합 전 RMS 차이는 선형 보간에서 $0.668\,\text{MHz}$, PCHIP에서 $0.675\,\text{MHz}$이며, 좌표 원점·전역 기준 차이를 감안해 65점 곡선을 **좌우로 이동($\Delta x_{\mathrm{reg}} = -2.4085\,\text{nm}$) + 위아래로 이동($\Delta f_{\mathrm{reg}} = +0.4230\,\text{MHz}$)** 하여 정합(registration)한 뒤에도 모양 차이로 남는 잔차 크기가 **0.4416 MHz RMS**였습니다.
   * *(주의)* 두 파일의 측정 조건 동일성이 외부 확인되지 않았으므로 이를 실제 물리적 장치 오차로 단정하지는 않습니다. 다만 **E5(profile mismatch robustness)** 에서 기준 프로파일과 참 프로파일 사이에 의도적 오차를 주입할 때, 완전히 임의의 숫자 대신 이 공개 자료 간 차이 크기 **`0.4416 MHz RMS`를 결정론적 1주기 코사인 섭동의 RMS scale로 채택** (peak amplitude와 구별)했습니다.
3. **6-파라미터 현상론적 프로파일 (`de_smet_2026_profile_review.json`):**
   * QuTech 원 논문의 Supplementary 노트북(`Fig.S13-S14.ipynb`)에 65개 점을 매끄럽게 근사하기 위해 공개된 6개 파라미터 멱함수(power-law) 식입니다:
     $$B(x) = B_{\min} + \begin{cases} a_L |x - x_0|^{p_L} & (x \le x_0) \\ a_R |x - x_0|^{p_R} & (x > x_0) \end{cases}$$
   * Paper 1 초기 검증(v4.6 `mechanism_controls.py`)에서 *"모델에 잘못된 모양(wrong shape)의 프로파일을 넣으면 어떻게 되는가?"* 를 시험할 때 임의의 함수 대신 이 공개 근사식의 모양을 가져와 적분값과 1차 미분 노름만 65점 표에 맞춘 wrong-shape 대조군으로 사용했습니다.
4. **Ramsey 판독 품질 설정 (`RamseyReadout`) — 왜 `acceptance_fraction`이 약 27.6%인가?**
   * 실제 반도체 스핀 큐비트(특히 Pauli spin blockade + 셔틀링 판독)에서는 초기화 확인(heralding/post-selection)이나 이중 판독 검증을 통과한 샷만 유효 데이터로 채택하므로 수락률이 낮아질 수 있습니다. 여기서 사용한 값은 특정 공개 trace의 source-conditioned scenario이며 일반적인 실험 수락률을 뜻하지 않습니다.
   * Paper 1은 네 개 qualified 공개 Ramsey trace 적합의 중앙값인 중심 확률($C$), 진동 진폭($A$), 수락률($\eta \approx 27.6\%$)을 고정해 현실적 잡음 수준을 구현했습니다(예: 총 131,072 attempted shots를 mixed-duration 92셀에 나누면 셀당 $1{,}424.7 \times 0.2758 \approx 393.0$ accepted shots).

![그림 R2.1-2. 단일 65점 Larmor 프로파일 위에서 정의된 경로들과 공개 데이터 대 합성 벤치마크 경계](figures/r2.1_02_profile_and_routes.svg)

> **그림 R2.1-2 설명:** Paper 1의 공개 입력과 합성 영역 구분.  
> - **(a) 단일 65점 $f_L(x)$ 프로파일:** **파란 곡선과 65개 점**은 실제 CSV가 아니라 스크립트에서 생성한 가상 프로파일의 개념도이며, **연파란 음영**이 operational 구간($32.4\text{--}106.11\,\text{nm}$), **세로 검은 점선**이 공통 출발점 $x_0 = 32.4\,\text{nm}$다. 위의 **빨강(`r01`), 보라(`r03`), 청록(`r07`), 주황(`r13`) 양방향 화살표**는 모든 경로가 이 똑같은 프로파일 위에서 서로 다른 끝점 구간을 왕복함을 보여준다.  
> - **(b) 공개 자료 대 합성 코드 경계:** 위 **파란 박스**는 De Smet et al. (2025/2026)에서 가져온 고정 입력(65점 CSV, 21-scan 정합 잔차 0.4416 MHz, 6-파라미터 근사식, 판독 품질 $C, A, \eta$), 아래 **주황 박스**는 Paper 1 코드 내부에서 생성하는 합성 위상·이항 Ramsey 카운트·알고리즘 비교 범위를 구분한다.

---

위 source-registration 값과 E5 stress scale은 R7 보고값 및 R8의 archived source summaries에 근거하며, 이 노트의 그림 스크립트로 원본 진동 trace를 재적합한 것이 아니다.

## 3. 순방향 위상 적분 (`routes.py`, Step ②)과 PCHIP 보간

### 3.1 핵심 코드와 $\gamma_{\mathrm{phys}}$의 2배 인자
`reference/v4p6/repo/experiment/src/micromagnet_phase/routes.py`의 `PrefixRoute`와 `profile_route_phase_rad()`는 등속 왕복 경로에서 누적 동적 위상을 다음 식으로 적분합니다(고정 양자화축 또는 단열 세차 가정하의 scalar phase 모델).

$$
\theta_r = 2\pi \times 10^{-3} \left[ \frac{t_{\mathrm{fwd}} + t_{\mathrm{ret}}}{x_b - x_a} \int_{x_a + \delta x}^{x_b + \delta x} f_L(x)\,dx + f_L(x_b+\delta x)t_{\mathrm{end}} + f_L(x_a+\delta x)t_{\mathrm{start}} + \delta f \cdot T_r \right]
$$

* **단위 환산:** $1\,\text{MHz}\cdot\text{ns} = 10^{-3}\,\text{cycles} \xrightarrow{\times 2\pi} 2\pi \times 10^{-3}\,\text{rad}$.
* **왕복 2배 인자:** 정지 시간이 없고 $\delta f = 0$이면 $\theta_r = \gamma_{\mathrm{phys}} S_r$로 줄어들며, 기준 편도 거리 $77.76\,\text{nm}$, 기준 **편도** 시간 $96\,\text{ns}$ $\implies$ **왕복** 시간 $192\,\text{ns}$를 대입하면:
  $$\gamma_{\mathrm{phys}} = 2\pi \times 10^{-3} \times \frac{192}{77.76} = 0.0155140378\,\text{rad/(MHz}\cdot\text{nm)}$$
* **두 적분 함수의 역할 구분:**
  * `profile_route_phase_rad`: 실제 왕복 시간(`transit_time_per_nm`)을 곱해 물리 위상(rad) 반환 (**참값 생성 및 B4 모델**).
  * `spatial_profile_integral_MHz_nm`: 시간을 곱하지 않고 순수 공간 적분 $S_r$ ($\text{MHz}\cdot\text{nm}$)만 반환 (**B3, B3D, B3T 모델**에서 $\gamma$를 자유 파라미터 또는 비율 제약으로 적합하기 위함).

### 3.2 왜 선형 보간 대신 PCHIP을 썼는가? ($\delta x$ 최적화와의 관계)
* **PCHIP (피칩):** **P**iecewise **C**ubic **H**ermite **I**nterpolating **P**olynomial.
  * **선형 보간 ($C^0$):** 65개 점(매듭, knot)마다 직선이 꺾여 기울기가 불연속입니다.
  * **일반 3차 스플라인 ($C^2$):** 2차 미분까지 부드럽지만 급변 구간 옆에서 데이터에 없는 가짜 출렁임(overshoot)이 생깁니다.
  * **PCHIP ($C^1$):** **1차 미분(기울기)은 연속**이면서 구간 내 **단조성(overshoot 없음)** 을 지키며, 다항식이므로 `.antiderivative()`로 정확한 해석적 적분을 제공합니다. 또한 `extrapolate=False`로 범위 밖 외삽을 차단합니다.
* **"논문 최적화는 $\gamma, c$인데 $\delta x$ 최적화는 어디서 나오나?"**
  코드에서 **$\delta x$를 직접 움직이며 최적화하는 곳이 두 군데** 있습니다:
  1. **Step 0 (사전 데이터 정합, `source_discrepancy.py`):** 21개 진동 피팅을 65점 표에 겹칠 때 $\min_{\delta x, \delta f}\sum[f_{21}(x_i) - (f_{65}(x_i+\delta x)+\delta f)]^2$를 풉니다.
  2. **Step ④ (Nuisance anchor 적합, `nuisance.py`):** Step ⑥에서 $\gamma, c$를 최적화하기 **직전에**, 별도 anchor 경로 5개(`a01..a05`)의 Ramsey 데이터로 $(\delta x, \delta f, \phi_0)$를 `L-BFGS-B`로 먼저 최적화해 고정합니다.
* **"통과한다"의 의미와 끝점 $x_b$에서 기울기가 필요한 이유:** 65개 데이터 점은 채널 위에 평균 간격 $2.475\,\text{nm}$ (비균일)의 매듭(knot)입니다. 전자가 끝점 $x_b$를 넘어가는 것이 아니라, 최적화기가 모르는 위치 오차 $\delta x \in [-5, +5]\,\text{nm}$를 슬라이딩하며 테스트할 때 평가 지점 $x_b + \delta x$가 여러 개의 데이터 매듭과 **일치했다가 지나갑니다.** 이때 미분 기반 최적화기가 오차 함수 $J(\delta x)$를 $\delta x$로 미분하면서 보간 함수의 기울기 $f'_L$이 두 방식으로 등장합니다.
  1. **Step 0 (`source_discrepancy.py`, 적분 없이 직접 평가):** 오차의 **1차 미분**에 바로 $f'_L(x_i + \delta x)$가 나타납니다. 선형 보간($C^0$)은 매듭을 지날 때마다 기울기가 계단처럼 점프해 정합 목적함수에 비매끄러운 지형 및 복수 최솟값이 나타날 수 있습니다(`linear_interpolation_objective_scan`은 원 자료에 대한 별도 진단).
  2. **Step ④ (`nuisance.py`, 경로 적분 $I(\delta x) = \int_{x_a+\delta x}^{x_b+\delta x} f_L(x)\,dx$):** 미적분학의 기본정리에 의해 적분값의 1차 미분은 양 끝점의 함숫값 차이이고, `L-BFGS-B`가 보폭 계산에 근사하는 **2차 미분(곡률)** 은 양 끝점의 기울기 차이입니다.
     $$I'(\delta x) = f_L(x_b + \delta x) - f_L(x_a + \delta x), \qquad I''(\delta x) = f'_L(x_b + \delta x) - f'_L(x_a + \delta x)$$
     *(수학적 보충)* 연속이라고 미분가능한 것은 아니지만, 여기서는 $f'_L$을 다시 미분하는 것이 아니라 **$f_L$을 먼저 적분**했기 때문에 미분 차수가 1단계 올라갑니다. PCHIP $f_L \in C^1$($f_L$ 미분가능, $f'_L$ 연속)이면 $I''(\delta x)$가 연속이 되어 적분 위상 $I(\delta x)$는 **$C^2$ 함수**(2차 미분까지 연속)가 됩니다(정지 시간 없는 순수 적분 항). 이는 매끄러운 최적화에 유리하지만 수렴이나 전역 최적해를 보장하지 않습니다. Dwell 항이 있으면 일반적으로 전체 위상은 $C^1$까지만 보장됩니다. 실제 L-BFGS-B는 Hessian을 직접 계산하지 않습니다. 반면 선형 보간($C^0$)은 $I''(\delta x)$가 매듭에서 뚝 끊깁니다.

![그림 R2.1-3. 선형 보간, 3차 스플라인, PCHIP 비교 및 위치 이동 delta_x 최적화에서의 기울기 불연속](figures/r2.1_03_pchip_vs_linear.svg)

> **그림 R2.1-3 설명:** 이산 데이터 보간법 비교와 $\delta x$ 목적함수 거동(교육용 수치 예시).  
> - **(a) 세 가지 보간법 비교:** **검은 점들**은 이산 데이터, **회색 파선**은 선형 보간($C^0$, 점마다 뾰족한 모서리 발생), **빨간 점선**은 일반 3차 스플라인($C^2$, 단차 옆에서 가짜 출렁임/overshoot 발생), **청록 실선**은 PCHIP($C^1$, 기울기가 매끄럽고 overshoot 없음)이다.  
> - **(b) $\delta x$ 이동에 따른 정합 오차:** **회색 파선**은 선형 보간 기반 오차, **청록 실선**은 PCHIP 기반 오차, **청록 수직 점선과 점**은 생성에 사용한 이동값 $\delta x = -1.35\,\text{nm}$과 합성 자료의 grid 최소점(잡음 때문에 다를 수 있음)이다. 우측 상단 삽입 그래프는 오차의 미분(기울기 $d(\mathrm{RMS})/d(\delta x)$)으로, 선형 보간(**빨간 선**)이 데이터 매듭을 지날 때마다 불연속 기울기를 만들 수 있는 반면 PCHIP(**청록 선**)은 연속적으로 변함을 보여준다.

---

## 4. 합성 Ramsey 관측 (`observation.py`, Step ③)과 Bernoulli NLL

### 4.1 2단계 이항분포 샘플링 (`simulate_aggregated_ramsey`)
131,072번의 샷을 셀(`경로 수 × 4개 분석 위상`)에 균등 배분(`_balanced_counts`)한 뒤, 각 셀마다 이항분포를 두 번 뽑아 충분통계량 `(attempted_shots, accepted_shots, success_count)`을 생성합니다.
1. **1차 이항분포 (유효 샷 선별):** `accepted = rng.binomial(attempted, eta)` — 합성 accept/reject 표본. 개별 실패 원인을 모델링하는 것은 아니다.
2. **2차 이항분포 (양자 스핀 측정):** `successes = rng.binomial(accepted, p)` — 이론 확률 $p = C + A\cos(\theta_r + \phi_0 + \alpha)$ (부호 `+alpha` 관례)로 spin-up 횟수 생성.

### 4.2 왜 0/1 횟수 데이터에서는 SSE 대신 Bernoulli NLL을 목적함수로 쓰나?
* **목적함수(Objective function):** 최적화기(`L-BFGS-B`)가 최소화하려는 벌점(오차) 점수.
* **Bernoulli count NLL (`bernoulli_count_nll`):**
  $$\mathrm{NLL}(\boldsymbol\beta) = -\sum_{\text{cell}} \Big[ s \ln p(\boldsymbol\beta) + (n_{\mathrm{acc}} - s) \ln(1 - p(\boldsymbol\beta)) \Big]$$
  *(주의: 거절된 샷을 spin-down으로 오인하지 않도록 `attempted`가 아닌 `accepted` 샷 $n_{\mathrm{acc}}$만 사용합니다.)*
* **단순 오차 제곱합(SSE) 대비 세 가지 특징:**
  1. **샷 수 신뢰도 자동 반영:** 7/10 ($\hat{p}=0.70$)과 70/100 ($\hat{p}=0.70$)은 비율이 같아 unweighted proportion SSE는 동일 취급하지만, NLL은 샷이 10배 많은 쪽의 벌점 벽을 정확히 **10배 더 가파르게** 만들어 신뢰도를 자동 가중합니다.
  2. **경계($p \to 0, 1$)에서의 강한 경고:** 예측 확률이 $p=0.05$인데 실제로 spin-up이 나오면 SSE는 $(1-0.05)^2 = 0.90$에 불과하지만, NLL은 $-\ln(0.05) = 3.00$으로 치솟아 모순된 모델을 강하게 배제합니다.
  3. **주기성 보존:** 원본 확률 $C + A\cos(\theta_r + \phi_0 + \alpha)$는 $\theta_r$의 매끄러운 주기 함수이므로 $\pm\pi$ 경계에서 끊기지 않고 최적화됩니다.

![그림 R2.1-4. 0/1 카운트 데이터에서 Bernoulli NLL과 오차 제곱합(SSE)의 동작 비교](figures/r2.1_04_nll_vs_sse.svg)

> **그림 R2.1-4 설명:** 0/1 스핀 측정 데이터에서 Bernoulli NLL이 표준 목적함수인 이유.  
> - **(a) 샷 수에 따른 자동 가중치:** 가로축은 모델 예측 확률 $p(\theta)$, 세로축은 최솟값 대비 초과 벌점 $\Delta\mathrm{NLL}$이다. **파란 실선**(70/100 샷)은 같은 관측 비율 $\hat{p}=0.70$(**검은 점**)을 가진 **청록 파선**(7/10 샷)보다 벌점 벽이 10배 가파르다. 반면 **주황 점선**(단순 제곱오차)은 샷 수 $n$ 정보를 전혀 반영하지 못한다.  
> - **(b) 단일 spin-up 관측 시 경계 거동:** **빨간 실선**($-\ln p$)은 $p \to 0$에서 무한대로 발산해 잘못된 확신($p=0.05 \to 3.00$)에 강한 벌점을 주지만, **주황 파선**($(1-p)^2$)은 최대 1로 제한되어($0.90$) 경계에서 유계인 proper scoring rule이다. NLL과 다른 손실이며, shot-weighted SSE나 binomial variance를 반영한 대안도 가능하다.

---

## 5. Quadrature 추정, Unwrapped 선형 초기값, Nuisance vs Branch Anchor (Step ④–⑥ 연결)

### 5.1 Quadrature(90° 직교 성분)와 Step ⑥ 최적화 지형
* **Quadrature란?** $90^\circ$($\pi/2$) 위상 차이가 나는 두 직교 성분($\cos$과 $\sin$)을 뜻합니다. 확률식 $p(\alpha) = C + A\cos(\Phi + \alpha)$에 네 각도 $\{0, \pi/2, \pi, 3\pi/2\}$를 대입하면 중심 $C$가 소거됩니다. 유한 샷에서는 아래 성분을 추정량으로 사용하며 단위원에 정확히 놓일 필요는 없습니다:
  $$\cos\hat{\Phi} = \frac{p_0 - p_{180}}{2A}, \qquad \sin\hat{\Phi} = \frac{p_{270} - p_{90}}{2A} \implies \hat{\phi}_r = \mathrm{wrap}\big(\mathrm{atan2}(\sin\hat{\Phi}, \cos\hat{\Phi}) - \phi_0\big) \in [-\pi, \pi)$$
* **3단계 구분 (혼동 금지!):**
  1. **대표위상 ($\hat{\phi}_r \in [-\pi, \pi)$):** 4개 각도의 관측 count에서 quadrature로 뽑은 **감긴(wrapped)** 각도.
  2. **Unwrapped 후보 ($z_r = \hat{\phi}_r + 2\pi k_r$):** 대표위상에 beam search가 정수 바퀴 수 $k_r$을 붙여 **풀어 놓은(unwrapped)** 목표 위상 벡터.
  3. **선형 초기값 ($\gamma^{(0)}, c_1^{(0)}\dots c_5^{(0)}$):** **감긴 값이 아니라 바로 이 unwrapped 후보 $z_r$** 에 대해 선형 최소제곱 $X\boldsymbol\beta \approx \mathbf{z} - \text{offset}$을 풀어 얻은 파라미터 출발점 (`pinv(X_aug) @ z_aug`).
* **Step ⑥ 최적화:** 위 선형 초기값에서 출발해, `L-BFGS-B`가 **원본 counts의 주기적 Bernoulli NLL + $\lambda\|c\|^2$** 지형의 국소 최적화를 수행합니다(거리상 가장 가까운 최솟값이 보장되는 것은 아닙니다). 첫 장시간 경로 `L:r01`의 참 위상이 $\pi - 0.0264\,\text{rad}$로 $\pm\pi$ 절단선 바로 옆이기 때문에, Historical 초기화는 공통 $2\pi$ 오프셋으로 출발점이 밀려 좋지 않은 국소해로 이어질 수 있습니다(E4 historical B3D `22/48` held-out 실패). Anchor-aware 초기화는 family별 공통 오프셋 민감성을 제거해 E4에서 `0/48` held-out 실패를 보고했습니다. 이 결과가 참 scale 또는 전역해의 회복을 보장하지는 않습니다. 최초 winding 규약은 QuTech 원전 코드가 아닌 자체 v4.6 initializer입니다.

![그림 R2.1-5. Quadrature 4각도 대표위상 추출, L:r01 branch-cut 점프 및 Step 6 주기적 NLL 최적화 지형](figures/r2.1_05_quad_init_opt.svg)

> **그림 R2.1-5 설명:** Quadrature 추정과 Step 6 최적화의 개념도.  
> - **(a) Quadrature 단위원과 `L:r01` 절단선 문제:** 가로축은 $\cos\hat{\Phi}$($p_0 - p_{180}$), 세로축은 $\sin\hat{\Phi}$($p_{270} - p_{90}$), 왼쪽 **빨간 굵은 선**이 $\pm\pi$ branch cut이다. **파란 화살표**는 `L:r01`의 명목 위상($\pi - 0.0264\,\text{rad}$), **주황 파선 화살표**는 작은 잡음으로 절단선을 넘어 $+\pi \to -\pi$로 점프한 관측 대표위상을 나타낸다.  
> - **(b) Step 6 주기적 NLL 지형 (1차원 단면 예시):** **검은 곡선**은 인위적으로 만든 1차원 다중 최소점 예시이며 실제 count NLL 계산 결과가 아니다. **빨간 사각형**(Historical 초기값)은 $2\pi$ 오프셋 때문에 밀려나 왼쪽 **다른 골짜기(빨간 원)** 로 이동할 수 있음을 보여주는 도식인 반면, **청록 마름모**(Anchor-aware 초기값)는 같은 예시 지형 위에서 예시의 낮은 energy 쪽(**청록 원**)으로 이동한다. 원고의 held-out 성공은 참 파라미터 회복을 입증하지 않는다.

### 5.2 Step ④ Nuisance Anchor 5개(`a01..a05`)에서 왜 $\delta x$와 $\delta f$를 따로 추정하나?
* **위치 오차 $\delta x$:** $f_L(x + \delta x)$ 적분 안에 들어가므로 **경로 위치와 기울기에 따라 다르게** 작용합니다. 즉, 위치가 밀려 생기는 주파수 변화는 이미 $\delta x$ 안에 포함됩니다.
* **전역 주파수 오프셋 $\delta f$:** 위치 이동과 무관하게 외부 자기장 드리프트나 기준 발진기 오차처럼 **모든 위치에 균일하게 더해지는 주파수 오프셋**입니다. 따라서 위상 기여가 $2\pi \cdot 10^{-3} \cdot \delta f \cdot T_r$로 **총 소요 시간 $T_r$에만 비례**합니다.
* **전역 판독 위상 $\phi_0$:** 모든 경로에 똑같은 상수($1$)로 더해집니다.
* 학습 경로와 분리된 **5개 전용 anchor 경로(`a01..a05`, long 4개 + short 1개)** 를 쓰면, 세 파라미터의 국소 phase sensitivity를 열 정규화하고 SVD로 rank 3인지 확인합니다. 적합된 nuisance에서 rank 미달이면 중단합니다. Full rank는 국소 진단이며 유일한 전역해, 정확한 추정 또는 불확실성 평가를 보장하지 않습니다.

![그림 R2.1-6. Unwrapped 후보를 이용한 선형 최소제곱 초기값 계산 및 Step 4 nuisance 파라미터 분리 구조](figures/r2.1_06_unwrapped_ls_and_nuisance.svg)

> **그림 R2.1-6 설명:** 선형 초기화의 입력 구조와 Step 4 nuisance 분리 원리.  
> - **(a) Unwrapped 목표값 대 선형 최소제곱 (교육용 3경로 예시):** **연빨강 수평 띠**는 감긴(wrapped) 구간 $[-\pi, \pi)$이다. **주황 사각형**은 감긴 대표위상 $\hat{\phi}_r$(또는 공통 $-2\pi$ 오프셋이 낀 후보 B), **파란 원**은 정수 $2\pi$를 붙여 풀어 놓은(unwrapped) 후보 A다. **파란 실선**(후보 A 최소제곱, $\gamma^{(0)}=3.13$)은 참값 근처 초기값을 주지만, **주황 파선**(후보 B 최소제곱, $\gamma^{(0)}=0.44$)은 공통 $2\pi$ 오프셋 때문에 출발점이 크게 왜곡됨을 보여준다.  
> - **(b) Step 4 Nuisance 파라미터 분리 카드:** **파란 박스($\delta x$)** 는 $f_L(x+\delta x)$ 내부의 경로 의존 효과, **청록 박스($\delta f$)** 는 총 시간 $T_r$에만 비례하는 균일 주파수 드리프트, **보라 박스($\phi_0$)** 는 모든 경로 공통 상수 위상으로, 5개 전용 anchor(`a01..a05`)에서 국소 phase-sensitivity rank 3을 확인한다.

---

## 6. 개념 확인 및 연습문제

1. 공개 자료와 자체 시뮬레이션의 경계는? — 단일 processed profile과 readout 설정을 참고하며 경로, truth 및 counts는 자체 구성한다. QuTech 원전 분석의 실패를 고친 연구가 아니다.
2. 왜 count NLL을 쓰는가? — accepted shot별 count likelihood를 이용하고, 관측률이 같더라도 shot 수 차이를 반영하며 periodic probability를 유지한다.
3. 두 종류의 anchor는? — nuisance 전용 5경로는 위치·주파수·판독 위상 추정에 쓰고, branch anchor는 family별 관측 phase에서 선택하여 design/target을 차분한다.
4. PCHIP이 $C^2$인가? — 아니며 $C^1$이다. 이동한 양 끝점 사이의 적분은 $C^2$이나 dwell 항 및 최적화 수렴은 별도 문제이다.
5. 대표 위상은 실제 예측값인가? — 관측 count에서 추정한 wrapped phase이며 이를 lift하여 시작점을 만든다. 최종 적합과는 다르다.

**추가 구현 확인:** `run_seed()`는 calibration 23경로(5 nuisance + 9 long + 9 short), 92셀에만 합성 count를 생성한다. Truth는 held-out long 4개를 포함한 27경로에 정의한다. Training pool은 family별 5경로, refit pool은 family별 9경로로 각각 생성하며 두 모델과 두 initializer 사이에서 해당 pool을 공유한다. Validation 선택 기준은 accepted shot당 순수 count NLL이며 exact tie에서는 큰 λ를 선택한다. Missing/zero-accepted quadrature cell은 likelihood-grid fallback으로 처리한다.

---

## 참고 문헌 (R2-1 인용)

1. F. N. Fritsch and J. Butland, *SIAM J. Sci. Stat. Comput.* **5**, 300 (1984) [PCHIP interpolation].
2. R. H. Byrd et al., *SIAM J. Sci. Comput.* **16**, 1190 (1995) [L-BFGS-B].
3. M. De Smet et al., *Nat. Nanotechnol.* **20**, 866 (2025); Zenodo `10.5281/zenodo.14680253`.
4. M. De Smet et al., *"Spin qubit operations by conveyor-mode shuttling"*, arXiv:2606.21452 (2026); Zenodo `10.5281/zenodo.20413160`.
5. I. You, *Paper 1 R8 technical-discussion draft & source snapshot* (`micromagnet-control-phase`, 2026).
