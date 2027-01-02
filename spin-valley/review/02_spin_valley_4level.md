# Spin–valley 4준위 시스템 — 연구 요약

**선행 지식 / Prerequisites:** [실리콘 valley](01_silicon_valley.md)

**핵심 결론 / Takeaway:** 4준위 텐서곱과 실제 모델의 diabatic basis 및 미시적 한계를 구별한다.

개념과 계산을 복습하기 위한 요약 노트. 그림 및 수치는 교육용 예제와 연구 보고값을 구별한다.

## 1. 왜 4준위이며, 어디서 "Hot Spot"이 생기는가?

전자는 **스핀($`|\uparrow\rangle, |\downarrow\rangle`$)** 과 **밸리($`|v_-\rangle, |v_+\rangle`$)** 두 자유도를 동시에 가집니다. 두 2준위 공간의 텐서곱(Kronecker product)으로 총 $`2 \times 2 = \mathbf{4}`$개의 상태가 생깁니다.

```math
|\downarrow,v_-\rangle,\quad|\uparrow,v_-\rangle
```

```math
|\downarrow,v_+\rangle,\quad|\uparrow,v_+\rangle
```

스핀–밸리 결합을 끄고 스핀 및 밸리 각각의 순간 고유기저를 사용하는 분리 가능한 근사에서, 각 상태의 에너지는 단순히 스핀 Zeeman 에너지($`\pm E_Z/2`$)와 밸리 에너지($`\pm E_{\mathrm{VS}}/2`$)의 합입니다(아래 표에서 최고·최저는 고정되지만 중간 두 준위의 순서는 $`E_Z`$와 $`E_{\mathrm{VS}}`$의 상대 크기에 따라 바뀜).

아래 표에서 E_Z와 E_VS는 모두 양수이며, 상태는 spin, valley 순으로 표시합니다.

| 상태 | 스핀 에너지 | 밸리 에너지 | 총 에너지 |
| --- | --- | --- | --- |
| ↑, v₊ | +E_Z/2 | +E_VS/2 | (E_VS + E_Z)/2 |
| ↓, v₊ | −E_Z/2 | +E_VS/2 | (E_VS − E_Z)/2 |
| ↑, v₋ | +E_Z/2 | −E_VS/2 | (E_Z − E_VS)/2 |
| ↓, v₋ | −E_Z/2 | −E_VS/2 | −(E_VS + E_Z)/2 |

E_VS > E_Z이면 표의 위에서 아래 순으로 에너지가 낮아집니다. E_VS < E_Z이면 가운데 두 상태의 순서가 바뀝니다.

여기서 가운데 두 상태 **$`|\uparrow, v_-\rangle`$** 와 **$`|\downarrow, v_+\rangle`$** 의 에너지 차이는

```math
E(|\downarrow, v_+\rangle) - E(|\uparrow, v_-\rangle) = E_{\mathrm{VS}} - E_Z
```

입니다. 셔틀링 중 저밸리 포켓에 진입해 $`E_{\mathrm{VS}}(x)`$가 줄어들다가 **$`E_{\mathrm{VS}} = E_Z`$** 에 닿으면, 스핀과 밸리가 정반대인 두 상태 **$`|\uparrow, v_-\rangle`$** 와 **$`|\downarrow, v_+\rangle`$** 의 에너지가 일치합니다. 이때 스핀–밸리 결합 $`\lambda_{sv}`$가 존재하면 두 상태가 강하게 섞여 **해당 공명 쌍의 유효 비대각 행렬원소 $`V_{sv}`$에 대해 크기 $`2|V_{sv}|`$의 회피 교차(avoided crossing)** 가 열립니다. 다른 준위와의 결합을 무시하고 $`V_{sv}=\lambda_{sv}`$로 놓은 교육용 2준위 예에서는 gap이 $`2|\lambda_{sv}|`$입니다. 공명 근처는 **spin–valley hot spot**이 될 수 있으며, 바닥 밸리의 스핀 상태가 들뜬 밸리와 반대 스핀으로 섞이면서 밸리 누출(valley leakage)과 스핀 탈위상(spin dephasing)에 영향을 줄 수 있습니다 [Yang et al., *Nat. Commun.* **4**, 2069 (2013); Huang & Hu, *Phys. Rev. B* **90**, 235315 (2014)].

![그림 2.2-1. 2 스핀 x 2 밸리 4준위 에너지 배치와 E_VS = E_Z에서의 회피 교차](figures/2.2_01_four_levels_hotspot.svg)

