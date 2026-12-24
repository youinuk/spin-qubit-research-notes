# 현상론적 모델의 결과와 한계 — 연구 요약

**선행 지식 / Prerequisites:** [4준위 시스템](02_spin_valley_4level.md)

**핵심 결론 / Takeaway:** model-form disagreement와 finite-sampling disagreement를 분리하고 비교 분모를 확인한다.

개념과 계산을 복습하기 위한 요약 노트. 그림 및 수치는 교육용 예제와 연구 보고값을 구별한다.

## 1. 수치 실험 설계: M1 / M1V / M2의 실제 구현과 CRN 통제 비교

### 1.1 M1은 2준위인가 4준위인가? (실제 코드 `phase4p6_crossterm.py` 확인)

원고 Sec. III에서는 M1을 "밸리 섹터 없는 스핀+잡음 모델(spin-only model with charge noise)"이라고 부르며, 실제 코드 `simulate_one_real()`의 구현은 다음과 같습니다 [I. You, `reproduce/phase4p6_crossterm.py`].

* **M1 (`enable_valley=False`, `enable_charge_noise=True`):**
  * 코드상 행렬 크기 자체는 M2와 똑같은 $4\times 4$ 배열과 **동일한 시간 격자 규칙 `dt_traj = hbar / (30 * Delta_v)` (실제 grid는 최소 500점·최대 N_max 제한 후 linspace)** 를 사용합니다(서로 다른 시간 간격을 쓰면 시간 이산화 수치 오차가 달라져 $\lambda_{sv}=0$일 때 $\Delta\chi_\phi=0$ 불변성 검사가 깨지기 때문입니다).
  * 대신 `enable_valley=False`가 되면 밸리 관련 항 **세 개를 모두 0**으로 둡니다: $\epsilon_v(t) = 0$, $\Delta_v = 0$, $\lambda_{sv}(t) = 0$.
  * 초기 상태가 $|+\rangle_s \otimes |0\rangle_v$이므로 밸리 상태는 전 구간에서 $|0\rangle_v$에 완전히 고정되고, 스핀만 1/f 전하 잡음 $\delta x(t)$가 포함된 자기장 $B_z(x+\delta x), B_x(x+\delta x)$ 아래에서 진화합니다.
  * **결론:** 구현은 같은 $4\times 4$ 시간 적분기 안에 넣었지만, **물리적·수학적으로는 정확히 2준위(spin-only) 진화와 동등**합니다.
* **M1V (`enable_valley=True`, `enable_charge_noise=False`):**
  * 전하 잡음 $\delta x(t) = 0$인 명목 경로 $x(t)$ 위에서 전체 4준위 Hamiltonian $H(x)$를 진화시켜 기준 밸리 누출 $P_v^{\mathrm{M1V}}$를 얻습니다.
* **M2 (`enable_valley=True`, `enable_charge_noise=True`):**
  * M1과 **완전히 동일한 전하 잡음 실현값 $\delta x(t)$** 를 공유하면서 전체 4준위 $H$를 진화시켜 $P_v^{\mathrm{M2}}$와 원형 위상 분산 $\chi_\phi^{\mathrm{M2}}$를 얻습니다.

**관측량과 좌표 규약 (r32-final 코드 확인):** `P_v_dia = rho_v[1,1]`은 fixed diabatic excited-basis occupation이며, 최종 valley-sector 고유상태 투영 `P_v_ad`와 구분한다. $\phi_s=\arg(\rho_s[0,1])$, $\chi_\phi=-2\ln|\langle e^{i\phi_s}\rangle|$ (코드는 로그 하한 적용). 이는 ensemble spin phase dispersion이며 전체 spin fidelity나 coherence magnitude와 동일하지 않다. 잡음 좌표 $x+\delta x$는 spin field에만 적용하며 $\epsilon_v$와 coupling kernel, resonance window의 $E_Z$는 nominal coordinate에서 계산한다. 이 역시 모델 가정이다. `simulate_one_real`은 midpoint Hamiltonian의 matrix exponential로 시간 진화한다.

