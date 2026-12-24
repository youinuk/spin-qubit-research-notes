# Spin–valley 4준위 시스템 — 연구 요약

**선행 지식 / Prerequisites:** [실리콘 valley](01_silicon_valley.md)

**핵심 결론 / Takeaway:** 4준위 텐서곱과 실제 모델의 diabatic basis 및 미시적 한계를 구별한다.

개념과 계산을 복습하기 위한 요약 노트. 그림 및 수치는 교육용 예제와 연구 보고값을 구별한다.

## 1. 왜 4준위이며, 어디서 "Hot Spot"이 생기는가?

전자는 **스핀($|\uparrow\rangle, |\downarrow\rangle$)** 과 **밸리($|v_-\rangle, |v_+\rangle$)** 두 자유도를 동시에 가집니다. 두 2준위 공간의 텐서곱(Kronecker product)으로 총 $2 \times 2 = \mathbf{4}$개의 상태가 생깁니다.

$$
|\downarrow, v_-\rangle, \qquad |\uparrow, v_-\rangle, \qquad |\downarrow, v_+\rangle, \qquad |\uparrow, v_+\rangle
$$

스핀–밸리 결합을 끄고 스핀 및 밸리 각각의 순간 고유기저를 사용하는 분리 가능한 근사에서, 각 상태의 에너지는 단순히 스핀 Zeeman 에너지($\pm E_Z/2$)와 밸리 에너지($\pm E_{\mathrm{VS}}/2$)의 합입니다(아래 표에서 최고·최저는 고정되지만 중간 두 준위의 순서는 $E_Z$와 $E_{\mathrm{VS}}$의 상대 크기에 따라 바뀜).

| 상태 | 스핀 에너지 | 밸리 에너지 | 총 에너지 (결합 전) |
| :--- | :---: | :---: | :---: |
| $\|\uparrow, v_+\rangle$ | $+E_Z/2$ | $+E_{\mathrm{VS}}/2$ | $+\frac{E_{\mathrm{VS}} + E_Z}{2}$ (최고) |
| $\|\downarrow, v_+\rangle$ | $-E_Z/2$ | $+E_{\mathrm{VS}}/2$ | $+\frac{E_{\mathrm{VS}} - E_Z}{2}$ (중간 위) |
| $\|\uparrow, v_-\rangle$ | $+E_Z/2$ | $-E_{\mathrm{VS}}/2$ | $-\frac{E_{\mathrm{VS}} - E_Z}{2}$ (중간 아래) |
| $\|\downarrow, v_-\rangle$ | $-E_Z/2$ | $-E_{\mathrm{VS}}/2$ | $-\frac{E_{\mathrm{VS}} + E_Z}{2}$ (최저 바닥) |

여기서 가운데 두 상태 **$|\uparrow, v_-\rangle$** 와 **$|\downarrow, v_+\rangle$** 의 에너지 차이는

$$
E(|\downarrow, v_+\rangle) - E(|\uparrow, v_-\rangle) = E_{\mathrm{VS}} - E_Z
$$

입니다. 셔틀링 중 저밸리 포켓에 진입해 $E_{\mathrm{VS}}(x)$가 줄어들다가 **$E_{\mathrm{VS}} = E_Z$** 에 닿으면, 스핀과 밸리가 정반대인 두 상태 **$|\uparrow, v_-\rangle$** 와 **$|\downarrow, v_+\rangle$** 의 에너지가 일치합니다. 이때 스핀–밸리 결합 $\lambda_{sv}$가 존재하면 두 상태가 강하게 섞여 **해당 공명 쌍의 유효 비대각 행렬원소 $V_{sv}$에 대해 크기 $2|V_{sv}|$의 회피 교차(avoided crossing)** 가 열립니다. 다른 준위와의 결합을 무시하고 $V_{sv}=\lambda_{sv}$로 놓은 교육용 2준위 예에서는 gap이 $2|\lambda_{sv}|$입니다. 공명 근처는 **spin–valley hot spot**이 될 수 있으며, 바닥 밸리의 스핀 상태가 들뜬 밸리와 반대 스핀으로 섞이면서 밸리 누출(valley leakage)과 스핀 탈위상(spin dephasing)에 영향을 줄 수 있습니다 [Yang et al., *Nat. Commun.* **4**, 2069 (2013); Huang & Hu, *Phys. Rev. B* **90**, 235315 (2014)].

