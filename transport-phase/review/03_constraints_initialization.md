# 물리적 제약과 수치적 초기화 — 연구 요약

**선행 지식 / Prerequisites:** [Ramsey](02_ramsey_wrapping.md)

**핵심 결론 / Takeaway:** 식별 가능성, branch coverage와 수치 초기화는 서로 다른 문제이다.

개념과 계산을 복습하기 위한 요약 노트. 그림 및 수치는 교육용 예제와 연구 보고값을 구별한다.

## 1. Paper 1에서 실제로 무엇을 하고 있는가?

전자 스핀의 위상을 정확히 예측할 수 있다면 virtual Z 등으로 원하지 않는 위상 회전을 보정할 수 있습니다. 그런데 모든 이동 경로를 실험해서 측정하는 것은 비효율적입니다.

그래서 일부 경로에서만 측정하고, 위상 예측 모델을 보정(calibration)한 뒤, 아직 측정하지 않은 경로의 위상을 예측하는 것이 목표입니다.


![03 calibration routes](figures/03_calibration_routes.svg)

*공통 출발점에서 서로 다른 끝점까지 왕복하는 경로. 일부 경로로 보정하고 나머지 경로를 예측합니다. 실제 경로의 길이는 재현한 그림이 아닙니다.*


실제 원고에서는 공개된 65-point Larmor-frequency profile 및 실험 readout 조건을 이용합니다. 다만 각 경로의 Ramsey 관측값은 컴퓨터에서 생성한 합성 데이터입니다. 새 소자에서 직접 수행한 이동 실험은 아닙니다.

경로는 long-duration 13개로 나뉩니다.

| 경로 | 개수 | 무엇을 하는가? |
|---|---:|---|
| Training | 5 | 모델 계수를 적합 |
| Validation | 4 | 적합 설정을 선택 |
| Held-out test | 4 | 새 경로의 위상 예측 평가 |

Validation에서 설정을 선택하면 training+validation 9개로 다시 적합합니다. Test 경로는 적합에 사용하지 않습니다. 별도의 anchor routes에서 추정한 위치·주파수 오프셋 및 공통 위상 기준은 적합 전에 고정합니다. 이 anchor routes는 뒤에서 설명할 winding 기준점과는 역할이 다릅니다.

**연구 범위:** 공개된 QuTech 프로파일과 readout 조건은 실험 기반 입력이지만, 경로별 truth 및 Ramsey counts는 자체 합성 benchmark이다. 첫 nominal long-route phase의 branch-cut 근접성은 그 경로 설계와 profile의 결합에서 발생한다. 첫 winding=0 convention은 QuTech 원전 분석 코드가 아니라 자체 historical initializer의 규약이다. 연구의 핵심은 이 규약과 absolute linear fit의 조합이 만드는 numerical sensitivity를 제거하고 물리 제약의 효과와 구분하는 것이다. 실제 장치 또는 다른 분석법 대비 효과는 별도 검증이 필요하다. [상세 자료 경계](../B1_larmor_phase.md) · [초기화 mechanism](../B5_beam_search.md) · [연구 한계](../B7_results_limitations.md).

## 2. 왜 여러 모델을 비교하는가?

앞에서 배운 이동 위상은

$$
\theta_{{\rm prof},r}=\gamma F_r,\qquad F_r=\int_{x_0}^{x_r} f_L(x)\,dx.
$$

$F_r$는 r번째 경로의 주파수 profile 면적, $\gamma$는 면적을 위상으로 바꾸어 주는 scale입니다.

기준 profile만으로 모든 위상을 완벽하게 예측할 수 없다면 추가 보정항이 필요할 수 있습니다. 구조를 이해하기 위한 축약식은

$$
\phi_r\simeq\phi_{{\rm anchor},r}+\gamma F_r+\sum_{j=1}^{5}c_jb_j(r).
$$

첫 항은 공통 기준점 보정, 두 번째는 물리적 profile, 세 번째는 부드러운 보정(smooth correction)입니다.

| 모델 | Profile scale | Correction 계수 |
|---|---|---|
| B2 | Profile 항 없음 | 5개 모두 fitting |
| B3 | $\gamma$ fitting | 5개 모두 fitting |
| B4 | $\gamma_{\rm phys}$ 고정 | 5개 모두 fitting |


![03 model comparison](figures/03_model_comparison.svg)

*세 모델은 같은 5개 correction basis를 사용합니다. Profile을 사용하는지, scale을 고정하는지만 다릅니다.*


### Basis와 coefficient는 어떻게 다른가?

Gaussian 모양을 다섯 개 준비했다고 생각해 봅시다. 각 모양의 중심과 폭은 고정하되, 그 모양을 얼마나 크게 더할지는 계수 $c_j$로 정합니다. 따라서 basis를 고정했다는 말은 coefficient를 고정했다는 뜻이 아닙니다.