> **그림 2.2-1 설명:** 4준위 스핀–밸리 에너지 구조와 hot spot 개념도.  
> - **(a) 4준위 형성 도식 ($`E_{\mathrm{VS}} > E_Z`$):** 왼쪽 두 수평선은 밸리 단독 준위인 바닥 $`|v_-\rangle`$(**파란 선**)과 들뜬 $`|v_+\rangle`$(**주황 선**, 간격 $`E_{\mathrm{VS}}`$ **청록 양방향 화살표**)이다. 여기에 스핀 Zeeman 항을 더하면 각 밸리 준위가 $`E_Z`$(**검은 양방향 화살표**)만큼 갈라져 오른쪽 4개 준위가 된다. 아래부터 $`|\downarrow, v_-\rangle`$(**파랑**), $`|\uparrow, v_-\rangle`$(**청록**), $`|\downarrow, v_+\rangle`$(**보라**), $`|\uparrow, v_+\rangle`$(**주황**)이며, 중간 두 상태 사이의 간격(**빨간 양방향 화살표**)이 $`E_{\mathrm{VS}} - E_Z`$다.  
> - **(b) $`E_{\mathrm{VS}}`$ 변화에 따른 에너지 준위 ($`E_Z = 58\,\mu\text{eV}`$, $`\lambda_{sv} = 6.5\,\mu\text{eV}`$ 예시):** 가로축은 $`E_{\mathrm{VS}}`$, 세로축은 에너지($`\mu\text{eV}`$)다. 바깥쪽 **파란 실선**($`|\downarrow, v_-\rangle`$)과 **주황 실선**($`|\uparrow, v_+\rangle`$)은 교차하지 않는다. **회색 점선**은 결합이 없을 때($`\lambda_{sv}=0`$) 중간 두 상태가 그대로 교차하는 직선이며, 결합이 켜지면 **청록 실선**(혼합 하부 브랜치)과 **보라 실선**(혼합 상부 브랜치)으로 갈라진다. **빨간 수직 점선**($`E_{\mathrm{VS}} = E_Z`$)이 spin–valley hot spot이며, 그 위치의 **빨간 양방향 화살표**가 회피 교차 간격 $`2\lambda_{sv}`$를 나타낸다.

---

## 2. Paper 2 Eq. (2)의 기저 순서와 부호(`+`/`-`) 관례

Paper 2 원고(Sec. III, Eq. (2))와 실제 코드(`reproduce/phase4_step5_M2_observables.py`의 `hamiltonian_4lvl_with_coupling`)가 계산하는 4준위 유효 Hamiltonian은 다음과 같습니다 [Inuk You, JAP manuscript (2026)].

```math
H(x)=H_Z+H_x+H_v^{(4)}+H_{sv}
```

```math
H_Z=\frac{E_Z(x)}2\,\sigma_z\otimes I_v
```

```math
H_x=\frac{E_x(x)}2\,\sigma_x\otimes I_v
```

```math
H_v^{(4)}=I_s\otimes
\left[-\frac{\epsilon_v(x)}2\tau_z+\Delta_v\tau_x\right]
```

```math
H_{sv}=\lambda_{sv}(x)\,\sigma_x\otimes\tau_x
```

순서대로 longitudinal Zeeman, transverse Zeeman, phenomenological valley block, spin–valley coupling입니다. 위 항들의 합이 원고 Eq. (2)입니다.

여기서 $`E_Z(x) = g\mu_B [B_{\mathrm{ext}} + B_z(x)]`$, $`E_x(x) = g\mu_B B_x(x)`$이며($`B_{\mathrm{ext}} = 0.5\,\text{T}`$, $`\Delta_v = 0.5\,\mu\text{eV}`$), $`\sigma_i`$는 스핀 파울리 행렬, $`\tau_i`$는 밸리 파울리 행렬입니다.

### 2.1 왜 스핀은 `+`, 밸리는 `-` 부호이고, 기저 순서가 에너지 순서와 다른가?

비대각 항을 모두 끈 대각 에너지 기준 최저 상태는 **"스핀 $`\downarrow`$ + 바닥 밸리($`|0\rangle_v`$)"** 입니다. 두 항의 부호가 반대로 보이는 이유는 $`\sigma_z = \mathrm{diag}(+1, -1)`$와 $`\tau_z = \mathrm{diag}(+1, -1)`$에서 **인덱스 0(고유값 $`+1`$)을 어떤 물리 상태에 배정했는가**의 차이입니다.