![그림 2.2-1. 2 스핀 x 2 밸리 4준위 에너지 배치와 E_VS = E_Z에서의 회피 교차](figures/2.2_01_four_levels_hotspot.svg)

> **그림 2.2-1 설명:** 4준위 스핀–밸리 에너지 구조와 hot spot 개념도.  
> - **(a) 4준위 형성 도식 ($E_{\mathrm{VS}} > E_Z$):** 왼쪽 두 수평선은 밸리 단독 준위인 바닥 $|v_-\rangle$(**파란 선**)과 들뜬 $|v_+\rangle$(**주황 선**, 간격 $E_{\mathrm{VS}}$ **청록 양방향 화살표**)이다. 여기에 스핀 Zeeman 항을 더하면 각 밸리 준위가 $E_Z$(**검은 양방향 화살표**)만큼 갈라져 오른쪽 4개 준위가 된다. 아래부터 $|\downarrow, v_-\rangle$(**파랑**), $|\uparrow, v_-\rangle$(**청록**), $|\downarrow, v_+\rangle$(**보라**), $|\uparrow, v_+\rangle$(**주황**)이며, 중간 두 상태 사이의 간격(**빨간 양방향 화살표**)이 $E_{\mathrm{VS}} - E_Z$다.  
> - **(b) $E_{\mathrm{VS}}$ 변화에 따른 에너지 준위 ($E_Z = 58\,\mu\text{eV}$, $\lambda_{sv} = 6.5\,\mu\text{eV}$ 예시):** 가로축은 $E_{\mathrm{VS}}$, 세로축은 에너지($\mu\text{eV}$)다. 바깥쪽 **파란 실선**($|\downarrow, v_-\rangle$)과 **주황 실선**($|\uparrow, v_+\rangle$)은 교차하지 않는다. **회색 점선**은 결합이 없을 때($\lambda_{sv}=0$) 중간 두 상태가 그대로 교차하는 직선이며, 결합이 켜지면 **청록 실선**(혼합 하부 브랜치)과 **보라 실선**(혼합 상부 브랜치)으로 갈라진다. **빨간 수직 점선**($E_{\mathrm{VS}} = E_Z$)이 spin–valley hot spot이며, 그 위치의 **빨간 양방향 화살표**가 회피 교차 간격 $2\lambda_{sv}$를 나타낸다.

---

## 2. Paper 2 Eq. (2)의 기저 순서와 부호(`+`/`-`) 관례

Paper 2 원고(Sec. III, Eq. (2))와 실제 코드(`reproduce/phase4_step5_M2_observables.py`의 `hamiltonian_4lvl_with_coupling`)가 계산하는 4준위 유효 Hamiltonian은 다음과 같습니다 [Inuk You, JAP manuscript (2026)].

$$
H(x) = \underbrace{\frac{1}{2} E_Z(x)\, \sigma_z \otimes I_v}_{\text{① 종방향 Zeeman}}
+ \underbrace{\frac{1}{2} E_x(x)\, \sigma_x \otimes I_v}_{\text{② 횡방향 Zeeman}}
\underbrace{- \frac{1}{2}\epsilon_v(x)\, I_s \otimes \tau_z + \Delta_v\, I_s \otimes \tau_x}_{\text{③ 현상론적 밸리 블록}}
+ \underbrace{\lambda_{sv}(x)\, \sigma_x \otimes \tau_x}_{\text{④ 스핀–밸리 결합}}
$$

여기서 $E_Z(x) = g\mu_B [B_{\mathrm{ext}} + B_z(x)]$, $E_x(x) = g\mu_B B_x(x)$이며($B_{\mathrm{ext}} = 0.5\,\text{T}$, $\Delta_v = 0.5\,\mu\text{eV}$), $\sigma_i$는 스핀 파울리 행렬, $\tau_i$는 밸리 파울리 행렬입니다.