### 1.2 Intervalley coupling과 Spin–valley coupling은 같은 것인가?

연구 해석에서 반드시 구분해야 하는 서로 다른 물리 항입니다.

* **Intervalley coupling ($\Delta(x) = |\Delta(x)|e^{i\phi_v(x)}$):** **스핀을 건드리지 않고** 두 밸리 $|+z\rangle$와 $|-z\rangle$만 섞는 순수 전하/계면 퍼텐셜 항($I_s \otimes H_v$)입니다. 이것만으로는 스핀이 뒤집히지 않으며, 두 밸리 고유상태 사이의 에너지 간격 $E_{\mathrm{VS}} = 2|\Delta|$을 결정합니다.
* **Spin–valley coupling ($H_{sv}$, 예: $\lambda_{sv}\,\sigma_x\otimes\tau_x$):** **스핀과 밸리를 동시에 연결**하는 항입니다. 밸리 간 결합 $\Delta$ 혼자서는 스핀–밸리 결합을 만들 수 없고, 여기에 예를 들어 **고유 스핀–궤도 결합(intrinsic SOC)** 또는 **미세 자석 자기장 기울기에 의한 합성 스핀–궤도 결합(synthetic SOC, $\partial_x B$)** 이 밸리 의존 궤도 상태(valley–orbit coupling)와 결합해야 비로소 스핀–밸리 행렬 요소가 생깁니다 [Hosseinkhani & Burkard, *Phys. Rev. B* **106**, 075415 (2022)].
* 따라서 둘은 **같은 것이 아니며**, M1에서는 밸리 섹터 자체($\epsilon_v, \Delta_v, \lambda_{sv}$)를 모두 꺼 둔 상태입니다.

### 1.3 교차 응답, 9-category 분류 및 CRN 통제

108개 조건(2 포켓 위치 × 9 기하 × 3 속도 × 2 결합 세기) × 4개 ansatz = 432셀 각각에서 두 교차 응답을 계산합니다.

$$
\Delta P_v = P_v^{\mathrm{M2}} - P_v^{\mathrm{M1V}} \quad (\text{문턱 } 10^{-4}), \qquad
\Delta\chi_\phi = \chi_\phi^{\mathrm{M2}} - \chi_\phi^{\mathrm{M1}} \quad (\text{문턱 } 10^{-3})
$$

각 채널을 `{improve, inactive, worsen}` 3상태로 분류해 $3\times 3 = 9$범주 설계 라벨(`robust`, `valley-trade`, `spin-trade`, `both-worsen`, 단일 채널 4종, `below-threshold`)을 부여합니다. 5개 독립 seed block을 두고, 같은 블록 내에서는 4개 ansatz가 **공통 난수(Common Random Numbers, CRN)** 를 공유하도록 변인을 통제했습니다(이전 비매칭 아카이브에서 $n=5$ 불일치율 $64.04\% \to 43.06\%$로 약 $1/3$ 감소).

![그림 2.3-1. 기준 모델(M1, M1V, M2)의 코드 구현 구조와 9범주 설계 분류 평면](figures/2.3_01_m1_m1v_m2_design.svg)