* **스핀 ($`\sigma_z`$):** 인덱스 0이 $`|\uparrow\rangle`$(고유값 $`+1`$, 높은 에너지), 인덱스 1이 $`|\downarrow\rangle`$(고유값 $`-1`$, 바닥)입니다. 따라서 $`+\frac{E_Z}{2}\sigma_z`$를 써야 $`|\downarrow\rangle`$가 $`-\frac{E_Z}{2}`$로 낮아집니다.
* **Paper 2 밸리 ($`\tau_z`$):** 코드에서 초기 diabatic 밸리를 인덱스 0($`|0\rangle_v`$, 고유값 $`+1`$)으로, 높은 diabatic 밸리를 인덱스 1($`|1\rangle_v`$, 고유값 $`-1`$, 누출 확률 `P_v_dia = rho_v[1, 1]`)로 잡았습니다. 고유값이 $`+1`$인 $`|0\rangle_v`$가 낮은 에너지($`-\frac{\epsilon_v}{2}`$)가 되려면 밸리 항 앞에 **마이너스($`-\frac{\epsilon_v}{2}\tau_z`$)** 가 붙어야 합니다.

또한 코드의 텐서곱(`np.kron(spin, valley)`)은 에너지 순이 아니라 기계적인 사전순 **`index = 2*s + v`** 로 4개 상태를 배치합니다.

다음 순위는 비대각 항을 끄고 ε_v > E_Z > 0인 경우입니다.

| 인덱스 | 기저 (spin, valley) | 대각 에너지 | 순위 |
| --- | --- | --- | --- |
| 0 | ↑, 0 | (E_Z − ε_v)/2 | 3 |
| 1 | ↑, 1 | (E_Z + ε_v)/2 | 1 (최고) |
| 2 | ↓, 0 | −(E_Z + ε_v)/2 | 4 (최저) |
| 3 | ↓, 1 | (ε_v − E_Z)/2 | 2 |

따라서 대각 에너지가 가장 낮은 기저 상태 $`|\downarrow, 0\rangle`$는 두 항이 모두 마이너스($`-\frac{E_Z}{2}-\frac{\epsilon_v}{2}`$)이며 행렬에서는 **인덱스 2(세 번째 행·열)** 에 위치합니다. 셔틀링 중 $`\epsilon_v(x)`$가 $`E_Z`$ 아래로 내려가면 인덱스 0과 인덱스 3의 에너지 순위도 뒤바뀌므로, 고정 기저 순서는 애초에 에너지 순서와 일치할 수 없습니다.

![그림 2.2-2. Eq. (2)의 부호 관례와 코드 사전순 기저(2s+v) 대 에너지 순서 대응](figures/2.2_02_basis_order_and_signs.svg)

> **그림 2.2-2 설명:** 부호 관례와 기저 순서 혼동을 해소하는 대응 도식.  
> - **(a) 스핀($`+`$) 대 밸리($`-`$) 부호 이유:** 위 **파란 박스**는 스핀에서 인덱스 1($`|\downarrow\rangle`$, 고유값 $`-1`$)이 바닥이므로 $`+\frac{E_Z}{2}\sigma_z`$를 쓰는 구조를, 아래 **청록 박스**는 Paper 2 밸리에서 인덱스 0($`|0\rangle_v`$, 고유값 $`+1`$)이 바닥이므로 $`-\frac{\epsilon_v}{2}\tau_z`$로 마이너스를 붙이는 구조를 보여준다.  
> - **(b) 코드 기저 순서와 에너지 순서 대응:** 왼쪽 네 박스는 `np.kron(spin, valley)`의 사전순 인덱스 0~3, 오른쪽 네 박스는 $`\epsilon_v > E_Z`$일 때 높은 에너지부터 낮은 에너지 순의 배치다. 각 상태 색상의 화살표가 두 순서의 대응을 연결하며, **파란 화살표**가 코드 인덱스 2($`|\downarrow, 0\rangle`$)가 비대각 항을 끈 경우 최저 대각 에너지 상태(4위)임을 보여준다.

---

### 2.2 $`4\times 4`$ 행렬에서 각 텐서곱 항이 연결하는 상태

코드 기저 $`\{|\uparrow, 0\rangle,\ |\uparrow, 1\rangle,\ |\downarrow, 0\rangle,\ |\downarrow, 1\rangle\}`$로 Eq. (2)를 전개하면 각 항이 어느 비대각 원소에 들어가는지 한눈에 보입니다.