### 2.1 왜 스핀은 `+`, 밸리는 `-` 부호이고, 기저 순서가 에너지 순서와 다른가?

비대각 항을 모두 끈 대각 에너지 기준 최저 상태는 **"스핀 $\downarrow$ + 바닥 밸리($|0\rangle_v$)"** 입니다. 두 항의 부호가 반대로 보이는 이유는 $\sigma_z = \mathrm{diag}(+1, -1)$와 $\tau_z = \mathrm{diag}(+1, -1)$에서 **인덱스 0(고유값 $+1$)을 어떤 물리 상태에 배정했는가**의 차이입니다.

* **스핀 ($\sigma_z$):** 인덱스 0이 $|\uparrow\rangle$(고유값 $+1$, 높은 에너지), 인덱스 1이 $|\downarrow\rangle$(고유값 $-1$, 바닥)입니다. 따라서 $+\frac{E_Z}{2}\sigma_z$를 써야 $|\downarrow\rangle$가 $-\frac{E_Z}{2}$로 낮아집니다.
* **Paper 2 밸리 ($\tau_z$):** 코드에서 초기 diabatic 밸리를 인덱스 0($|0\rangle_v$, 고유값 $+1$)으로, 높은 diabatic 밸리를 인덱스 1($|1\rangle_v$, 고유값 $-1$, 누출 확률 `P_v_dia = rho_v[1, 1]`)로 잡았습니다. 고유값이 $+1$인 $|0\rangle_v$가 낮은 에너지($-\frac{\epsilon_v}{2}$)가 되려면 밸리 항 앞에 **마이너스($-\frac{\epsilon_v}{2}\tau_z$)** 가 붙어야 합니다.

또한 코드의 텐서곱(`np.kron(spin, valley)`)은 에너지 순이 아니라 기계적인 사전순 **`index = 2*s + v`** 로 4개 상태를 배치합니다.

| 코드 인덱스 (`2*s + v`) | 기저 상태 | 대각 에너지 (Eq. 2) | 에너지 순위 ($\epsilon_v > E_Z$ 기준) |
| :---: | :---: | :---: | :--- |
| **0** (`s=0, v=0`) | $\|\uparrow, 0\rangle$ | $+\frac{E_Z}{2} - \frac{\epsilon_v}{2}$ | 3위 (중간 아래 — hot spot 공명 쌍) |
| **1** (`s=0, v=1`) | $\|\uparrow, 1\rangle$ | $+\frac{E_Z}{2} + \frac{\epsilon_v}{2}$ | **1위 (가장 높음)** |
| **2** (`s=1, v=0`) | $\|\downarrow, 0\rangle$ | $-\frac{E_Z}{2} - \frac{\epsilon_v}{2}$ | **4위 (가장 낮은 바닥)** |
| **3** (`s=1, v=1`) | $\|\downarrow, 1\rangle$ | $-\frac{E_Z}{2} + \frac{\epsilon_v}{2}$ | 2위 (중간 위 — hot spot 공명 쌍) |

따라서 대각 에너지가 가장 낮은 기저 상태 $|\downarrow, 0\rangle$는 두 항이 모두 마이너스($-\frac{E_Z}{2}-\frac{\epsilon_v}{2}$)이며 행렬에서는 **인덱스 2(세 번째 행·열)** 에 위치합니다. 셔틀링 중 $\epsilon_v(x)$가 $E_Z$ 아래로 내려가면 인덱스 0과 인덱스 3의 에너지 순위도 뒤바뀌므로, 고정 기저 순서는 애초에 에너지 순서와 일치할 수 없습니다.

![그림 2.2-2. Eq. (2)의 부호 관례와 코드 사전순 기저(2s+v) 대 에너지 순서 대응](figures/2.2_02_basis_order_and_signs.svg)

