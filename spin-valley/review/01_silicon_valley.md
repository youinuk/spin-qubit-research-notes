# 실리콘의 valley — 연구 요약

**선행 지식 / Prerequisites:** 기본 밴드 구조와 2준위 양자역학

**핵심 결론 / Takeaway:** strain과 confinement에 의한 valley 선택, 계면 혼합에 의한 splitting을 구별한다.

개념과 계산을 복습하기 위한 요약 노트. 그림 및 수치는 교육용 예제와 연구 보고값을 구별한다.

## 1. 전도대의 "골짜기(valley)"는 어디서 생기나?

고체 속 전자의 에너지는 운동량(파수 벡터 $`\mathbf{k}`$)에 따라 달라지며, 이를 **에너지 밴드 구조(band structure)** 라고 합니다. 전도대(conduction band)는 전자가 이동 전하 운반자로 기여할 수 있는 에너지 밴드입니다. 여기서는 그 밴드의 최소점 부근을 다룹니다.

* **GaAs 같은 직접 반도체(direct-gap):** 전도대의 가장 낮은 바닥(에너지 최소점)이 운동량 공간의 중심($`\mathbf{k}=0`$)에 **딱 1개** 있습니다. 따라서 저에너지 전도대 최소점의 다중 valley 자유도는 보통 고려하지 않습니다. 궤도·스핀 등 다른 자유도는 문제에 따라 여전히 필요합니다.
* **실리콘(Si, 간접 반도체, indirect-gap):** 결정 구조의 대칭성 때문에 전도대의 에너지 바닥이 중심($`\mathbf{k}=0`$)에 있지 않고, 3차원 운동량 공간의 여섯 축 방향($`+k_x, -k_x, +k_y, -k_y, +k_z, -k_z`$)을 따라 브릴루앙 영역 경계까지의 약 85% 지점($`\pm k_0 \approx \pm 0.85 \cdot \frac{2\pi}{a_0}`$)에 **똑같은 에너지의 바닥이 6개** 생깁니다.

에너지 곡선이 아래로 움푹 패인 모양 때문에 이 최소점들을 **valley(밸리)** 라고 부릅니다. 즉, 덩어리(bulk) 실리콘의 전도대 바닥에는 **6개의 동등한 valley**가 존재합니다 [Burkard et al., *Rev. Mod. Phys.* **95**, 025003 (2023)].

![그림 2.1-1. 직접 반도체와 간접 반도체 실리콘의 전도대 valley 비교](figures/2.1_01_band_structure.svg)

> **그림 2.1-1 설명:** 교육용 밴드 구조 개념도.  
> - **(a) 직접 반도체(GaAs 등):** 위쪽 **파란 곡선**은 전도대(conduction band), 아래쪽 **회색 곡선과 음영**은 가전자대(valence band)를 나타낸다. 전도대의 에너지 최소점(**주황색 점**)이 $`k=0`$ 한 곳에만 존재한다.  
> - **(b) 간접 반도체 실리콘(1D $`k_z`$ 단면):** 위쪽 **파란 곡선**(전도대)의 바닥이 $`k_z=0`$이 아니라 $`\pm k_0 \approx \pm 0.85\,k_{\max}`$ 두 곳(**청록색 점**)에 동일한 에너지(**청록색 점선**)로 축퇴되어 나타난다.  
> - **(c) 3차원 $`k`$-공간에서의 6개 valley:** 덩어리 실리콘에서는 축 방향마다 2개씩 총 6개의 타원체 등에너지면이 존재한다. **주황색 타원체 4개**는 면내 방향($`\pm x, \pm y`$), **청록색 타원체 2개**는 성장 방향($`\pm z`$) valley를 구분해 표시한 것이다.

---

## 2. Si/SiGe 양자우물에서 왜 6개가 2개($`\pm z`$)로 줄어드나?

실제 스핀 큐비트 소자는 덩어리 실리콘이 아니라, SiGe 층 사이에 얇은 실리콘 층을 끼워 넣은 **Si/SiGe 양자우물(quantum well)** 을 사용합니다. 여기서 두 가지 물리적 효과가 함께 작용해 6개의 valley 중 4개($`\pm x, \pm y`$)를 에너지적으로 밀어 올립니다.

1. **인장 변형(tensile strain):** SiGe는 실리콘보다 격자 상수가 약간 더 큽니다. 그 위에 얇은 실리콘을 기르면 실리콘 결정이 실공간(real space)의 $`xy`$ 평면 방향으로 잡아당겨지고 $`z`$ 방향으로는 살짝 눌리는 정방정계 왜곡이 생깁니다. 이 변형에 대한 실리콘 전도대의 **비등방성 변형 퍼텐셜(deformation potential)** 때문에 $`\pm z`$ valley 바닥 에너지가 $`\pm x, \pm y`$ valley보다 낮아집니다. *(주의: 실공간 격자 상수 $`a`$가 커지면 역격자 간격 $`2\pi/a`$는 오히려 작아지므로, $`p`$ 공간에서 당겨져 운동에너지가 커진다고 설명하면 틀립니다.)*
2. **수직 양자 구속(confinement):** 전자가 $`z`$ 방향으로 얇은 우물(폭 $`L_z \sim 8\text{--}10\,\text{nm}`$)에 갇히면 구속 에너지가 $`E_{\mathrm{conf}} \propto \frac{\hbar^2}{2 m_z L_z^2}`$만큼 더해집니다. 실리콘의 등에너지 타원체 특성상 $`\pm z`$ valley는 $`z`$ 방향 유효질량이 무거운 종방향 질량($`m_l \approx 0.92\,m_0`$)이고, $`\pm x, \pm y`$ valley는 가벼운 횡방향 질량($`m_t \approx 0.19\,m_0`$)을 가집니다. 분모 $`m_z`$가 더 큰 $`\pm z`$ valley의 구속 에너지가 더 낮습니다.