> **그림 2.3-1 설명:** Paper 2의 시뮬레이션 대조 구조와 9범주 분류 체계 (`reproduce/phase4p6_crossterm.py`, 원고 Sec. III–IV).  
> - **(a) 세 기준 모델과 교차 응답:** 위 **파란 박스(M1)** 는 `enable_valley=False`로 $\epsilon_v=\Delta_v=\lambda_{sv}=0$을 넣어 밸리가 $|0\rangle_v$에 고정된 실질적 2준위 스핀+잡음 모델, 중간 **청록 박스(M1V)** 는 잡음 없는 4준위 기준 모델, 아래 **주황 박스(M2)** 는 M1과 같은 CRN 잡음 $\delta x(t)$를 공유하는 전체 4준위 모델이다. 맨 아래 **빨간 박스**는 두 기준 대비 교차 응답 $\Delta P_v = P_v^{\mathrm{M2}}-P_v^{\mathrm{M1V}}$와 $\Delta\chi_\phi = \chi_\phi^{\mathrm{M2}}-\chi_\phi^{\mathrm{M1}}$의 정의 및 문턱($10^{-4}, 10^{-3}$)을 보여준다.  
> - **(b) 9범주 분류 평면:** 가로축은 $\Delta P_v$, 세로축은 $\Delta\chi_\phi$이며 문턱($\pm 10^{-4}, \pm 10^{-3}$)으로 나뉜 $3\times 3$ 격자다. 좌하단 **청록 칸(`robust`)** 은 두 채널 모두 개선, 우상단 **빨간 칸(`both-worsen`)** 은 모두 악화, 좌상단 **주황 칸(`spin-trade`)** 과 우하단 **파란 칸(`valley-trade`)** 은 상충, 가운데 **회색 칸(`below threshold`)** 은 두 채널 모두 문턱 미만, 나머지 4개 **연회색 칸**은 단일 채널만 문턱을 넘긴 범주다.

---

## 2. 핵심 수치 결과 4가지 (`data/t0c/analysis/*.json` 검증값)

### 2.1 전체 불일치 궤적: $D_{\mathrm{ansatz}}$ vs $D_{\mathrm{seed}}$

* **사전등록 종점 ($n_{\mathrm{real}} = 30$):** $D_{\mathrm{ansatz}} = \mathbf{0.388}$ vs $D_{\mathrm{seed}} = \mathbf{0.385}$ (거의 동일)
* **등록 확장 종점 ($n_{\mathrm{real}} = 100$):** $D_{\mathrm{ansatz}} = \mathbf{0.395}$ vs $D_{\mathrm{seed}} = \mathbf{0.298}$
* 8개 체크포인트($n = 5 \to 100$) 동안 $D_{\mathrm{seed}}$는 $0.542 \to 0.298$로 단조 감소하지만, $D_{\mathrm{ansatz}}$는 $0.369\text{--}0.395$ 구간에 그대로 머무릅니다.
* **해석 주의사항:** $n=100$에서도 $D_{\mathrm{seed}} = 0.298$로 여전히 작지 않고, 6개 ansatz 쌍 분포($0.161\text{--}0.533$)와 10개 seed 쌍 분포($0.169\text{--}0.440$)가 서로 겹치므로 **"샘플링 오차가 완전히 사라진다"** 거나 **"모델 차이가 균일하게 지배한다(uniform dominance)"** 고 말하면 안 됩니다.

![그림 2.3-2. 등록된 8개 체크포인트에서의 D_ansatz 대 D_seed 궤적 및 n=100 쌍별 분포](figures/2.3_02_trajectory_and_pairs.svg)

> **그림 2.3-2 설명:** 공개 데이터 `data/t0c/analysis/attribution_n100.json`의 실제 보고값 시각화.  
> - **(a) 체크포인트 궤적 ($n_{\mathrm{real}} = 5 \dots 100$, 로그 가로축):** **주황 실선과 채운 원**은 6개 ansatz 쌍 평균 불일치율 $D_{\mathrm{ansatz}}$, **파란 파선과 빈 사각형**은 10개 seed block 쌍 평균 불일치율 $D_{\mathrm{seed}}$다. **회색 수직 점선**은 사전등록 종점 $n=30$($0.388$ vs $0.385$), **청록 수직 점선**은 등록 확장 종점 $n=100$($0.395$ vs $0.298$)을 표시한다.  
> - **(b) $n_{\mathrm{real}} = 100$에서의 16개 쌍 분포:** 왼쪽 **주황 원 6개**는 각 ansatz 쌍의 불일치율($A/B_z=0.161$ 최하층, $B_x$ 포함 3쌍 $0.374\text{--}0.402$ 중간층, $A/A_{\mathrm{pocket}}=0.533$·$A_{\mathrm{pocket}}/B_z=0.504$ 최상층), 오른쪽 **파란 빈 사각형 10개**는 각 seed block 쌍($0.169\text{--}0.440$)이다. 가로 굵은 선은 각 집단 평균이며, **연회색 수평 음영**은 두 분포가 겹치는 구간(uniform dominance 불성립)을 표시한다.