> **그림 2.2-2 설명:** 부호 관례와 기저 순서 혼동을 해소하는 대응 도식.  
> - **(a) 스핀($+$) 대 밸리($-$) 부호 이유:** 위 **파란 박스**는 스핀에서 인덱스 1($|\downarrow\rangle$, 고유값 $-1$)이 바닥이므로 $+\frac{E_Z}{2}\sigma_z$를 쓰는 구조를, 아래 **청록 박스**는 Paper 2 밸리에서 인덱스 0($|0\rangle_v$, 고유값 $+1$)이 바닥이므로 $-\frac{\epsilon_v}{2}\tau_z$로 마이너스를 붙이는 구조를 보여준다.  
> - **(b) 코드 기저 순서와 에너지 순서 대응:** 왼쪽 네 박스는 `np.kron(spin, valley)`의 사전순 인덱스 0~3, 오른쪽 네 박스는 $\epsilon_v > E_Z$일 때 높은 에너지부터 낮은 에너지 순의 배치다. 각 상태 색상의 화살표가 두 순서의 대응을 연결하며, **파란 화살표**가 코드 인덱스 2($|\downarrow, 0\rangle$)가 비대각 항을 끈 경우 최저 대각 에너지 상태(4위)임을 보여준다.

---

### 2.2 $4\times 4$ 행렬에서 각 텐서곱 항이 연결하는 상태

코드 기저 $\{|\uparrow, 0\rangle,\ |\uparrow, 1\rangle,\ |\downarrow, 0\rangle,\ |\downarrow, 1\rangle\}$로 Eq. (2)를 전개하면 각 항이 어느 비대각 원소에 들어가는지 한눈에 보입니다.

1. **대각항 ($\frac{E_Z}{2}\sigma_z\otimes I_v - \frac{\epsilon_v}{2}I_s\otimes\tau_z$):** 상태 뒤집기 없이 4개 기저의 기본 에너지만 설정합니다.
2. **밸리만 뒤집기 ($\Delta_v\, I_s\otimes\tau_x$):** 스핀은 유지($I_s$)하고 밸리만 $0 \leftrightarrow 1$로 연결합니다($|\uparrow,0\rangle \leftrightarrow |\uparrow,1\rangle$, $|\downarrow,0\rangle \leftrightarrow |\downarrow,1\rangle$).
3. **스핀만 뒤집기 ($\frac{E_x}{2}\, \sigma_x\otimes I_v$):** 미세 자석의 정적 횡방향 표유 자기장 $B_x(x)$가 밸리는 유지($I_v$)하고 스핀만 $\uparrow \leftrightarrow \downarrow$로 기울입니다($|\uparrow,0\rangle \leftrightarrow |\downarrow,0\rangle$, $|\uparrow,1\rangle \leftrightarrow |\downarrow,1\rangle$). *(AC 마이크로파 EDSR 구동이 아닙니다.)*
4. **스핀·밸리 동시 뒤집기 ($\lambda_{sv}(x)\, \sigma_x\otimes\tau_x$):** 스핀($\sigma_x$)과 밸리($\tau_x$)를 동시에 뒤집어 반대각 위치에 들어갑니다.
   * $|\uparrow, 0\rangle \leftrightarrow |\downarrow, 1\rangle$ (인덱스 0–3, hot spot에서 공명하는 쌍)
   * $|\uparrow, 1\rangle \leftrightarrow |\downarrow, 0\rangle$ (인덱스 1–2, 에너지가 멀리 떨어진 비공명 쌍)

![그림 2.2-3. Paper 2 Eq. (2)의 4x4 행렬 구조와 각 크로네커 곱 항의 역할](figures/2.2_03_hamiltonian_4x4_matrix.svg)

> **그림 2.2-3 설명:** Paper 2 Eq. (2)의 $4\times 4$ 행렬 원소 배치와 연산자 기능.  
> - **(a) $4\times 4$ 행렬 격자:** 행과 열은 코드 기저 순서(idx 0~3)다. 셀 색상은 연산자 종류별로 구분했다: **파란 칸**(주대각선)은 기본 에너지, **청록 칸**($\Delta_v$)은 밸리만 뒤집는 결합, **주황 칸**($E_x/2$)은 스핀만 뒤집는 횡방향 Zeeman 항, **빨간 칸**(반대각선, $\lambda_{sv}$)은 스핀과 밸리를 동시에 뒤집는 결합 항이다.  
> - **(b) 크로네커 곱 요약 카드:** (a)의 네 색상과 동일한 색상으로 각 텐서곱 항이 어떤 자유도를 유지($I$)하고 어떤 자유도를 뒤집는지($\sigma_x$는 스핀, $\tau_x$는 밸리) 정리했다.