1. **대각항 ($`\frac{E_Z}{2}\sigma_z\otimes I_v - \frac{\epsilon_v}{2}I_s\otimes\tau_z`$):** 상태 뒤집기 없이 4개 기저의 기본 에너지만 설정합니다.
2. **밸리만 뒤집기 ($`\Delta_v\, I_s\otimes\tau_x`$):** 스핀은 유지($`I_s`$)하고 밸리만 $`0 \leftrightarrow 1`$로 연결합니다($`|\uparrow,0\rangle \leftrightarrow |\uparrow,1\rangle`$, $`|\downarrow,0\rangle \leftrightarrow |\downarrow,1\rangle`$).
3. **스핀만 뒤집기 ($`\frac{E_x}{2}\, \sigma_x\otimes I_v`$):** 미세 자석의 정적 횡방향 표유 자기장 $`B_x(x)`$가 밸리는 유지($`I_v`$)하고 스핀만 $`\uparrow \leftrightarrow \downarrow`$로 기울입니다($`|\uparrow,0\rangle \leftrightarrow |\downarrow,0\rangle`$, $`|\uparrow,1\rangle \leftrightarrow |\downarrow,1\rangle`$). *(AC 마이크로파 EDSR 구동이 아닙니다.)*
4. **스핀·밸리 동시 뒤집기 ($`\lambda_{sv}(x)\, \sigma_x\otimes\tau_x`$):** 스핀($`\sigma_x`$)과 밸리($`\tau_x`$)를 동시에 뒤집어 반대각 위치에 들어갑니다.
   * $`|\uparrow, 0\rangle \leftrightarrow |\downarrow, 1\rangle`$ (인덱스 0–3, hot spot에서 공명하는 쌍)
   * $`|\uparrow, 1\rangle \leftrightarrow |\downarrow, 0\rangle`$ (인덱스 1–2, 에너지가 멀리 떨어진 비공명 쌍)

![그림 2.2-3. Paper 2 Eq. (2)의 4x4 행렬 구조와 각 크로네커 곱 항의 역할](figures/2.2_03_hamiltonian_4x4_matrix.svg)

> **그림 2.2-3 설명:** Paper 2 Eq. (2)의 $`4\times 4`$ 행렬 원소 배치와 연산자 기능.  
> - **(a) $`4\times 4`$ 행렬 격자:** 행과 열은 코드 기저 순서(idx 0~3)다. 셀 색상은 연산자 종류별로 구분했다: **파란 칸**(주대각선)은 기본 에너지, **청록 칸**($`\Delta_v`$)은 밸리만 뒤집는 결합, **주황 칸**($`E_x/2`$)은 스핀만 뒤집는 횡방향 Zeeman 항, **빨간 칸**(반대각선, $`\lambda_{sv}`$)은 스핀과 밸리를 동시에 뒤집는 결합 항이다.  
> - **(b) 크로네커 곱 요약 카드:** (a)의 네 색상과 동일한 색상으로 각 텐서곱 항이 어떤 자유도를 유지($`I`$)하고 어떤 자유도를 뒤집는지($`\sigma_x`$는 스핀, $`\tau_x`$는 밸리) 정리했다.

---

## 3. [핵심] 표준 미시적 물리 vs Paper 2 Eq. (2)

기존 모델을 표준 미시적 이론으로 해석하면 안 됩니다. 두 모델의 차이를 명확히 구분해야 합니다.

| 항목 | 표준 Si/SiGe 물리 | Paper 2 response model |
| --- | --- | --- |
| Valley block | 복소 intervalley coupling | 위치별 detuning, 고정 mixing |
| Spin–valley coupling | SOC, 궤도 등에 의존하는 행렬 요소 | 고정 flip operator, 4개 scalar profile |
| 연구 목적 | 미시적 물리와 실제 소자의 관계 | 모형 가정 및 유한 표본 민감도 비교 |

**표준 bare-valley 모형**

```math
H_v(x)=\begin{pmatrix}
0 & \Delta(x)\\
\Delta^*(x) & 0
\end{pmatrix}
```

```math
E_{\mathrm{VS}}(x)=2|\Delta(x)|
```

복소 결합은 계면·합금 무질서에 의해 달라질 수 있습니다. 미시적 spin–valley 결합은 intrinsic SOC 및 합성 SOC(자기장 기울기), valley-dependent orbital state와 g-tensor 등의 행렬 요소를 통해 유도될 수 있습니다 [Hosseinkhani & Burkard (2022)].