그 결과 $`\pm x, \pm y`$의 4개 valley는 $`\pm z`$ valley보다 소자의 Ge 조성, strain 및 우물 폭에 따라 달라지는 높은 에너지로 올라갑니다. 스핀 큐비트가 동작하는 극저온($`T < 1\,\text{K}`$, 열에너지 $`k_B T < 0.1\,\text{meV}`$)에서는 위쪽 4개 valley의 열적 점유가 충분히 억제되며, 구동 에너지 역시 그 간격보다 작다면, 바닥에 남은 **두 개의 valley 상태 $`|+z\rangle`$ 와 $`|-z\rangle`$** 만 고려하면 됩니다 [Friesen & Coppersmith, *Phys. Rev. B* **81**, 115324 (2010)].

![그림 2.1-2. Si/SiGe 양자우물의 인장 변형과 수직 구속에 의한 6개에서 2개로의 valley 축퇴 해소](figures/2.1_02_strain_confinement.svg)

> **그림 2.1-2 설명:** Si/SiGe 이종접합 구조와 valley 에너지 분리 개념도.  
> - **(a) Si/SiGe 양자우물 단면:** 위아래 **회색 층**은 격자 상수가 더 큰 SiGe 장벽·버퍼층, 가운데 **파란색 층**은 약 8~10 nm 두께의 인장 변형된 Si 양자우물이다. **주황색 양방향 화살표**는 $`xy`$ 평면 방향 인장 변형(tensile strain)을, **빨간 점선**은 전자가 주로 밀착되는 상단 Si/SiGe 계면(top interface)을 가리킨다.  
> - **(b) Valley 축퇴 해소 에너지 도식:** 왼쪽 **진회색 수평선**은 덩어리 Si에서 6개 valley가 모두 같은 에너지에 축퇴된 상태다. 오른쪽은 Si/SiGe 양자우물에서 변형과 $`z`$축 구속으로 갈라진 결과로, 위쪽 **주황색 수평선**은 접근 불가능한 4개 면내 valley($`\pm x, \pm y`$), 아래쪽 **청록색 수평선과 연한 청록 박스**는 $`k_B T < 0.1\,\text{meV}`$ 환경에서 실제 유효 부분공간을 이루는 $`|+z\rangle, |-z\rangle`$ 두 상태를 나타낸다. 그림의 간격은 예시이며 실제 값은 소자 조건에 따라 달라진다.

---

## 3. 두 valley가 섞이면 왜 에너지가 갈라지나? (Valley splitting과 유한 장벽 정상파)

### 3.1 표준 bare-valley Hamiltonian과 $`E_{\mathrm{VS}} = 2|\Delta|`$

만약 실리콘 결정이 $`z`$ 방향으로도 무한히 매끄럽다면 $`|+z\rangle`$와 $`|-z\rangle`$는 에너지가 완전히 같습니다(축퇴, degenerate). 하지만 양자우물 속 전자는 수직 전기장에 의해 위쪽 **Si/SiGe 계면(interface)** 에 밀착해 있습니다. 급격한 계면 퍼텐셜 $`V(z)`$가 $`|+z\rangle`$와 $`|-z\rangle`$를 섞어 주는 비대각 행렬 요소를 **복소 intervalley coupling(밸리 간 결합)** $`\Delta = |\Delta|e^{i\phi_v}`$라고 씁니다.

두 bare valley의 대각 에너지가 같으므로(기준을 0으로 둠), 기저 $`\{|+z\rangle, |-z\rangle\}`$에서 표준 valley Hamiltonian은 다음과 같습니다 [Friesen & Coppersmith (2010); Paquelet Wuetz et al., *Nat. Commun.* **13**, 7730 (2022)].

```math
H_v=\begin{pmatrix}
0 & \Delta\\
\Delta^* & 0
\end{pmatrix}
```

```math
H_v=|\Delta|\begin{pmatrix}
0 & e^{i\phi_v}\\
e^{-i\phi_v} & 0
\end{pmatrix}
```

고유값 방정식 $`\det(H_v - E I) = E^2 - |\Delta|^2 = 0`$에서 두 고유값은 $`E_\pm = \pm |\Delta|`$가 되며, 두 valley 고유상태의 에너지 차이인 **valley splitting** $`E_{\mathrm{VS}}`$는 다음과 같습니다.

```math
\boxed{E_{\mathrm{VS}} = E_+ - E_- = 2|\Delta|}
```

이때 에너지 고유상태(바닥 상태 $`|v_-\rangle`$, 들뜬 상태 $`|v_+\rangle`$)는 $`|+z\rangle`$와 $`|-z\rangle`$의 중첩 상태입니다.

```math
|v_\pm\rangle = \frac{1}{\sqrt{2}} \left( |+z\rangle \pm e^{-i\phi_v}|-z\rangle \right)
```

![그림 2.1-3. 계면 퍼텐셜에 의한 intervalley mixing과 표준 bare-valley 모델의 에너지 분리](figures/2.1_03_interface_mixing.svg)