---

## 3. [핵심] 표준 미시적 물리 vs Paper 2 Eq. (2)

기존 모델을 표준 미시적 이론으로 해석하면 안 됩니다. 두 모델의 차이를 명확히 구분해야 합니다.

| 항목 | 표준 미시적 Si/SiGe 물리 | Paper 2 Eq. (2) (현상론적 response model) |
| :--- | :--- | :--- |
| **밸리 블록** | bare-valley 기저에서 $H_v(x) = \begin{pmatrix} 0 & \Delta(x) \\ \Delta^*(x) & 0 \end{pmatrix}$, $E_{\mathrm{VS}} = 2|\Delta(x)|$ | 일반적 2준위 회피 교차 모델 $-\frac{1}{2}\epsilon_v(x)\tau_z + \Delta_v\tau_x$ (가우시안 포켓 $\epsilon_v$ + 고정 $\Delta_v = 0.5\,\mu\text{eV}$) |
| **스핀–밸리 결합** | 고유 SOC 및 합성 SOC($\partial_x B$)가 밸리 의존 궤도 상태·$g$-텐서와 결합해 만든 미시적 행렬 요소 [Hosseinkhani & Burkard (2022)] | 가장 단순한 실수 연산자 $\lambda_{sv}(x)\,\sigma_x\otimes\tau_x$를 고정하고 스칼라 프로파일 $\lambda_{sv}(x)$만 4종으로 변경 |
| **연구 목적** | 계면·합금 무질서와 궤도 물리로부터 실제 소자 거동 예측 | 고정된 현상론적 모델 안에서 결합 프로파일 가정 민감도와 유한 표본 변동을 통제 비교 |

![그림 2.2-4. 표준 미시적 Si/SiGe 물리 모델과 Paper 2 현상론적 response model 비교](figures/2.2_04_standard_vs_paper2.svg)

> **그림 2.2-4 설명:** 모형의 적용 범위 비교 도식. 왼쪽 **청록색 카드**는 표준 미시적 Si/SiGe 물리(복소 $\Delta(x)$ 기반 밸리 블록, SOC·궤도 행렬 요소 기반 스핀–밸리 결합)를, 오른쪽 **주황색 카드**는 Paper 2 Eq. (2)의 현상론적 구조(대리 detuning $\epsilon_v(x)$와 고정 $\Delta_v$, 고정 연산자 $\sigma_x\otimes\tau_x$ 및 4개 스칼라 프로파일)를 나란히 대조해 보여준다.

---

### 3.1 기존 모델에 밸리 위상 변화가 정말 없는가?

아니다. Paper 2의 $H_v=-\epsilon_v(x)\tau_z/2+\Delta_v\tau_x$를 일정한 기저 회전으로 $H'_v=\Delta_v\tau_x+\epsilon_v(x)\tau_y/2$로 쓸 수 있다. 이 규약에서 $\Delta_{\rm eff}(x)=\Delta_v-i\epsilon_v(x)/2$이고, 그 크기와 위상은 모두 $\epsilon_v(x)$에 따라 변한다. 실제로

$$
[H_v(x_1),H_v(x_2)]=-i\Delta_v[\epsilon_v(x_1)-\epsilon_v(x_2)]\tau_y.
$$

따라서 일반적으로 가환하지 않고 valley-only nonadiabatic transition도 가능하다. 문제는 위상이 완전히 없다는 것이 아니라, **복소 결합 경로를 근거 없이 직선 형태로 제한했다는 점**이다. 이 기저 회전으로 미시적 정당성이 생기는 것은 아니며, 전체 4준위 비교에서는 $H_{sv}$와 관측량도 함께 변환해야 한다.