**Paper 2의 phenomenological valley block**

```math
H_v(x)=-\frac{\epsilon_v(x)}{2}\tau_z+\Delta_v\tau_x
```

ε_v는 Gaussian detuning pocket이며, Δ_v = 0.5 μeV의 고정 mixing을 사용합니다. Spin–valley operator도 고정합니다.

```math
H_{sv}(x)=\lambda_{sv}(x)\,\sigma_x\otimes\tau_x
```

네 ansatz는 이 연산자에 곱해지는 scalar profile만 바꿉니다. 아래 3.1절에서는 이 제한된 모형에서도 eigenbasis rotation이 가능하다는 점을 설명합니다.

![그림 2.2-4. 표준 미시적 Si/SiGe 물리 모델과 Paper 2 현상론적 response model 비교](figures/2.2_04_standard_vs_paper2.svg)

> **그림 2.2-4 설명:** 모형의 적용 범위 비교 도식. 왼쪽 **청록색 카드**는 표준 미시적 Si/SiGe 물리(복소 $`\Delta(x)`$ 기반 밸리 블록, SOC·궤도 행렬 요소 기반 스핀–밸리 결합)를, 오른쪽 **주황색 카드**는 Paper 2 Eq. (2)의 현상론적 구조(대리 detuning $`\epsilon_v(x)`$와 고정 $`\Delta_v`$, 고정 연산자 $`\sigma_x\otimes\tau_x`$ 및 4개 스칼라 프로파일)를 나란히 대조해 보여준다.

---

### 3.1 기존 모델에 밸리 위상 변화가 정말 없는가?

아니다. Paper 2의 $`H_v=-\epsilon_v(x)\tau_z/2+\Delta_v\tau_x`$를 일정한 기저 회전으로 $`H'_v=\Delta_v\tau_x+\epsilon_v(x)\tau_y/2`$로 쓸 수 있다. 이 규약에서 $`\Delta_{\rm eff}(x)=\Delta_v-i\epsilon_v(x)/2`$이고, 그 크기와 위상은 모두 $`\epsilon_v(x)`$에 따라 변한다. 실제로

```math
[H_v(x_1),H_v(x_2)]=-i\Delta_v[\epsilon_v(x_1)-\epsilon_v(x_2)]\tau_y.
```

따라서 일반적으로 가환하지 않고 valley-only nonadiabatic transition도 가능하다. 문제는 위상이 완전히 없다는 것이 아니라, **현상론적 가정에 따라 복소 결합 경로를 직선 형태로 제한했다는 점**이다. 이 기저 회전으로 미시적 정당성이 생기는 것은 아니며, 전체 4준위 비교에서는 $`H_{sv}`$와 관측량도 함께 변환해야 한다.

Paper 2의 uncoupled dressed gap은 $`E_{\rm gap}=\sqrt{\epsilon_v^2+4\Delta_v^2}`$, spin gap은 $`E_{\rm spin}=\sqrt{E_Z^2+E_x^2}`$이다. 실제 uncoupled resonance는 두 dressed gap이 같은 곳이며 $`\epsilon_v=E_Z`$는 원고가 사용한 proxy이다. $`|0\rangle_v`$는 고정 diabatic 기저이지 $`\Delta_v\ne0`$에서 정확한 ground eigenstate가 아니다. 초기 코드는 $`(|\uparrow,0\rangle+|\downarrow,0\rangle)/\sqrt2`$이며 전체 Hamiltonian의 바닥 고유상태로 초기화하지 않는다.

## 4. Paper 2의 네 가지 결합 Ansatz ($`A, A_{\mathrm{pocket}}, B_z, B_x`$)

원고 Eq. (4)–(7)과 코드 `reproduce/phase4p6_crossterm.py`의 `lambda_sv_profile`은 기하 구조(주기 $`150\,\text{nm}`$ 코발트 미세 자석 배열), 잡음 모델, 연산자 $`\sigma_x\otimes\tau_x`$를 조건별로 고정하고 스칼라 프로파일 $`\lambda_{sv}(x)`$만 네 가지로 바꿉니다.

표기상의 편의를 위해 gradient profile G와 두 Gaussian envelope를 정의합니다.

```math
G_j(x)=\frac{|\partial_x B_j(x)|}{\max_x|\partial_x B_j(x)|},
\qquad j=x,z
```