![03 basis coefficients](figures/03_basis_coefficients.svg)

*원고는 Gaussian 중심 5개 및 폭을 고정합니다. 각 진폭에 해당하는 correction 계수는 fitting합니다. 실제 경로 적분 응답 그림은 아닙니다.*


원고 Sec. II B의 중심은 38.07, 55.08, 72.09, 89.10, 106.11 nm, 폭 parameter는 17.0 nm입니다. 지금은 다섯 모양과 다섯 자유 계수를 구별하는 것이 중요합니다.

## 3. Identifiability — 모델이 맞더라도 계수를 모를 수 있다

아주 간단한 예로 $y=10\gamma+5c$이고 관측값이 10이라고 합시다.

$(\gamma,c)=(1,0)$과 $(0.5,1)$은 모두 같은 값을 만듭니다. 여러 경로의 예측에서도 두 성분의 모양이 비슷하면 같은 문제가 발생합니다.

### Profile response란 무엇인가?

공통 기준 항을 생략하고 모든 경로의 위상을 벡터로 쓰면

$$
\boldsymbol\phi=\gamma\mathbf F+\mathbf B\mathbf c.
$$

$\mathbf F$에는 각 경로의 profile 적분값이 들어 있고, $\mathbf B$의 다섯 열에는 각각의 correction basis가 경로마다 만드는 응답이 들어 있습니다.

Correction 계수를 고정하고 $\gamma$만 변화시키면

$$
\Delta\boldsymbol\phi=\Delta\gamma\,\mathbf F.
$$

이 변화의 패턴을 profile-scale response라고 합니다.

그런데 correction 계수도 같이 바뀌면

$$
\Delta\boldsymbol\phi=\Delta\gamma\,\mathbf F+\mathbf B\Delta\mathbf c.
$$

두 항이 서로 상쇄하면 최종 예측이 거의 변하지 않습니다.

세 경로에서 $\mathbf F=(2,4,6)^T$, 하나의 correction basis가 $\mathbf b=(1,2,3)^T$라고 합시다.

| $\gamma$ | $c$ | Profile 기여 | Correction 기여 | 최종 예측 |
|---:|---:|---|---|---|
| 1 | 0 | (2,4,6) | (0,0,0) | (2,4,6) |
| 0.5 | 1 | (1,2,3) | (1,2,3) | (2,4,6) |
| 0 | 2 | (0,0,0) | (2,4,6) | (2,4,6) |


![03 tradeoff](figures/03_tradeoff.svg)

*Scale이 줄어들어도 correction이 증가하면 최종 예측이 동일해질 수 있습니다.*


이 경우 관측값을 정확히 알아도 $\gamma$를 유일하게 결정할 수 없습니다. 실제 Paper 1에서는 완전히 비례하는 것은 아니지만 상당히 유사합니다.

### 그러면 projection(투영)은 무엇인가?

다섯 correction 응답을 조합해 만들 수 있는 모든 벡터의 공간을 correction subspace라고 부릅니다.

Profile response $\mathbf F$ 중 이 공간에서 가장 잘 모방할 수 있는 부분 $\mathbf F_\parallel$을 투영으로 구합니다. 남는 부분 $\mathbf F_\perp$는 correction을 아무리 바꾸어도 모방할 수 없습니다.

$$
\mathbf F=\mathbf F_\parallel+\mathbf F_\perp.
$$


![03 projection](figures/03_projection.svg)

*파란색은 scale 변화가 만드는 응답, 주황색은 correction으로 모방할 수 있는 부분, 초록색은 모방할 수 없는 잔여 응답입니다. 실제 잔여 크기는 과장되어 있습니다.*


원고 Sec. IV A의 잔여 norm 비율은 $\|\mathbf F_\perp\|/\|\mathbf F\|=2.4055\%$입니다.

즉, B3처럼 scale과 correction을 모두 적합하면 scale 변화의 대부분을 correction으로 상쇄할 수 있습니다. 이를 weak identifiability(약한 식별 가능성)라고 합니다.

이 수치는 실제 최적화를 여러 번 실행해서 얻은 실패율이 아닙니다. 모델 응답 벡터가 얼마나 겹치는지 계산한 기하학적인 결과입니다.

### 그렇다면 애초에 B3를 안 쓰는 것이 낫지 않나?

실제 scale을 정확히 알고 있다면 고정 scale을 사용하는 B4가 자연스럽습니다. 그러나 물리적으로 계산한 scale이 정확하지 않을 수도 있습니다.