> **그림 2.1-3 설명:** 표준 valley splitting 형성 과정 개념도.  
> - **(a) 계면 유도 밸리 혼합 모식도:** **진회색 실선**은 수직 전기장과 계면 장벽이 만든 퍼텐셜 $`V(z)`$, **빨간 수직 점선**은 상단 Si/SiGe 계면 위치 $`z_{\mathrm{int}}`$다. **파란 실선과 연파란 음영**은 우물 안에 갇힌 전자의 포락선 확률밀도 $`|F(z)|^2`$이며, 그 안의 **청록색 얇은 진동 곡선**은 $`\pm k_0`$에 의한 빠른 공간 진동을 나타낸다.  
> - **(b) 에너지 준위 분리 도식:** 왼쪽 **회색 선**은 결합이 없을 때($`\Delta=0`$) 축퇴된 $`|+z\rangle, |-z\rangle`$ 상태다. **주황색 화살표**($`\Delta = |\Delta|e^{i\phi_v}`$)로 두 상태가 섞이면 오른쪽처럼 바닥 상태 $`|v_-\rangle`$ (**파란 선**, $`E_- = -|\Delta|`$)와 들뜬 상태 $`|v_+\rangle`$ (**주황 선**, $`E_+ = +|\Delta|`$)로 갈라지며, 간격(**청록색 양방향 화살표**)이 정확히 $`E_{\mathrm{VS}} = 2|\Delta|`$가 된다.

---

### 3.2 왜 "급격한" 계면이어야 $`2k_0`$를 이어주는가? (완만한 계면 vs 급격한 계면)

두 상태 $`|+z\rangle, |-z\rangle`$는 같은 포락선 $`F(z)`$에 반대 방향 평면파 $`e^{\pm i k_0 z}`$가 곱해진 형태($`\Psi_{\pm z}(z) \approx F(z) e^{\pm i k_0 z}`$)입니다. 이는 격자 주기 Bloch 인자 $`u_{\pm z}(\mathbf r)`$를 생략한 교육용 envelope 근사입니다. 실제 행렬 요소에는 Bloch 인자 및 3차원 무질서가 포함됩니다. 이를 비대각 행렬 요소 $`\Delta = \langle +z | V(z) | -z \rangle`$에 대입하면 지수가 합쳐져 **$`2k_0`$로 진동하는 푸리에 적분**이 됩니다.

```math
\Delta=\int_{-\infty}^{\infty}\Psi_{+z}^*(z)V(z)\Psi_{-z}(z)\,dz
```

```math
\Delta=\int_{-\infty}^{\infty}|F(z)|^2V(z)e^{-i2k_0z}\,dz
```

실리콘의 $`a_0 \approx 0.543\,\text{nm}`$, $`k_0 \approx 0.85 \cdot \frac{2\pi}{a_0} \approx 9.84\,\text{nm}^{-1}`$을 대입하면 진동 한 주기의 길이는 겨우

```math
\lambda_{2k_0} = \frac{2\pi}{2k_0} = \frac{\pi}{k_0} \approx 0.32\,\text{nm} \quad (\text{원자 약 2층 두께})
```

입니다. 1차원 유효질량 슈뢰딩거 방정식($`V_0 = 150\,\text{meV}`$, 수직 전기장 $`10\,\text{meV/nm}`$, $`m_l = 0.916\,m_0`$)으로 직접 구한 완만한 계면($`W = 0.80\,\text{nm}`$)과 급격한 계면($`W = 0.04\,\text{nm}`$)의 차이는 다음과 같습니다.

* **완만한 계면 ($`W = 0.80\,\text{nm} \gg \lambda_{2k_0}`$):** $`0.32\,\text{nm}`$ 한 주기 동안 $`V(z)`$가 거의 변하지 않으므로 피적분함수의 $`+`$ 구간과 $`-`$ 구간 면적이 서로 상쇄되어 $`|\Delta_{\mathrm{smooth}}| \approx 0`$이 됩니다.
* **급격한 계면 ($`W = 0.04\,\text{nm} \ll \lambda_{2k_0}`$):** 반주기보다 짧은 구간에서 $`V(z)`$가 $`0 \to 150\,\text{meV}`$로 수직 도약하므로 $`+`$와 $`-`$의 상쇄 대칭이 깨지고 큰 적분값이 살아남습니다. 동일한 $`V_0 = 150\,\text{meV}`$ 조건에서도 아래 계산에서 $`|\Delta_{\mathrm{sharp}}|`$는 $`|\Delta_{\mathrm{smooth}}|`$보다 **약 859배** 큽니다 (첨부 교육용 계산의 결과이며, 문헌의 보편적 정량값이 아님; Losert et al., *Phys. Rev. B* **108**, 125405 (2023)은 계면·합금 무질서 관련 참고 문헌).

![그림 2.1-4. 완만한 계면과 급격한 계면에서의 퍼텐셜, 포락선 확률밀도 및 2k0 푸리에 피적분함수 비교](figures/2.1_04_smooth_vs_sharp.svg)

> **그림 2.1-4 설명:** 1차원 유효질량 슈뢰딩거 방정식($`V_0 = 150\,\text{meV}`$, 수직 전기장 $`10\,\text{meV/nm}`$, $`m_l = 0.916\,m_0`$)의 직접 수치해 결과. 왼쪽 열 **(a)** 는 완만한 계면($`W=0.80\,\text{nm}`$, 약 6원자층), 오른쪽 열 **(b)** 는 급격한 계면($`W=0.04\,\text{nm}`$, 1원자층 미만)이다.  
> - **위쪽 두 패널 (퍼텐셜과 포락선):** **검은 실선과 아래 회색 음영**은 왼쪽 축(meV)에 대응하는 계면 퍼텐셜 $`V(z)`$다. **파란 실선과 아래 연파란 음영**은 오른쪽 축에 대응하는 바닥 포락선 확률밀도 $`|F(z)|^2`$다. 세로 점선은 계면 중심 $`z=0`$을 표시한다.  
> - **아래쪽 두 패널 ($`2k_0`$ 푸리에 피적분함수):** **검은 진동 곡선**은 결합의 위상 방향으로 투영한 적분 $`|\Delta| = \int |F(z)|^2 V(z)\cos(2k_0 z + \phi_v)\,dz`$의 피적분함수다. **청록색 음영**은 적분에 $`+`$로 기여하는 봉우리(lobe), **빨간색 음영**은 $`-`$로 기여하는 골(lobe)이다. (a)에서는 $`+`$와 $`-`$ 면적이 거의 똑같아 합이 0에 수렴하지만, (b)에서는 $`z=0`$의 급격한 도약으로 상쇄가 깨져 유한 장벽 안쪽 첫 청록색 $`+`$ 봉우리가 크게 살아남는다.