Paper 2의 uncoupled dressed gap은 $E_{\rm gap}=\sqrt{\epsilon_v^2+4\Delta_v^2}$, spin gap은 $E_{\rm spin}=\sqrt{E_Z^2+E_x^2}$이다. 실제 uncoupled resonance는 두 dressed gap이 같은 곳이며 $\epsilon_v=E_Z$는 원고가 사용한 proxy이다. $|0\rangle_v$는 고정 diabatic 기저이지 $\Delta_v\ne0$에서 정확한 ground eigenstate가 아니다. 초기 코드는 $(|\uparrow,0\rangle+|\downarrow,0\rangle)/\sqrt2$이며 전체 Hamiltonian의 바닥 고유상태로 초기화하지 않는다.

## 4. Paper 2의 네 가지 결합 Ansatz ($A, A_{\mathrm{pocket}}, B_z, B_x$)

원고 Eq. (4)–(7)과 코드 `reproduce/phase4p6_crossterm.py`의 `lambda_sv_profile`은 기하 구조(주기 $150\,\text{nm}$ 코발트 미세 자석 배열), 잡음 모델, 연산자 $\sigma_x\otimes\tau_x$를 조건별로 고정하고 스칼라 프로파일 $\lambda_{sv}(x)$만 네 가지로 바꿉니다.

$$
\begin{aligned}
A &: \quad \lambda_{sv}(x) = \lambda_0 \frac{|\partial_x B_z(x)|}{\max_x |\partial_x B_z|} \\
A_{\mathrm{pocket}} &: \quad \lambda_{sv}(x) = \lambda_{sv}^{A}(x)\exp\!\left[-\frac{(x-x_c)^2}{2\sigma_p^2}\right] \\
B_z &: \quad \lambda_{sv}(x) = \lambda_{sv}^{A}(x)\exp\!\left[-\frac{(\epsilon_v(x)-E_Z(x))^2}{2\sigma_E^2}\right] \\
B_x &: \quad \lambda_{sv}(x) = \lambda_0 \frac{|\partial_x B_x(x)|}{\max_x |\partial_x B_x|}\exp\!\left[-\frac{(\epsilon_v(x)-E_Z(x))^2}{2\sigma_E^2}\right]
\end{aligned}
$$

* **$A$:** 종방향 기울기 $|\partial_x B_z|$에만 비례해 주기 전체에 퍼져 있는(delocalized) 프로파일.
* **$A_{\mathrm{pocket}}$:** $A$에 저밸리 포켓 중심 가우시안($\sigma_p = 30\,\text{nm}$)을 곱해 포켓 주변에 집중.
* **$B_z$:** $A$에 공명 포락선($\epsilon_v \simeq E_Z$, 폭 $\sigma_E = 10\,\mu\text{eV}$)을 곱해 두 proxy 교차점 근처에만 국소화.
* **$B_x$:** $B_z$와 공명 포락선은 같지만, **자기장 기울기 성분만 종방향($\partial_x B_z$)에서 횡방향($\partial_x B_x$)으로 교체**.

**핵심 기하학적 특징 2가지:**
1. **중심 포켓($x_c = 0$)에서 $A_{\mathrm{pocket}}$의 중앙 마디:** 자석 배열 대칭점 $x=0$에서 $B_z(x)$가 극값이므로 $|\partial_x B_z(0)|=0$입니다. 그래서 $A_{\mathrm{pocket}}$은 포켓 중심 가우시안을 곱했지만 정중앙에서 0이 되고 양옆에 대칭 쌍봉을 만듭니다.
2. **가장자리 포켓($x_c = 25\,\text{nm}$)에서 $B_z$와 $B_x$의 비대칭 가중치:** 주기 배열에서 $\partial_x B_z$와 $\partial_x B_x$는 공간적으로 약 $90^\circ$ 위상 차이를 가지므로, 포켓이 대칭점에서 벗어나면 좌우 두 공명 교차점에 실리는 상대적 크기가 $B_z$와 $B_x$에서 달라집니다.

![그림 2.2-5. 중심 포켓(x_c=0)과 가장자리 포켓(x_c=25 nm)에서의 4개 결합 ansatz 공간 프로파일](figures/2.2_05_four_ansatze_profiles.svg)