예를 들어 이동 시간을 100 ns라고 생각했는데 실제로는 110 ns라면, 같은 경로에서는 scale도 10% 차이가 납니다. Nominal scale 0.020, 실제 scale 0.022라고 가정해 봅시다.

B4는 0.020을 고정하고 나머지를 correction으로 보완해야 합니다. B3는 0.022도 허용합니다. 하지만 scale과 correction이 서로 상쇄될 수 있으므로 fitting한 scale이 반드시 실제 0.022가 되는 것은 아닙니다. 이 수치는 논문에서 관측한 timing error가 아니라 교육용 예시입니다.

논문에서 B3의 역할은 비교입니다.

- B2 → B3: 실험 frequency profile 정보를 추가하면 도움이 되는가?
- B3 → B4: 동일 profile을 사용하면서 scale을 고정하면 어떤 효과가 있는가?

특히 B4의 static synthetic benchmark에서는 참 데이터를 생성한 profile과 timing을 B4가 그대로 사용합니다. 따라서 B4가 correctly specified by construction이라는 말은 처음부터 scale이 정확하도록 구성한 참조 모델이라는 뜻입니다. 이것만으로 독립적인 실험 timing law 검증이라고 주장할 수 없습니다.

B3의 weak identifiability가 있다고 해서 새 경로 위상 예측이 반드시 실패하는 것도 아닙니다. 바로 다음에 나오는 연구 결과가 이를 보여 줍니다.

## 4. 논문에서 무엇을 한 번의 실험으로 세는가?

논문의 7/24, 22/48 같은 숫자를 이해하려면 먼저 realization이 무엇인지 알아야 합니다.

(1) 공개 profile로 각 경로의 참 위상 $\phi_r^{\rm true}$를 계산합니다. (2) 참 위상으로 Ramsey 확률을 구하고 합성 측정 데이터를 생성합니다. (3) 참값을 알려주지 않고 모델을 적합합니다. (4) 보정에 사용하지 않은 test route의 위상을 예측합니다.

실제 참 확률이 0.75이고 1,000번 측정한다고 해도 반드시 750번 spin-up이 나오는 것은 아닙니다. 734번이나 758번이 나올 수도 있습니다. 같은 물리 조건에서도 관측은 조금씩 다릅니다. 난수로 생성하는 이러한 변동 및 nuisance realization을 포함하여 전체 합성 데이터 세트를 한 개의 사례(realization)로 봅니다.

Random seed는 난수를 만드는 초기값입니다. 48개 seed는 48개의 전체 보정 문제를 생성했다는 뜻입니다. 48개의 전자, 48개의 경로 또는 optimizer 반복 48회를 의미하지 않습니다.

### 무엇을 실패라고 하는가?

보정이 끝난 모델로 네 개 held-out long test route의 위상을 예측합니다. 참 위상이 $\pi-0.01$, 예측 위상이 $-\pi+0.01$이면 단순 뺄셈으로는 거의 2π 차이가 나지만 실제 스핀 방향 차이는 0.02 rad입니다.

따라서 각 경로의 오차를 원 위의 차이로 계산합니다.

$$
e_r=\operatorname{wrap}(\phi_r^{\rm pred}-\phi_r^{\rm true}),
\qquad
{\rm RMSE}_{\rm circ}=\sqrt{\frac{1}{4}\sum_{r=1}^4e_r^2}.
$$

RMSE는 오차 제곱의 평균에 제곱근을 취한 값입니다.

예를 들어 다음은 가상의 두 사례입니다. 단위는 rad이고 마지막 경로에 2π를 더한 예측도 원형 오차에는 반영되지 않습니다.

| Test route | 참 위상 | 좋은 예측 | 좋은 원형 오차 | 나쁜 예측 | 나쁜 원형 오차 |
|---|---:|---:|---:|---:|---:|
| r03 | 10 | 10.10 | 0.10 | 10.10 | 0.10 |
| r06 | 20 | 20.05 | 0.05 | 20.10 | 0.10 |
| r09 | 30 | 30.20 | 0.20 | 30.80 | 0.80 |
| r12 | 40 | $39.90+2\pi$ | -0.10 | $40.20+2\pi$ | 0.20 |

좋은 사례: $\sqrt{(0.1^2+0.05^2+0.2^2+0.1^2)/4}=0.125$ rad.

나쁜 사례: $\sqrt{(0.1^2+0.1^2+0.8^2+0.2^2)/4}\simeq0.418$ rad.

논문에서 사용하는 catastrophic failure의 정의는 다음과 같습니다.

$$
\boxed{{\rm RMSE}_{\rm circ}>0.3\ {\rm rad}.}
$$