---

### 3.3 유한 장벽에서 바닥 상태(마디)와 들뜬 상태(배)가 모두 가능한 이유

다음은 단순화된 1차원 유한 장벽 예시입니다. 실제 장벽 높이·침투 길이는 조성, 유효질량, 에너지에 따라 달라집니다. 무한 퍼텐셜 우물($`V_0 = \infty`$)에서는 경계에서 $`F(0)=0`$이 강제되므로 경계가 항상 마디(node)입니다. 그러나 실제 Si/SiGe 장벽은 **$`V_0 \approx 150\,\text{meV}`$의 유한 장벽**이므로, 경계에서 $`F(0) > 0`$이고 장벽 내부($`z > 0`$)로 지수 감쇠하는 침투 꼬리 $`F(z) = F(0)e^{-\kappa z}`$가 존재합니다($`\kappa \approx 1.73\,\text{nm}^{-1}`$, 확률밀도 침투 깊이 $`1/(2\kappa) \approx 0.29\,\text{nm}`$).

두 고유상태의 전체 확률밀도(격자 주기 블로흐 인자 생략, 교육용 모형)를 전개하면 포락선 $`|F(z)|^2`$ 안에 빠른 정상파($`\lambda_{2k_0} = \pi/k_0 \approx 0.32\,\text{nm}`$)가 들어갑니다.

```math
|\Psi_+(z)|^2 = |F(z)|^2 \left[ 1 + \cos(2k_0 z + \phi_v) \right], 
```

```math
|\Psi_-(z)|^2 = |F(z)|^2 \left[ 1 - \cos(2k_0 z + \phi_v) \right]
```

* **바닥 상태 $`|\Psi_-(z)|^2`$:** 유한 장벽 바로 안쪽($`z > 0`$)에 빠른 정상파의 **마디(0)** 가 놓입니다. 이 그림의 위상 선택에서는 장벽 퍼텐셜 $`V_0`$와의 겹침 적분 $`\int_{z>0}|\Psi_-|^2 V_0\,dz`$가 최소가 되어 에너지가 $`E_0 - |\Delta|`$로 내려갑니다.
* **들뜬 상태 $`|\Psi_+(z)|^2`$:** 같은 장벽 내부 위치에 빠른 정상파의 **배(극대)** 가 놓입니다. 유한 장벽이므로 $`F(z) \neq 0`$이어서 경계 조건에 위배되지 않으며, 장벽 퍼텐셜과의 겹침 적분 $`\int_{z>0}|\Psi_+|^2 V_0\,dz`$가 최대가 되어 에너지가 $`E_0 + |\Delta|`$로 올라갑니다. 이 투영된 두 상태 모형에서는 결합에 의한 에너지 차이가 $`2|\Delta| = E_{\mathrm{VS}}`$입니다.

![그림 2.1-5. 무한 장벽 대 유한 장벽 포락선 비교와 유한 장벽 내부의 바닥·들뜬 정상파 확률밀도](figures/2.1_05_finite_barrier_standing_waves.svg)

> **그림 2.1-5 설명:** 1차원 슈뢰딩거 수치해로 확인한 유한 장벽 침투와 정상파 에너지 분리.  
> - **(a) 포락선 진폭 $`F(z)`$ 비교:** 세로 **빨간 점선**($`z=0`$) 왼쪽은 Si 우물, 오른쪽 **회색 음영**은 SiGe 장벽이다. **회색 점선**은 무한 장벽($`V_0=\infty`$) 해로 경계 $`z=0`$에서 엄격히 $`F(0)=0`$(회색 점)이 된다. 반면 실제 유한 Si/SiGe 장벽($`V_0=150\,\text{meV}`$) 해인 **파란 실선**은 경계에서 $`F(0)>0`$(파란 점)이며, 장벽 내부로 침투 꼬리(**파란 음영**, $`1/(2\kappa)\approx 0.29\,\text{nm}`$)가 뻗어 나간다.  
> - **(b) 계면 부근 확대 ($`|\Psi_\pm(z)|^2`$):** **검은 점선**은 진동 상한선인 포락선 $`2|F(z)|^2`$이며, 오른쪽 **회색 음영**은 $`V_0=150\,\text{meV}`$ SiGe 장벽이다. **주황 실선**은 들뜬 상태 $`|\Psi_+(z)|^2`$, **파란 실선**은 바닥 상태 $`|\Psi_-(z)|^2`$다. 장벽 내부($`z>0`$)의 **주황 음영과 주황 점**은 들뜬 상태가 장벽 안에 배(antinode)를 두어 퍼텐셜 에너지를 더 많이 밟는 모습을, 같은 위치의 **파란 점과 파란 음영**은 바닥 상태가 마디(node)를 두어 장벽 겹침을 최소화하는 모습을 보여준다.

---

## 4. 복소 결합 $`\Delta = |\Delta|e^{i\phi_v}`$의 크기와 위상, 그리고 비단열 전이

### 4.1 $`|\Delta|`$와 $`\phi_v`$의 역할 구분

복소 평면에서 $`\Delta = |\Delta| e^{i\phi_v}`$의 두 성분은 서로 다른 물리량을 결정합니다.