```math
W_p(x)=\exp\left[-\frac{(x-x_c)^2}{2\sigma_p^2}\right]
```

```math
W_E(x)=\exp\left[-\frac{(\epsilon_v(x)-E_Z(x))^2}{2\sigma_E^2}\right]
```

네 ansatz는 다음과 같습니다.

```math
\lambda_{sv}^{A}(x)=\lambda_0G_z(x)
```

```math
\lambda_{sv}^{A_{\mathrm{pocket}}}(x)=\lambda_0G_z(x)W_p(x)
```

```math
\lambda_{sv}^{B_z}(x)=\lambda_0G_z(x)W_E(x)
```

```math
\lambda_{sv}^{B_x}(x)=\lambda_0G_x(x)W_E(x)
```



* **$`A`$:** 종방향 기울기 $`|\partial_x B_z|`$에만 비례해 주기 전체에 퍼져 있는(delocalized) 프로파일.
* **$`A_{\mathrm{pocket}}`$:** $`A`$에 저밸리 포켓 중심 가우시안($`\sigma_p = 30\,\text{nm}`$)을 곱해 포켓 주변에 집중.
* **$`B_z`$:** $`A`$에 공명 포락선($`\epsilon_v \simeq E_Z`$, 폭 $`\sigma_E = 10\,\mu\text{eV}`$)을 곱해 두 proxy 교차점 근처에만 국소화.
* **$`B_x`$:** $`B_z`$와 공명 포락선은 같지만, **자기장 기울기 성분만 종방향($`\partial_x B_z`$)에서 횡방향($`\partial_x B_x`$)으로 교체**.

**핵심 기하학적 특징 2가지:**
1. **중심 포켓($`x_c = 0`$)에서 $`A_{\mathrm{pocket}}`$의 중앙 마디:** 자석 배열 대칭점 $`x=0`$에서 $`B_z(x)`$가 극값이므로 $`|\partial_x B_z(0)|=0`$입니다. 그래서 $`A_{\mathrm{pocket}}`$은 포켓 중심 가우시안을 곱했지만 정중앙에서 0이 되고 양옆에 대칭 쌍봉을 만듭니다.
2. **가장자리 포켓($`x_c = 25\,\text{nm}`$)에서 $`B_z`$와 $`B_x`$의 비대칭 가중치:** 주기 배열에서 $`\partial_x B_z`$와 $`\partial_x B_x`$는 공간적으로 약 $`90^\circ`$ 위상 차이를 가지므로, 포켓이 대칭점에서 벗어나면 좌우 두 공명 교차점에 실리는 상대적 크기가 $`B_z`$와 $`B_x`$에서 달라집니다.

![그림 2.2-5. 중심 포켓(x_c=0)과 가장자리 포켓(x_c=25 nm)에서의 4개 결합 ansatz 공간 프로파일](figures/2.2_05_four_ansatze_profiles.svg)

> **그림 2.2-5 설명:** Paper 2 Fig. 2의 기하 구조를 주기 $`150\,\text{nm}`$ 조화장으로 재현한 교육용 비교도(실제 시뮬레이션은 직육면체 Co 프리즘 배열 표유장을 계산함). 왼쪽 열 **(a)** 는 중심 포켓($`x_c=0`$), 오른쪽 열 **(b)** 는 가장자리 포켓($`x_c=25\,\text{nm}`$)이다.  
> - **위쪽 두 패널 (에너지 프로파일):** **검은 실선**은 가우시안 포켓 형태의 diabatic valley detuning $`\epsilon_v(x)`$(Eq. 1, $`100\to 5\,\mu\text{eV}`$), **빨간 점선**은 국소 Zeeman 에너지 $`E_Z(x)`$(Eq. 3, 약 $`58\,\mu\text{eV}`$)다. 가운데 **회색 음영**은 포켓 폭($`x_c\pm 30\,\text{nm}`$), 세로 **빨간 점선과 빨간 점**은 $`\epsilon_v(x)=E_Z(x)`$인 두 proxy 교차점이다.  
> - **아래쪽 두 패널 (최댓값 정규화 $`\lambda_{sv}(x)`$):** **파란 실선**은 $`A`$, **하늘색 파선**은 $`A_{\mathrm{pocket}}`$, **청록색 1점 쇄선**은 $`B_z`$, **주황색 점선**은 $`B_x`$다. (a)에서는 $`x=0`$이 $`|\partial_x B_z|`$의 마디여서 $`A, A_{\mathrm{pocket}}, B_z`$가 중앙에서 0이 되고 대칭 쌍봉을 이룬다. (b)에서는 $`x_c=25\,\text{nm}`$ 이동으로 두 교차점이 비대칭이 되며, $`\partial_x B_z`$와 $`\partial_x B_x`$의 공간 위상 차이 때문에 $`B_z`$(청록)와 $`B_x`$(주황)가 좌우 교차점에 서로 다른 가중치를 부여한다.