따라서 위의 첫 사례는 통과, 두 번째는 실패입니다. 0.3 rad는 약 17.2°입니다. 논문의 평가 기준이지 실제 큐비트가 작동을 멈추는 물리적 임계값은 아닙니다.

48개 사례 중 22개의 RMSE가 이 기준을 넘으면 22/48 failure입니다. 초기화 실패 횟수나 optimizer 실행 오류를 직접 센 것이 아닙니다. 0/48 failure도 RMSE가 모두 0이라는 뜻이나, 원래의 0.05 rad 정밀도 목표를 모두 만족했다는 뜻이 아닙니다.

## 5. 그런데 물리 모델만의 문제가 아니었다

기존 B2/B3/B4의 static benchmark에서 24개의 합성 사례를 평가하자 각각 24/24, 7/24, 0/24가 실패했습니다.

이 결과만 보면 B3가 좋지 않은 모델처럼 보입니다. 그런데 같은 데이터, 같은 모델에서 최적화의 시작점 수를 늘렸더니 B3의 실패가 감소했습니다.


![03 search budget](figures/03_search_budget.svg)

*원고 Table I: B3 실패 수는 3, 6, 10, 14, 20 starts에 각각 7, 7, 4, 3, 0입니다. 분모는 같은 24개 사례입니다.*


### Initialization이란?

좋은 파라미터를 찾기 위해 최적화를 할 때 어디에서 탐색을 시작할지 먼저 정해야 합니다. 이 과정을 초기화(initialization)라고 합니다.


![03 local minima](figures/03_local_minima.svg)

*여러 국소 최솟값이 있는 목적함수에서는 시작점에 따라 다른 해에 도달할 수 있습니다. 실제 논문의 loss landscape가 아닌 개념도입니다.*


Ramsey 관측으로는 회전 횟수를 알 수 없으므로 여러 정수 winding 후보를 만들어 그에 해당하는 초기값으로 최적화를 수행합니다.


![03 pipeline](figures/03_pipeline.svg)

*관측 → wrapped 위상 → winding 후보 → 선형 초기값 → 최종 최적화 → 새로운 경로 예측.*


E0는 응답 공간의 식별 가능성을 분석하는 단계이고 E0.5는 기존 결과에서 탐색 예산의 영향을 확인하는 단계입니다. E0.5에서 weak identifiability 자체는 사라지지 않았지만 최종 예측 실패가 0/24가 되었습니다.

다만 한 사례는 탐색 확대만으로는 해결되지 않았고 validation에서 선택된 regularization 값도 바뀌었습니다. Regularization은 correction 계수가 지나치게 커지지 않도록 하는 설정입니다. 상세한 likelihood와 선택 방법은 심화 단원에서 공부합니다.

핵심은 연속 파라미터를 식별하기 어려운 것과, 좋은 수치 해를 찾아가지 못하는 것이 서로 다른 문제라는 사실입니다.

## 6. Timing constraint — 물리적 제약을 별도로 검사

같은 거리를 서로 다른 속도로 이동하는 long-duration과 short-duration 경로를 사용합시다. 실제 혼합 모델은 9개 long 보정 경로와 그 short 복사본 9개를 사용하고 test는 기존 long 경로 4개입니다.

| 모델 | Scale 처리 | 자유 scale 개수 |
|---|---|---:|
| B3D | $\gamma_L,\gamma_S$를 따로 fitting | 2 |
| B3T | $\gamma_S=r_{\rm nominal}\gamma_L$ | 1 |
| B4 | 단일 family의 $\gamma_{\rm phys}$ 고정 | 0 |


![03 timing models](figures/03_timing_models.svg)

*B3T는 두 scale의 비율을 고정할 뿐, 절대값 자체를 고정하지 않습니다.*


예를 들어 long/short 이동 시간이 100/10 ns이면 알려진 비율은 0.1입니다. nominal scales가 (0.020, 0.002)라고 합시다.

B3T에서는 (0.030, 0.003)도 허용됩니다. 하지만 (0.030, 0.008)은 허용되지 않습니다. B3D는 둘 다 허용합니다. B4는 해당 family의 절대 scale 자체를 고정합니다. 다섯 correction 계수는 모두 자유롭게 fitting합니다.

이렇게 물리적 제약으로 scale 자유도를 하나 줄이면 식별 가능성이 향상될 수 있습니다. 실제 원고의 timing-linked 응답 투영 잔여는 65.6412%입니다. 단, 보정항을 duration에 비례하도록 허용하면 다시 2.4055%가 됩니다. 즉, 이 개선은 모델 구조에 의존합니다. 결과에서 나타난 실패 감소의 원인이 반드시 식별 가능성 개선 자체인지는 따로 확인해야 합니다.

## 7. 기존 초기화의 문제 — 왜 첫 route가 중요한가?