| 성분 | 기하학적 의미 | 물리적 역할 |
| --- | --- | --- |
| Magnitude (크기) | 원점에서의 거리 | 두 고유준위의 에너지 간격 결정 |
| Phase (위상) | 복소 평면의 각도 | 고정 bare-valley basis에서 고유상태의 상대 위상 결정 |

크기와 에너지 간격의 관계:

```math
E_{\mathrm{VS}}=2|\Delta|
```

고유상태의 구성:

```math
|v_\pm\rangle=\frac{|+z\rangle\pm e^{-i\phi_v}|-z\rangle}{\sqrt{2}}
```

크기가 같고 위상만 달라지면 splitting은 동일합니다. 다만 같은 고정 기저에서 고유벡터가 달라집니다. 절대 phase는 기저 선택에 의존하며, 위치 간 변화를 비교할 때에는 동일한 기저를 사용해야 합니다.

![그림 2.1-6. 복소 평면에서의 intervalley coupling 크기와 위상의 역할](figures/2.1_06_complex_delta.svg)

> **그림 2.1-6 설명:** 복소 결합 $`\Delta = |\Delta|e^{i\phi_v}`$의 크기와 위상 분리.  
> - **(a) 복소 $`\Delta`$ 평면:** 가로축은 $`\mathrm{Re}\,\Delta`$, 세로축은 $`\mathrm{Im}\,\Delta`$($`\mu\text{eV}`$)이며 **청록색 점선 원**은 반지름 $`|\Delta|=50\,\mu\text{eV}`$인 등-$`E_{\mathrm{VS}}`$($`100\,\mu\text{eV}`$) 궤적이다. **파란 화살표**($`\Delta_1 = 30+40i\,\mu\text{eV}`$)와 위상을 $`+\pi/2`$만큼 회전(**보라색 점선 호**)시킨 **주황 화살표**($`\Delta_2 = -40+30i\,\mu\text{eV}`$)는 같은 원 위에 있으므로 $`E_{\mathrm{VS}}`$가 동일하다.  
> - **(b) 두 성분의 물리적 역할 요약:** 위쪽 **파란 박스**는 반지름 $`|\Delta|`$가 에너지 간격 $`E_{\mathrm{VS}}=2|\Delta|`$를 제어함을, 아래쪽 **주황 박스**는 각도 $`\phi_v`$가 고유기저 구성을 회전시키며 공간 변화율 $`\partial_x\phi_v`$가 valley 전이를 직접 구동함을 정리한다.

---

실제 고유상태의 마디/배가 특정 계면 위치에 반드시 놓이는 것은 아닙니다. 아래 그림은 Bloch 인자를 생략하고 선택한 위상에서의 개념도입니다.

### 4.2 원자 단차($`\Delta z`$)에 의한 고유상태 뒤바뀜과 비단열 전이

계면을 통째로 평행 이동시키는 단순 모형에서 $`\Delta z = \pi/(2k_0) \approx 0.16\,\text{nm}`$를 택하면 $`\Delta`$의 위상 변화는 $`-2k_0\Delta z=-\pi`$ (mod $`2\pi`$)입니다. 이는 정확한 역할 반전을 보여 주기 위한 교육용 선택입니다. 실제 Si(001) 단원자층 높이 $`a_0/4\approx0.136\,\text{nm}`$는 약 $`0.85\pi`$의 위상 변화를 주며, 여러 terrace에 걸친 dot에서는 복소 기여의 가중합을 고려해야 합니다. 위치 $`x_1`$($`\phi_v = \phi_1`$)과 위치 $`x_2`$($`\phi_v = \phi_1 + \pi`$)를 비교하면:

```math
|v_-(x_1)\rangle=\frac{|+z\rangle-e^{-i\phi_1}|-z\rangle}{\sqrt{2}}
```

```math
|v_+(x_2)\rangle=\frac{|+z\rangle+e^{-i(\phi_1+\pi)}|-z\rangle}{\sqrt{2}}
```

```math
|v_-(x_1)\rangle=|v_+(x_2)\rangle
```

즉, **$`x_1`$의 바닥 상태가 $`x_2`$의 들뜬 상태와 완전히 일치**합니다.

![그림 2.1-7. 계면 원자 단차에 의한 정상파의 바닥·들뜬 역할 반전](figures/2.1_07_step_x1_x2_swap.svg)

> **그림 2.1-7 설명:** 공간에 고정된 두 정상파 패턴 **Wave A(파란 실선)** 와 **Wave B(주황 실선)** 를 계면 위치 이동 전후로 비교한 수치해 그림.  
> - **(a) 위치 $`x_1`$ (계면 $`z_1=0`$, 빨간 수직 점선):** 오른쪽 **회색 음영**이 SiGe 장벽이다. 장벽 안쪽에서 Wave A(파란 선)는 마디를 가져 바닥 상태 $`|v_-(x_1)\rangle`$가 되고, Wave B(주황 선, 주황 음영)는 배를 가져 들뜬 상태 $`|v_+(x_1)\rangle`$가 된다.  
> - **(b) 위치 $`x_2`$ (교육용 반주기 단차로 계면이 $`z_2 = \Delta z \approx 0.16\,\text{nm}`$로 이동, 빨간 양방향 화살표):** 장벽 시작점이 반주기($`\lambda_{2k_0}/2`$)만큼 오른쪽으로 밀리면, $`x_1`$에서 바닥 상태였던 **동일한 Wave A(파란 선, 파란 음영)** 의 다음 배가 새 장벽 안에 걸려 들뜬 상태 $`|v_+(x_2)\rangle`$로 바뀌고, Wave B(주황 선)가 바닥 상태 $`|v_-(x_2)\rangle`$가 된다.