---


## 5. 연습문제

1. **공명 조건.** 결합을 끈 상태에서 E_Z = 58 μeV, E_VS = 100 μeV인 네 상태의 에너지를 구하세요. E_VS가 58 μeV로 감소하면 어느 두 상태가 공명하나요? Isolated pair의 coupling이 6.5 μeV이면 gap은?
2. **Tensor product와 기저 순서.** 코드 index 0~3의 상태를 적고, spin-only, valley-only, simultaneous spin–valley flip이 연결하는 index pair를 모두 구하세요. Index와 에너지 순서가 다른 이유는?
3. **네 coupling ansatz.** A, A_pocket, B_z, B_x의 차이를 설명하세요. 중심 포켓에서 A_pocket이 중앙 마디를 가질 수 있는 이유와 B_z, B_x 비교에서 고정하는 조건은?
4. **Microscopic vs phenomenological.** 표준 복소 bare-valley coupling과 Paper 2 valley block을 비교하세요. 고정 실수 mixing을 사용하면 eigenbasis rotation이 불가능하다는 주장은 옳은가요?
5. **Dressed gap과 diabatic basis.** ε_v = 5 μeV, Δ_v = 0.5 μeV일 때 valley gap, 두 고유에너지, diabatic state 0의 excited-eigenstate 성분 확률을 구하세요. 왜 ε_v = E_Z를 정확한 dressed resonance라고 부르면 안 되나요?
6. **모델 검증.** 네 ansatz에서 leakage가 다르면 실제 소자의 coupling mechanism을 선택할 수 있을까요? Model-form uncertainty와 finite-sampling uncertainty를 구분하세요.

## 6. 해설

### 문제 1. 네 에너지와 avoided crossing

Spin–valley coupling을 끄고 각각의 고유기저에서 에너지 합을 계산합니다. 단위는 μeV입니다.

| 상태 | E_VS = 100 | E_VS = 58 |
| --- | ---: | ---: |
| ↑, v₊ | 79 | 58 |
| ↓, v₊ | 21 | 0 |
| ↑, v₋ | −21 | 0 |
| ↓, v₋ | −79 | −58 |

중간의 두 상태가 공명합니다. δ = E_VS − E_Z로 두고 해당 두 상태만 투영하면, 공통 에너지 기준을 제거한 Hamiltonian은 다음과 같습니다.

```math
H_{\mathrm{pair}}=\begin{pmatrix}
-\delta/2 & V_{sv}\\
V_{sv}^* & \delta/2
\end{pmatrix}
```

```math
E_{\mathrm{gap}}=\sqrt{\delta^2+4|V_{sv}|^2}
```

공명에서는 δ = 0이므로 gap은 13 μeV입니다. 다른 준위와의 결합을 무시한 isolated-pair 결과이며 실제 최종 leakage를 단독으로 결정하지 않습니다.

### 문제 2. Tensor product와 index pair

코드는 spin-first 순서에서 index = 2s + v를 사용합니다. 따라서 (↑, 0), (↑, 1), (↓, 0), (↓, 1)이 index 0, 1, 2, 3입니다.

| 연산자 | 연결하는 index pair |
| --- | --- |
| Spin-only flip | 0 ↔ 2, 1 ↔ 3 |
| Valley-only flip | 0 ↔ 1, 2 ↔ 3 |
| Simultaneous flip | 0 ↔ 3, 1 ↔ 2 |

Identity는 해당 자유도를 유지하고 Pauli x는 두 basis state를 교환합니다. 예를 들어

```math
(\sigma_x\otimes\tau_x)|\uparrow,0\rangle=|\downarrow,1\rangle
```

이 때문에 index 0과 3은 반대각에서 연결됩니다. 기저 index는 고정 사전순이며 에너지 순위는 위치별 detuning과 Zeeman energy에 따라 달라집니다.

### 문제 3. 네 ansatz의 역할