### Family란 무엇인가?

동일한 timing 설정에서 이동 거리가 다른 여러 경로를 하나의 family라고 부릅니다. Long family와 short family가 별도로 있습니다.


![03 families](figures/03_families.svg)

*같은 family 안에는 여러 경로가 있습니다. Long과 short는 각자의 anchor를 사용하며 서로 같은 relative winding class라고 가정하지 않습니다.*


기존 방식은 각 family의 첫 route를 절대 winding의 기준으로 사용했습니다. 이 기준이 candidate target 전체에 영향을 주고, 모든 경로의 후보 위상으로 $\gamma$와 correction 계수의 초기값을 계산합니다. 첫 경로 하나의 위상만으로 $\gamma$를 계산하는 것이 아닙니다.

원고의 첫 long route는 nominal phase가 $\pi-0.0264$ rad로 branch cut에 매우 가까웠습니다.


![03 first route cut](figures/03_first_route_cut.svg)

*원고 첫 long route의 cut 근접성과 이를 설명하는 교육용 수치 예제. 작은 오차가 winding 기준을 바꿀 수 있습니다.*


### 공통 2π offset은 어떻게 생기는가?

교육용으로 $\phi(x)=3.13x$인 세 경로를 생각해 봅시다. 첫 route에 +0.02 rad 관측 오차가 발생했다고 합시다.

| 경로 | 실제 위상 | 참값 근처 후보 | Wrapped phase |
|---|---:|---:|---:|
| 1 | 3.13 | 3.15 | -3.133 |
| 2 | 6.26 | 6.26 | -0.023 |
| 3 | 9.39 | 9.39 | 3.107 |

첫 route의 위상이 π를 넘으면서 대표 위상의 숫자가 바뀌고 참값 근처의 winding은 (1,1,1)이 됩니다.

가령 첫 route winding을 0으로 고정하는 규칙을 사용하고 상대적인 위상 증가 구조를 유지하면 (0,0,0)이 될 수 있습니다. 실제 historical 코드의 정확한 첫 winding 규칙을 재현한 예시는 아닙니다.

| 경로 | 후보 A | 후보 B |
|---|---:|---:|
| 1 | 3.15 | -3.133 |
| 2 | 6.26 | -0.023 |
| 3 | 9.39 | 3.107 |

B는 A보다 모든 값이 2π만큼 작습니다. Ramsey 관측은 동일하지만 이 숫자를 그대로 선형 fitting에 넣으면 초기값이 달라질 수 있습니다.

### 왜 초기값이 달라지는가?

교육용 모델 $\phi(x)=gx$를 절편 없이 적합한다고 합시다.

$$
g^{(0)}=\frac{\sum_r x_rz_r}{\sum_r x_r^2}.
$$

후보 A에서는 $(3.15+2\times6.26+3\times9.39)/14=3.1314$입니다. 후보 B에서는 0.4386입니다.

물리적 측정값은 같은데 최적화 시작점이 전혀 달라졌습니다. 이것이 수치적 취약성입니다.

## 8. Within-family phase differences — 해결 방법

첫 route 대신 대표 위상이 branch cut에서 가장 먼 경로를 anchor로 선택합니다. 예제에서는 route 2가 0에 가까우므로 그 경로를 사용합니다.

| 경로 | 후보 A | 후보 B | A의 상대 위상차 | B의 상대 위상차 |
|---|---:|---:|---:|---:|
| 1 | 3.15 | -3.133 | -3.11 | -3.11 |
| 2 | 6.26 | -0.023 | 0 | 0 |
| 3 | 9.39 | 3.107 | 3.13 | 3.13 |

여기서 위상뿐 아니라 모델의 경로 좌표도 함께 차이를 구합니다.

$$
z_r-z_a\simeq g(x_r-x_a).
$$

그 결과 두 후보 모두 같은 차이 벡터 $(-3.11,0,3.13)$와 좌표 $(-1,0,1)$를 사용합니다.

$$
g^{(0)}=\frac{(-1)(-3.11)+1(3.13)}{(-1)^2+1^2}=3.12.
$$


![03 offset fit](figures/03_offset_fit.svg)

*왼쪽의 절대 fitting에서는 3.1314와 0.4386으로 다르지만, 오른쪽의 위상차 fitting에서는 둘 다 3.12가 됩니다.*


원래 모델이 여러 correction 항까지 포함하더라도 같은 원리를 적용합니다. $\mathbf X_r$가 각 경로의 모델 계수에 대응하는 응답 행, $\boldsymbol\beta$가 fitting할 파라미터 벡터라면 $z_r\simeq\mathbf X_r\boldsymbol\beta$ 대신