전자가 속도 $`v`$로 이동할 때 순간 고유기저 $`\{|v_-(t)\rangle, |v_+(t)\rangle\}`$로 좌표계를 옮기면, 슈뢰딩거 방정식의 시간 미분항에서 위상 변화율 $`\dot{\phi}_v = v\,\partial_x\phi_v`$가 **비대각 전이 결합항**으로 직접 나타납니다 [Losert et al., *PRX Quantum* **5**, 040322 (2024)].

```math
H_{\mathrm{ad}}(t)=\frac12
\begin{pmatrix}
-E_{\mathrm{VS}}(t) & \hbar\dot{\phi}_v(t)\\
\hbar\dot{\phi}_v(t) & E_{\mathrm{VS}}(t)
\end{pmatrix}
```

위 식은 $`U=(|v_-\rangle,|v_+\rangle)`$의 기저 변환 $`U^\dagger H U-i\hbar U^\dagger\dot U`$에서 공통 대각 gauge 항 $`-\hbar\dot\phi_v/2`$를 제거한 형태입니다.

* **단열 조건 (국소 지표 $`\eta=\hbar|\dot{\phi}_v|/(2E_{\mathrm{VS}})\ll 1`$):** 이동이 충분히 느리거나 $`E_{\mathrm{VS}}`$가 충분히 크면 전자가 회전하는 바닥 상태 $`|v_-(t)\rangle`$를 따라갑니다.
* **비단열 전이 위험 (국소 지표가 작지 않을 때):** 예를 들어 $`20\,\text{nm}`$ 구간에서 $`\phi_v`$가 $`\pi`$만큼 변하는 지점을 $`v = 10\,\text{m/s}`$($`\Delta t = 2\,\text{ns}`$)로 지나가면 비대각 결합은 $`\hbar|\dot{\phi}_v|/2\approx0.517\,\mu\text{eV}`$입니다. $`E_{\mathrm{VS}}=100\,\mu\text{eV}`$에서는 $`\eta\approx0.0052`$, $`E_{\mathrm{VS}}=2\,\mu\text{eV}`$에서는 $`\eta\approx0.26`$으로 커집니다. 후자는 비단열 전이 위험이 증가함을 뜻하지만 최종 전이 확률을 단정할 수는 없습니다. 전체 시간 진화와 간섭이 중요합니다.

---

### 4.3 "고립된 밸리"와 결합된 4준위 시스템의 차이

전체 4준위 Hamiltonian $`H(x) = H_{\mathrm{spin}}(x)\otimes I_v + I_s\otimes H_v(x) + H_{sv}(x)`$에서 **고립된 밸리(isolated valley)** 란 스핀–밸리 결합($`H_{sv}=0`$)을 끄고 밸리 블록 $`H_v(x) = |\Delta(x)|(\cos\phi_v(x)\,\tau_x - \sin\phi_v(x)\,\tau_y)`$만 단독으로 시간 진화시키는 상황을 뜻합니다.

1. **고립된 밸리($`H_{sv}=0`$), $`\phi_v = \text{상수}`$:** $`|\Delta(x)|>0`$이고 처음 바닥 상태라면, $`|\Delta(x)|`$가 작아져도 행렬 방향이 고정되어 $`[H_v(x_1), H_v(x_2)] = 0`$이므로 고유기저가 회전하지 않아 전이 확률은 정확히 $`P_{\mathrm{ex}} = 0`$입니다.
2. **고립된 밸리($`H_{sv}=0`$), $`\phi_v(x)`$ 변화:** 일반적으로 $`[H_v(x_1), H_v(x_2)] \neq 0`$이며 비대각 항 $`\frac{\hbar}{2}\dot{\phi}_v`$가 $`|v_-\rangle \to |v_+\rangle`$ 전이를 가능하게 합니다 (최종 확률은 경로와 속도에 의존).
3. **결합된 4준위 시스템($`H_{sv} \neq 0`$):** $`\phi_v`$가 상수여도 $`E_{\mathrm{VS}}(x) \approx E_Z`$인 **spin–valley hot spot**에서 해당 두 상태를 연결하는 non-zero coupling matrix element가 있으면 $`|\uparrow, v_-\rangle \leftrightarrow |\downarrow, v_+\rangle`$ 혼합이 생기며 전이가 가능해집니다 [Yang et al., *Nat. Commun.* **4**, 2069 (2013); Huang & Hu, *Phys. Rev. B* **90**, 235315 (2014)].

![그림 2.1-8. 고립된 밸리(위상 고정·위상 변화)와 결합된 4준위 시스템의 전이 조건 비교](figures/2.1_08_isolated_vs_coupled.svg)

> **그림 2.1-8 설명:** $`x=0`$에 저밸리 포켓이 있는 경로에서 세 물리적 상황의 에너지 준위(세로축, $`\mu\text{eV}`$)와 전이 발생 여부 비교.  
> - **(a) 고립된 밸리($`H_{sv}=0`$, $`\phi_v=\text{상수}`$):** **파란 곡선**은 바닥 준위 $`E_-=-|\Delta(x)|`$, **주황 곡선**은 들뜬 준위 $`E_+=+|\Delta(x)|`$다. 두 위치의 $`H_v`$가 가환하므로 파란 곡선 위의 상태가 화살표처럼 바닥 브랜치를 그대로 따라가며 전이가 일어나지 않는다($`P_{\mathrm{ex}}=0`$).  
> - **(b) 고립된 밸리($`H_{sv}=0`$, $`\dot{\phi}_v \neq 0`$):** 중앙 **연빨강 음영**은 에너지 간격 $`E_{\mathrm{VS}}`$가 좁아진 구간이다. 비대각 항 $`\frac{\hbar}{2}\dot{\phi}_v`$ 때문에 **빨간 화살표**처럼 $`|v_-\rangle \to |v_+\rangle`$ 비단열 전이가 가능하다.  
> - **(c) 스핀–밸리 결합이 켜진 4준위($`H_{sv}\neq 0`$):** 아래부터 **연파랑**($`|\downarrow, v_-\rangle`$), **청록**($`|\uparrow, v_-\rangle`$), **보라**($`|\downarrow, v_+\rangle`$), **연주황**($`|\uparrow, v_+\rangle`$) 네 준위가 나타난다. **회색 점선**은 결합이 없을 때의 교차 경로이며, $`E_{\mathrm{VS}}(x) \approx E_Z`$인 두 지점(**빨간 점**, spin–valley hot spot)에서 결합 $`H_{sv}`$가 회피 교차(avoided crossing)를 열어 $`\phi_v`$가 일정해도 스핀–밸리 혼합이 일어난다.