---

### 2.2 채널 분해 및 순위 대 분류 괴리 (Post-hoc 진단)

* **채널 분해 (`posthoc_n30.json`, `posthoc_n100.json`):**
  * 밸리 누출($\Delta P_v$) 3상태 불일치 비율($D_{\mathrm{ansatz}}/D_{\mathrm{seed}}$): $n=30$에서 **0.72** ($0.257$ vs $0.355$) $\to$ $n=100$에서 **0.96** ($0.264$ vs $0.276$, 거의 균형).
  * 스핀 탈위상($\Delta\chi_\phi$) 3상태 불일치 비율: $n=30$에서 **2.95** ($0.188$ vs $0.064$) $\to$ $n=100$에서 **5.60** ($0.202$ vs $0.036$, 결합 프로파일에 압도적으로 민감).
* **순위 상관 vs 분류 일치율 (`ranking_n100.json`):**
  * 응답 크기 $|\mathcal{R}| = \sqrt{\Delta P_v^2 + \Delta\chi_\phi^2}$의 쌍별 Spearman 순위 상관 $\rho$는 전체적으로 높지만($0.850\text{--}0.978$), 9범주 분류 일치율은 $0.467\text{--}0.839$로 크게 벌어집니다.
  * 대표 반례: **$A/A_{\mathrm{pocket}}$** ($\rho = 0.967$, 분류 일치 $0.467$)와 **$A/B_z$** ($\rho = 0.978$, 분류 일치 $0.839$)는 순위 상관 차이가 겨우 **0.011**인데 분류 일치율은 **37.2%p** 차이 납니다.

![그림 2.3-3. 채널별 불일치 분해와 응답 크기 순위 상관 대 9범주 분류 일치율 비교](figures/2.3_03_channel_and_ranking.svg)

> **그림 2.3-3 설명:** `data/t0c/analysis/posthoc_n30.json`, `posthoc_n100.json`, `ranking_n100.json`의 post-hoc 진단 시각화.  
> - **(a) 채널별 3상태 불일치 막대그래프:** 각 묶음의 왼쪽 **주황 막대**는 cross-ansatz 불일치율, 오른쪽 **파란 막대**는 cross-seed 불일치율이며 막대 위 숫자가 두 값의 비율($D_{\mathrm{ansatz}}/D_{\mathrm{seed}}$)이다. **회색 수직 점선** 왼쪽의 밸리 채널($\Delta P_v$)은 $0.72\times \to 0.96\times$로 균형에 가까워지는 반면, 오른쪽의 스핀 탈위상 채널($\Delta\chi_\phi$)은 $2.95\times \to \mathbf{5.60\times}$로 ansatz 의존성이 크게 두드러진다.  
> - **(b) 순위 상관 대 분류 일치율 ($n=100$):** 가로축은 $|\mathcal{R}|$의 Spearman 순위 상관 $\rho$, 세로축은 9범주 분류 일치율이다. 6개 ansatz 쌍 중 **빨간 채운 원 2개와 빨간 점선**이 반례 쌍($A/A_{\mathrm{pocket}}$ 대 $A/B_z$: $\Delta\rho=0.011$, 분류 일치 차이 $37.2\,\text{pp}$)이며, 나머지 4개 **빈 원**은 $A_{\mathrm{pocket}}/B_z$ 및 중간대의 $B_x$ 포함 3쌍이다.

---

### 2.3 Seed-stable 후보의 프로파일 간 전이 (`holdout_n30.json`, `confirmation_n100.json`)

Discovery 블록(1–3)에서 단일 ansatz 내부의 seed 안정성만으로 고른 `robust` 후보 조건들은 holdout 블록(4–5)에서 같은 ansatz 안에서는 잘 재현되지만($n=30$: 21/25, $n=100$: 21/31), 4개 ansatz 전체로의 전이는 매우 불균일합니다.