$$
z_r-z_a\simeq(\mathbf X_r-\mathbf X_a)\boldsymbol\beta
$$

를 초기화에 사용합니다.

공통 $2\pi m$이 더해졌다면

$$
(z_r+2\pi m)-(z_a+2\pi m)=z_r-z_a.
$$

수학 자체는 당연합니다. 논문의 기여는 실제 기존 초기화가 이 공통 offset에 민감했다는 점을 발견하고 수정한 것입니다.

### Wrapped phase가 같으면 모두 같은 초기값인가?

아닙니다. 다음 세 후보를 보겠습니다.

| 후보 | Unwrapped phase | 첫 경로 기준 위상차 |
|---|---|---|
| A | (1,3,5) | (0,2,4) |
| B | $(1-2\pi,3-2\pi,5-2\pi)$ | (0,2,4) |
| C | $(1,3,5+2\pi)$ | $(0,2,4+2\pi)$ |

세 후보의 wrapped phase는 모두 $(1,3,5-2\pi)$입니다. 그러나 A와 B는 동일한 상대 위상차를 가지고 C는 그렇지 않습니다.


![03 relative classes](figures/03_relative_classes.svg)

*A와 B는 family 전체의 공통 offset만 다릅니다. C는 개별 경로의 상대 winding이 달라 초기화 문제가 다릅니다.*


이를 같은 relative winding class라고 표현합니다. 예를 들어 winding (1,2,3)과 (2,3,4)는 첫 winding을 빼면 모두 (0,1,2)입니다. (1,2,4)는 (0,1,3)으로 다릅니다.

수정된 initializer는 A와 B를 같은 선형 초기화 문제로 처리합니다. C와 같은 개별 경로 차이는 제거하지 않습니다. 따라서 branch search는 여전히 필요합니다.

Long family에서는 long 경로끼리, short family에서는 short 경로끼리 위상차를 계산합니다. 두 family를 서로 빼는 것이 아닙니다.

실제 연구에서는 anchor 선택과 위상차를 사용하는 초기화라는 두 변경을 함께 적용했습니다. 참값은 anchor 선택에 사용하지 않고 관측만 이용합니다. 후보 생성 알고리즘, 탐색 예산, 최종 likelihood와 optimizer는 바꾸지 않았습니다. 두 변경 중 각각의 효과를 따로 분리해 검증한 것은 아닙니다.

## 9. 후보군 평가 — 15/24와 24/24는 실패 횟수가 아니다

합성 연구에서는 참 위상을 알고 있으므로 참 winding도 계산할 수 있습니다. 참 winding이 (1,2,3)인데 알고리즘이 (2,3,4)와 (1,2,4)만 후보로 만들었다고 합시다.

- Exact absolute winding: (1,2,3) 자체가 있는가? 없습니다.
- Relative winding class: (0,1,2)에 해당하는 후보가 있는가? (2,3,4)가 있으므로 있습니다.

이처럼 후보군에 필요한 winding이 들어 있는지를 평가하는 것을 candidate adequacy라고 합니다. 최종 예측에 성공했는지를 평가하는 것과 별개입니다.

원고 E2에서는 24개 합성 사례 중 exact absolute truth winding이 들어 있는 사례가 15/24였습니다. 사전에 정한 적절성 기준은 80%였으므로 62.5%는 미달입니다.

이후 원인을 살펴보니 long family에서 실패한 9개는 첫 route의 absolute anchor 기준과 이미 불일치하여 두-route 후보 단계에서 참 branch가 생성되지 않았습니다. Beam width를 40에서 80으로 늘려도 exact coverage는 개선되지 않았습니다. Short family의 exact coverage는 24/24였습니다.

그런데 long family에서도 공통 offset만 제거하면 상대 winding class는 24/24에 존재했습니다.


![03 e2 adequacy](figures/03_e2_adequacy.svg)

*15/24는 정확한 절대 winding 포함 사례, 24/24는 사후 진단에서 상대 winding class 포함 사례입니다. 최종 예측 실패 횟수가 아닙니다.*


이것은 기존 절대 anchor에 문제의 원인이 있음을 보여 줍니다. 하지만 결과를 본 뒤 더 좋은 기준을 발견했다고 해서 처음의 80% 기준을 바꿔 E2를 성공으로 처리하면 안 됩니다.

그래서 별도로 새로운 기준을 정하고 새로운 seed를 사용해 E3 이후를 진행했습니다.

후보군과 실제 최적화에서 사용하는 시작점 수도 구별해야 합니다. 각 long/short family 후보군은 beam width 40을 사용하며, 두 family의 후보를 조합하면 최대 1600쌍입니다. Three-pair search는 각 family의 후보 순위 (0,0), (1,0), (0,1) 세 쌍을 사용하는 제한적 탐색입니다. 후보군에 필요한 상대 구조가 있어도 이 제한 안에 선택되지 않거나 최종 fitting이 잘 되지 않을 수 있습니다.