---

## 5. 숫자 예제 — 실제 스핀 셔틀링에서 왜 문제가 되나?

* 한 위치에서 $`|\Delta| = 50\,\mu\text{eV}`$이면 $`E_{\mathrm{VS}} = 2|\Delta| = 100\,\mu\text{eV}`$입니다. 이를 주파수로 환산하면 약 24 GHz입니다 (E_VS/h, h ≈ 4.14 μeV/GHz).
* 외부 자기장 $`B \approx 0.7\text{--}1\,\text{T}`$에서 스핀 Zeeman splitting $`E_Z = g\mu_B B`$도 약 $`20\text{--}28\,\text{GHz}`$ ($`80\text{--}115\,\mu\text{eV}`$)로 **에너지 스케일이 서로 겹칩니다.**
* 실제 Si/SiGe 소자에서는 계면 원자 단차와 SiGe 합금의 무작위 Ge 분포(alloy disorder) 때문에 셔틀링 경로를 따라 $`E_{\mathrm{VS}}(x)`$가 $`1.5\text{--}200\,\mu\text{eV}`$ 범위에서 요동치며 $`\phi_v(x)`$도 불규칙하게 변합니다 [Volmer et al., *npj Quantum Inf.* **10**, 61 (2024); *Nat. Commun.* **17**, 5448 (2026)]. 따라서 스핀만 다루지 않고 **스핀과 밸리를 합친 4준위 시스템**으로 해석해야 합니다.

![그림 2.1-9. Si/SiGe 셔틀링 채널의 계면 무질서와 경로상 E_VS(x) 대 E_Z 에너지 교차 개념도](figures/2.1_09_energy_scales_shuttling.svg)

> **그림 2.1-9 설명:** 셔틀링 중 밸리 자유도가 스핀 큐비트 결맞음을 위협하는 구조 개념도(실제 소자 측정 프로파일이 아닌 교육용 도식).  
> - **(a) 물리적 셔틀링 채널:** 아래 **연파란 영역**은 Si 양자우물, 위 **회색 영역**은 SiGe 장벽이며 경계의 **빨간 실선**은 원자 단차가 있는 상단 계면, **회색 작은 점들**은 무작위로 분포한 Ge 원자(alloy disorder)다. **파란 타원($`e^-`$)과 파란 화살표**는 속도 $`v`$로 이동하는 전자를 나타낸다.  
> - **(b) 경로에 따른 에너지 스케일 비교:** **청록 실선**은 위치에 따라 변하는 valley splitting $`E_{\mathrm{VS}}(x) = 2|\Delta(x)|`$, **주황 점선**은 Zeeman splitting $`E_Z = g\mu_B B`$다. 중앙 **연빨강 음영**은 $`E_{\mathrm{VS}}(x)`$가 크게 낮아지는 저밸리 포켓이며, 두 곡선이 만나는 **빨간 점 두 곳**이 $`E_{\mathrm{VS}}(x) \approx E_Z`$인 spin–valley hot spot이다.

---


## 6. 연습문제

먼저 문제만 풀어 본 뒤 7절의 해설과 비교합니다. 수치 계산은 교육용 단순 모형을 기준으로 합니다.

1. **Valley 선택.** Bulk Si의 여섯 valley 중 Si/SiGe 양자우물에서 ±z 두 valley가 낮아지는 이유를 strain과 confinement로 구분하여 설명하세요. 동일한 우물 폭에서 유효질량 0.92 m₀와 0.19 m₀에 대응하는 confinement energy 비를 계산하세요.
2. **복소 결합과 splitting.** Δ = 30 + 40i μeV의 magnitude, valley splitting, phase를 구하세요. Δ를 +90° 회전시키면 무엇이 달라지나요?
3. **계면의 공간 스케일.** 왜 두 bare valley의 결합에 2k₀ Fourier component가 등장하나요? k₀ = 9.84 nm⁻¹일 때 주기와 반주기를 계산하고, smooth interface와 abrupt interface의 차이를 설명하세요.
4. **Sudden displacement.** 크기가 같고 phase만 90° 다른 두 위치를 생각하세요. 처음 바닥 valley에 있던 전자가 순간 이동하여 상태를 유지한다면 새 위치의 excited valley 점유 확률은? Phase 차이가 180°이면?
5. **작은 gap과 nonadiabatic transition.** 20 nm 구간에서 phase가 π만큼 일정하게 변하고 속도가 10 m/s이면 통과 시간과 비대각 결합 에너지의 크기를 구하세요. Gap이 100 μeV와 2 μeV일 때 국소 adiabaticity 지표를 비교하세요.
6. **Isolated valley vs spin–valley.** Valley phase가 상수인데 splitting이 작아지면 반드시 valley excitation이 발생하나요? Spin–valley coupling이 non-zero인 4준위 모형에서는 어떤 추가 조건이 중요한가요?