* **$n=30$ (사전등록, $|U^{\mathrm{disc}}|=10$):** 0/4 확인 **1개**, 1/4 **2개**, 2/4 **2개**, 3/4 **2개**, 4/4 모두 확인 **3개**
* **$n=100$ (확장 확인, $|U^{\mathrm{disc}}|=13$):** 0/4 확인 **2개**, 1/4 **4개**, 2/4 **2개**, 3/4 **2개**, 4/4 모두 확인 **3개**
* *(주의: $n=100$은 $n=30$의 realization을 앞부분으로 포함하고 같은 holdout 블록을 재사용하므로 독립 재현이 아닌 확장 확인입니다.)*

![그림 2.3-4. Discovery에서 선별된 robust 후보 조건들의 holdout 교차 프로파일 전이 분포](figures/2.3_04_candidate_transport.svg)

> **그림 2.3-4 설명:** `data/t0c/analysis/holdout_n30.json` 및 `confirmation_n100.json`의 후보 전이 결과.  
> - **(a) 교차 프로파일 확인 개수 분포:** 가로축은 holdout 블록 4–5에서 해당 조건을 `robust`로 확인한 ansatz 수(0/4~4/4), 세로축은 $U^{\mathrm{disc}}$에 속한 조건 개수다. **진한 청록 막대**는 $n=30$($|U^{\mathrm{disc}}|=10$), **연한 청록 막대**는 $n=100$($|U^{\mathrm{disc}}|=13$)이다. 양쪽 모두 4개 ansatz 전체가 확인한 조건은 3개뿐이며, 0개 확인(실패) 조건도 각각 1개·2개 존재한다.  
> - **(b) 선별–검증 절차 및 주의사항 카드:** 위 **파란 박스**(Discovery 블록 1–3 선별), 중간 **청록 박스**(동일 ansatz 내 재현율 21/25, 21/31), 아래 **주황 박스**(교차 프로파일 전이 불균일성과 $n=100$ 중첩 prefix 주의점)를 단계별로 요약한다.

---


## 3. 모델의 적용 범위와 개선

고정된 현상론적 Hamiltonian과 네 공간 프로파일에 대한 민감도 비교는 해당 controlled-reference geometry의 진단적 결과이다. 미시적으로 정당화된 spin–valley matrix element나 실제 소자에서의 설계 우월성을 입증하지 않는다. 일반적인 복소 $\Delta(x)$ 대신 대리 detuning과 실수 mixing을 사용하면 가능한 valley phase 경로가 제한된다. 개선에는 미시적 결합 모형, 독립 실험 제약 및 불확실성의 구분이 필요하다.

## 연습문제와 해설

1. CRN을 사용하는 목적은? — 동일한 noise realizations로 model-form 비교를 통제한다. Cross-ansatz와 cross-seed 비교를 구분한다.
2. reported disagreement fraction의 분모는? — 조건 grid에서 비교하는 분류 결과 수. 이는 probability of physical device failure와 동일하지 않다.
3. 높은 Spearman rank correlation이 높은 category agreement를 보장하는가? — 아니다. threshold crossing은 순위와 다른 정보를 준다.
4. 현상론적 모형을 미시적 모형으로 개선하려면? — 복소 intervalley coupling과 spin–orbit matrix elements를 물리적으로 정식화하고 실험 제약으로 검증한다.

공개 연구의 출처: [spin-valley_model](https://github.com/youinuk/spin-valley_model), [r32-final](https://github.com/youinuk/spin-valley_model/releases/tag/r32-final).

## 참고 문헌 (2.3 인용)

1. A. Hosseinkhani and G. Burkard, *Phys. Rev. B* **106**, 075415 (2022).
2. M. Volmer et al., *Nat. Commun.* **17**, 5448 (2026); arXiv:2603.01844 (2026).
3. I. You, *Model-form versus finite-sampling uncertainty in micromagnet-assisted spin–valley shuttling: a periodic-reference sensitivity atlas* (JAP submission manuscript, Zenodo `10.5281/zenodo.21588784`, and `github.com/youinuk/spin-valley_model`, 2026).