## 10. 실제 연구 결과 — 각 분수의 뜻

### E2: 최초 검증

| 비교 | 최종 예측 실패 |
|---|---|
| B3D vs B3T, full pool | 1/24 vs 1/24 |
| B3D vs B3T, three-pair | 7/24 vs 2/24 |

위 두 행의 분자는 최종 RMSE가 0.3 rad를 초과한 합성 사례의 수입니다. 한편 exact absolute winding adequacy 15/24의 분자는 후보군에 참 winding이 들어 있는 사례 수입니다. 서로 다른 수치입니다. E2는 후보군 사전 기준에 미달했으므로 확인적 해석을 유보했습니다.

### E3: Timing constraint가 도움이 되는가?

새로운 48개 합성 사례에서 기존 initializer로 두 모델을 비교합니다. Three-pair search에서 B3D는 18/48, B3T는 7/48이 최종 예측에 실패했습니다.

두 모델은 같은 48개 관측을 사용하므로 각 seed에서 결과를 짝지어 비교합니다. 원고의 실제 paired 결과를 풀어 쓰면 다음과 같습니다.

| | B3T 통과 | B3T 실패 |
|---|---:|---:|
| B3D 통과 | 29 | 1 |
| B3D 실패 | 12 | 6 |

즉, B3D에서 실패했으나 B3T에서 통과한 사례가 12개, 반대로 바뀐 사례가 1개입니다. 18−7=11은 실패 수의 순감소이며, 실제로 구제된 사례는 12개입니다.

Full-pool search에서는 둘 다 0/48 failure였습니다. 이는 두 모델이 완전히 같다는 증거가 아니라, 큰 실패 기준을 넘은 사례가 없었다는 뜻입니다.

### E4: 동일한 B3D에서 초기화만 바꾸면?

E3과 다른 48개 seed를 사용합니다. 각 seed에서 동일 B3D 모델을 기존 initializer와 수정 initializer로 각각 적합합니다.

| Seed | 기존 초기화 RMSE | 수정 초기화 RMSE | 결과 |
|---|---:|---:|---|
| 1 | 0.43 | 0.12 | 실패 → 통과 |
| 2 | 0.11 | 0.10 | 통과 → 통과 |
| 3 | 1.34 | 0.09 | 실패 → 통과 |
| … | … | … | … |

이 표의 개별 RMSE는 교육용 예시입니다. 실제 per-seed 수치가 아닙니다.

원고에서 보고한 실제 합계는 기존 22/48 failure, 수정 0/48 failure입니다. 동일한 48개 사례에서 모델과 관측, 후보군, 최종 optimizer를 유지하고 초기화만 바꾸어 22개 실패를 제거했습니다.

### E5: Profile에 오차가 있어도 효과가 유지되는가?

또 다른 48개 사례에서 데이터를 생성하는 profile과 fitter가 사용하는 profile 사이에 사전에 정한 0.4416 MHz RMS mismatch를 적용합니다. 실제 장치에서 동일한 cosine 모양의 오차가 발생한다고 주장하는 것은 아닙니다.

B3D의 기존 초기화 실패는 18/48, 수정 초기화 실패는 2/48이었습니다. B3T는 9/48에서 4/48로 감소했습니다.


![03 experiment results](figures/03_experiment_results.svg)

*E3의 timing 제약 비교와 E4/E5의 초기화 변경 비교. 각 막대는 최종 RMSE 기준을 넘은 사례 수입니다. E3–E5는 별도의 seed 집합입니다.*


E5에서 relative winding class가 후보군에 포함된 사례는 44/48이었습니다. 수정 B3D의 남은 실패 2개는 나머지 4개에서 발생했습니다.


![03 e5 coverage](figures/03_e5_coverage.svg)

*44개에는 필요한 상대 구조가 있었고, 4개에는 없었습니다. 수정 initializer는 후보군 자체를 바꾸지 않습니다.*


E3에서는 relative-class를 평가 기준으로 사용하지만 기존 초기화를 유지합니다. 실제 위상차 기반 초기화는 E4부터 적용합니다. E4/E5가 새 후보를 생성하는 알고리즘으로 바뀐 것은 아닙니다.

후보군에 필요한 class가 없으면 언제나 최종 실패한다는 뜻도 아닙니다. E4에서는 relative-class가 없던 두 사례도 수정 B3D에서 통과했습니다. 반대로 class가 있어도 최적화 실패는 가능할 수 있습니다.

### 12/24는 무엇인가? — 별도의 큰 오차 테스트