> **그림 2.2-5 설명:** Paper 2 Fig. 2의 기하 구조를 주기 $150\,\text{nm}$ 조화장으로 재현한 교육용 비교도(실제 시뮬레이션은 직육면체 Co 프리즘 배열 표유장을 계산함). 왼쪽 열 **(a)** 는 중심 포켓($x_c=0$), 오른쪽 열 **(b)** 는 가장자리 포켓($x_c=25\,\text{nm}$)이다.  
> - **위쪽 두 패널 (에너지 프로파일):** **검은 실선**은 가우시안 포켓 형태의 diabatic valley detuning $\epsilon_v(x)$(Eq. 1, $100\to 5\,\mu\text{eV}$), **빨간 점선**은 국소 Zeeman 에너지 $E_Z(x)$(Eq. 3, 약 $58\,\mu\text{eV}$)다. 가운데 **회색 음영**은 포켓 폭($x_c\pm 30\,\text{nm}$), 세로 **빨간 점선과 빨간 점**은 $\epsilon_v(x)=E_Z(x)$인 두 proxy 교차점이다.  
> - **아래쪽 두 패널 (최댓값 정규화 $\lambda_{sv}(x)$):** **파란 실선**은 $A$, **하늘색 파선**은 $A_{\mathrm{pocket}}$, **청록색 1점 쇄선**은 $B_z$, **주황색 점선**은 $B_x$다. (a)에서는 $x=0$이 $|\partial_x B_z|$의 마디여서 $A, A_{\mathrm{pocket}}, B_z$가 중앙에서 0이 되고 대칭 쌍봉을 이룬다. (b)에서는 $x_c=25\,\text{nm}$ 이동으로 두 교차점이 비대칭이 되며, $\partial_x B_z$와 $\partial_x B_x$의 공간 위상 차이 때문에 $B_z$(청록)와 $B_x$(주황)가 좌우 교차점에 서로 다른 가중치를 부여한다.

---


## 연습문제와 해설

1. $E_{\mathrm{VS}}=E_Z$일 때 uncoupled energy diagram의 교차는? — $|\uparrow,v_-\rangle$과 $|\downarrow,v_+\rangle$ (높은 spin/낮은 valley와 낮은 spin/높은 valley). isolated resonant pair의 coupling $V_{sv}$는 $2|V_{sv}|$ gap을 만든다.
2. $\sigma_x\otimes I_v$, $I_s\otimes\tau_x$, $\sigma_x\otimes\tau_x$는? — spin-only, valley-only, both flips.
3. 네 진단적 ansatz에서 고정하는 것은? — 기하, 잡음, 연산자 구조. 공간적 scalar coupling profile을 바꾼다.
4. 이 모형은 미시적 Si/SiGe Hamiltonian인가? — 아니다. 현상론적 대리 detuning과 고정 실수 mixing을 사용한다. 일반적인 복소 intervalley phase를 미시적으로 유도하지 않는다.
5. $\epsilon_v=5$, $\Delta_v=0.5$ (단위 $\mu\mathrm{eV}$)에서 valley-block gap? — $\sqrt{\epsilon_v^2+4\Delta_v^2}=\sqrt{26}\simeq5.099$. bare basis state는 일반적으로 고유상태가 아니다. 상수 mixing과 가변 detuning도 고유기저 회전을 허용한다.

## 참고 문헌 (2.2 인용)

1. C. H. Yang et al., *Nat. Commun.* **4**, 2069 (2013).
2. P. Huang and X. Hu, *Phys. Rev. B* **90**, 235315 (2014).
3. A. Hosseinkhani and G. Burkard, *Phys. Rev. B* **106**, 075415 (2022).
4. M. Volmer et al., *npj Quantum Inf.* **10**, 61 (2024); *Nat. Commun.* **17**, 5448 (2026).
5. I. You, *Model-form versus finite-sampling uncertainty in micromagnet-assisted spin–valley shuttling: a periodic-reference sensitivity atlas* (JAP submission manuscript & Zenodo `10.5281/zenodo.21588784`, 2026).