A는 longitudinal gradient의 절댓값으로 spatial envelope를 설정합니다. A_pocket은 A에 위치 중심 Gaussian을, B_z는 A에 energy-detuning envelope를 곱합니다. B_x는 같은 energy envelope를 사용하고 gradient를 transverse component로 교체합니다.

중앙 대칭점에서 B_z(x)의 gradient가 0이면 Gaussian 값이 1이어도 A_pocket의 곱은 0입니다. B_z와 B_x 비교에서는 resonance envelope, 기하, operator, 대응 noise 조건을 고정하고 gradient component를 바꿉니다. 이는 ansatz 민감도를 분리하는 비교이지 미시적 결합의 확정이 아닙니다.

### 문제 4. Phenomenological block도 basis rotation을 허용한다

표준 bare-valley 모형은 일반적인 복소 Δ(x)를 가지며 Paper 2는 고정 Δ_v와 위치별 ε_v(x)로 Hamiltonian 방향의 변화 범위를 제한합니다. 고정 mixing이라고 모든 위치의 Hamiltonian이 commute하는 것은 아닙니다.

```math
[H_v(x_1),H_v(x_2)]=-i\Delta_v(\epsilon_1-\epsilon_2)\tau_y
```

ε₁과 ε₂가 다르고 Δ_v가 non-zero이면 commutator는 non-zero입니다. 따라서 순간 eigenbasis가 변하고 valley-only nonadiabatic transition도 가능합니다. 3.1절의 고정 기저 회전은 제한된 복소 결합 경로로의 표현을 허용하지만, 실제 소자의 일반적인 복소 coupling이나 SOC를 미시적으로 유도한 것은 아닙니다.

### 문제 5. Gap과 고유상태 구성

```math
E_{\mathrm{gap}}=\sqrt{\epsilon_v^2+4\Delta_v^2}
```

```math
E_{\mathrm{gap}}=\sqrt{26}\ \mu\mathrm{eV}\simeq5.099\ \mu\mathrm{eV}
```

```math
E_\pm=\pm E_{\mathrm{gap}}/2\simeq\pm2.550\ \mu\mathrm{eV}
```

Valley Hamiltonian의 Bloch 방향은 (2Δ_v, 0, −ε_v)/E_gap입니다. Diabatic state 0의 Bloch vector는 +z이므로 excited eigenstate에 대한 projection은

```math
P_+=\frac{1-\epsilon_v/E_{\mathrm{gap}}}{2}
```

```math
P_+=\frac{1-5/\sqrt{26}}{2}\simeq0.00971
```

즉 약 0.97%입니다. Diabatic state 0은 non-zero mixing에서 정확한 ground eigenstate가 아닙니다. Spin block에 E_x가 존재하면

```math
E_{\mathrm{spin}}=\sqrt{E_Z^2+E_x^2}
```

Uncoupled dressed resonance는 두 dressed gap의 일치이며, 원고의 ε_v = E_Z는 ansatz 구성에 사용한 proxy입니다.

### 문제 6. 결과 차이의 해석

Model-form uncertainty는 고정 operator와 서로 다른 scalar coupling profile을 가정해서 생기는 결과 차이입니다. Finite-sampling uncertainty는 같은 모델을 유한 개 noise realization으로 계산할 때 생기는 추정 변동입니다. 대응하는 ansatz에 공통 noise를 쓰는 paired comparison은 두 효과를 구분하는 데 도움을 줍니다.

그러나 네 profile 중 무엇이 실제 microscopic coupling인지는 이 비교만으로 결정할 수 없습니다. 독립적인 장치 관측과 물리적으로 유도된 coupling model에 대한 별도 검증이 필요합니다. [다음 요약 단원](03_results_and_limitations.md)을 참고하세요.

## 참고 문헌 (2.2 인용)

1. C. H. Yang et al., *Nat. Commun.* **4**, 2069 (2013).
2. P. Huang and X. Hu, *Phys. Rev. B* **90**, 235315 (2014).
3. A. Hosseinkhani and G. Burkard, *Phys. Rev. B* **106**, 075415 (2022).
4. M. Volmer et al., *npj Quantum Inf.* **10**, 61 (2024); *Nat. Commun.* **17**, 5448 (2026).
5. I. You, *Model-form versus finite-sampling uncertainty in micromagnet-assisted spin–valley shuttling: a periodic-reference sensitivity atlas* (JAP submission manuscript & Zenodo `10.5281/zenodo.21588784`, 2026).