원고 Sec. IV H의 12/24는 high-wrap control의 최종 예측 실패 수입니다. 매우 큰 주파수 profile mismatch를 의도적으로 주고 24개 사례를 평가한 결과입니다.

| 조건 | Profile mismatch (RMS) |
|---|---:|
| E5 | 0.4416 MHz |
| High-wrap control | 25.4 MHz |

High-wrap control은 E5보다 약 58배 큰 주파수 오차로, 최대 raw phase displacement가 2.441 wraps였습니다. 이때 12/24의 최종 circular RMSE가 0.3 rad를 초과했습니다.

이것은 자연적인 실험 mismatch를 측정한 결과가 아니라 모델 한계를 이해하기 위한 극단적 스트레스입니다. 주된 초기화 검증인 E2–E5와 구별합니다. Appendix B의 1 rad 선은 사후 시각화를 위한 것이고, 여기서 세는 0.3 rad failure와 구별합니다.

### 한눈에 구별하기

| 논문에서 보는 수치 | 분자 | 분모 |
|---|---|---|
| B3 7/24 | 최종 test RMSE > 0.3 rad | 기존 24개 합성 사례 |
| E2 15/24 | exact absolute winding이 후보군에 있음 | E2의 24개 사례 |
| E2 long 24/24 | relative winding class가 후보군에 있음 (사후 진단) | 동일한 E2 사례 |
| E3 18/48 vs 7/48 | 최종 예측 실패 | E3의 48개 사례 |
| E4 22/48 → 0/48 | 최종 예측 실패 | E4의 48개 사례 |
| E5 18/48 → 2/48 | 최종 예측 실패 | E5의 48개 사례 |
| E5 44/48 | relative class가 후보군에 있음 | E5의 48개 사례 |
| High-wrap 12/24 | 최종 예측 실패 | 별도의 24개 사례 |

주의: 역사적 B2 static의 24/24는 최종 예측 실패 수입니다. E2 long의 24/24는 후보군 포함 사례 수입니다. 숫자가 같아도 의미는 반대일 수 있습니다.

## 11. Paper 1의 최종 결론

처음에는 물리적 timing constraint를 사용하면 예측이 좋아질 것이라고 생각했습니다. 실제 기존 초기화에서 그런 효과가 관찰되었습니다.

그러나 확인 과정에서 첫 route의 branch cut 근접성 및 absolute winding 기준에 대한 초기화의 취약성을 발견했습니다. 그 기준에 불변인 방식으로 초기화만 수정하자, 물리적 timing constraint가 없는 B3D도 해당 nominal benchmark에서 실패가 사라졌습니다. 제한된 profile mismatch에서도 큰 개선이 유지되었습니다.

따라서 물리적 제약의 성능 향상을 곧바로 물리적 식별 가능성의 개선 때문이라고 해석하면 안 됩니다. Weak identifiability는 여전히 존재합니다. 초기화 수정이 모든 최적해를 찾거나 모든 장치에서 더 좋은 성능을 보장하는 것도 아닙니다. 이 연구는 하나의 route geometry와 readout 조건, 합성 데이터 및 실행된 mismatch 범위 안에서 수치적 원인을 확인한 것입니다.


## 연습문제와 해설

1. B2/B3/B4의 scale과 correction 차이는? — B2에는 profile scale 항이 없고 B3는 적합하며 B4는 고정한다. correction 계수는 모두 적합한다. B4의 generating profile과 timing이 맞게 설정되었다는 것은 독립 실험 검증이 아니다.
2. scale response와 correction response가 거의 평행이면? — 약한 연속 파라미터 식별 가능성이다. 후보 pool의 discrete winding coverage와 구별한다.
3. A=(1,3,5), B=A−2π(1,1,1), C=(1,3,5+2π)의 anchor-relative target은? — A/B=(0,2,4), C=(0,2,4+2π). wrapped 관측은 같지만 A/B만 동일한 선형 초기화 문제를 구성한다. Long/short family는 별도 anchor를 사용한다.
4. 사전 등록 adequacy gate가 실패했을 때 사후 기준으로 성공을 선언할 수 있는가? — 아니다. 사후 진단은 별도 검증 설계의 근거로 활용한다.
5. Timing constraint와 초기화 효과를 어떻게 구분하는가? — 동일한 likelihood와 후보 탐색 조건에서 초기화만 바꾸는 대조군이 필요하다. 특정 benchmark의 개선을 모든 장치나 모델의 일반적 우월성으로 해석하지 않는다.

심화: [B-4](../B4_identifiability.md) · [B-5](../B5_beam_search.md) · [B-6](../B6_likelihood_optimization.md) · [B-7](../B7_results_limitations.md).