## 7. 해설

### 문제 1. Strain과 confinement

Strain은 anisotropic deformation potential을 통해 방향별 전도대 에너지를 다르게 이동시킵니다. Confinement는 별개 효과로, 동일한 우물 폭에서 z 방향 유효질량이 클수록 구속 에너지가 작습니다.

```math
\frac{E_{\mathrm{conf},z}}{E_{\mathrm{conf},xy}}=\frac{m_t}{m_l}=\frac{0.19}{0.92}\simeq0.207
```

단순 동일 우물 모형에서 ±z valley의 confinement energy는 면내 valley의 약 21%입니다. 실제 차이는 strain, 장벽과 조성에도 의존합니다. 이 두 효과는 낮은 두 valley를 선택하며, 남은 두 valley의 splitting은 3절의 intervalley mixing으로 설명합니다.

### 문제 2. Magnitude와 phase

```math
|\Delta|=\sqrt{30^2+40^2}=50\ \mu\mathrm{eV}
```

```math
E_{\mathrm{VS}}=2|\Delta|=100\ \mu\mathrm{eV}
```

```math
\phi_v=\mathrm{atan2}(40,30)\simeq53.13^\circ
```

+90° 회전은 i를 곱하는 것과 같습니다.

```math
\Delta'=i\Delta=-40+30i\quad(\mu\mathrm{eV})
```

Magnitude와 splitting은 불변이고 phase는 약 143.13°입니다. 고정 bare basis에서 eigenstate의 상대 위상이 바뀝니다.

### 문제 3. 빠른 Fourier 진동

Bra와 ket의 빠른 평면파 인자가 각각 exp(−ik₀z)이므로 그 곱은 exp(−2ik₀z)입니다. 3.2절의 적분에 2k₀ Fourier component가 나타나는 이유입니다.

```math
\lambda_{2k_0}=\frac{\pi}{k_0}\simeq0.319\ \mathrm{nm}
```

```math
\frac{\lambda_{2k_0}}{2}\simeq0.160\ \mathrm{nm}
```

Smooth interface에서는 양·음 적분 기여가 크게 상쇄됩니다. Abrupt interface나 원자 규모 disorder는 큰 파수의 Fourier component를 제공할 수 있습니다. 정확한 결합값은 envelope와 potential에 따라 달라지며, smooth interface에서 반드시 정확히 0이 되는 것은 아닙니다.

### 문제 4. 순간 이동과 eigenbasis overlap

Sudden approximation에서는 이동이 충분히 빨라 초기 상태가 유지된 채 새 위치의 고유기저로 투영된다고 가정합니다. 두 위치의 phase 차이를 δφ로 두면 3.1절의 고유상태로부터

```math
\langle v_+(x_2)|v_-(x_1)\rangle=\frac{1-e^{i\delta\phi}}{2}
```

```math
P_e=\sin^2\left(\frac{\delta\phi}{2}\right)
```

90° 차이는 1/2, 180° 차이는 1입니다. 이는 고립된 두 준위, non-zero gap, 순간 이동을 가정한 결과입니다. 유한 이동 시간에는 전체 시간 진화가 필요합니다.

### 문제 5. 통과 시간과 국소 지표

```math
\Delta t=\frac{20\ \mathrm{nm}}{10\ \mathrm{m/s}}=2\ \mathrm{ns}
```

```math
|\dot{\phi}_v|=\frac{\pi}{2\ \mathrm{ns}}
```

ℏ ≈ 0.6582 μeV·ns이므로

```math
\frac{\hbar|\dot{\phi}_v|}{2}\simeq0.517\ \mu\mathrm{eV}
```

```math
\eta_{100}=\frac{0.517}{100}\simeq0.00517
```

```math
\eta_{2}=\frac{0.517}{2}\simeq0.259
```

작은 gap에서 같은 basis rotation rate의 상대적 효과가 커집니다. 그러나 η는 국소 지표이며 최종 excitation probability 자체가 아닙니다.

### 문제 6. Isolated valley와 coupled system

Isolated valley에서 phase가 일정하고 magnitude가 양수이면 모든 위치의 Hamiltonian은 동일한 Pauli 방향에 비례합니다. 따라서 서로 commute하며 초기 바닥 고유상태는 위상만 얻습니다. Gap 감소만으로는 excitation이 생기지 않습니다.

4준위에서는 spin splitting과 valley splitting이 가까워지고 해당 공명 쌍 사이에 non-zero matrix element가 있을 때 서로 다른 spin과 valley 상태가 혼합될 수 있습니다. 초기 상태와 이동 속도도 중요합니다. Coupling이 존재한다고 특정 전이 확률이 보장되지는 않습니다. 다음 단원에서 공명 쌍을 계산합니다.

## 참고 문헌 (2.1 인용)

1. M. Friesen and S. N. Coppersmith, *Phys. Rev. B* **81**, 115324 (2010).
2. C. H. Yang et al., *Nat. Commun.* **4**, 2069 (2013).
3. P. Huang and X. Hu, *Phys. Rev. B* **90**, 235315 (2014).
4. B. Paquelet Wuetz et al., *Nat. Commun.* **13**, 7730 (2022).
5. G. Burkard, T. D. Ladd, A. Pan, J. M. Nichol, and J. R. Petta, *Rev. Mod. Phys.* **95**, 025003 (2023).
6. M. P. Losert et al., *Phys. Rev. B* **108**, 125405 (2023).
7. M. P. Losert et al., *PRX Quantum* **5**, 040322 (2024).
8. M. Volmer et al., *npj Quantum Inf.* **10**, 61 (2024); *Nat. Commun.* **17**, 5448 (2026).
