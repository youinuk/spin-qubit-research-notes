# A-1. 연구 배경과 핵심 과학 문제

**선행 지식 / Prerequisites:** 기본 2준위 양자역학 또는 A-2와 병행

**핵심 결론 / Takeaway:** 세 연구가 수치 초기화·물리 모델·관측 비유일성이라는 서로 다른 문제를 다룬다는 점을 구분한다.

**핵심 질문:** 세 연구 문제는 양자정보 전달의 어느 부분을 다루는가?

## A-1.1. 연구의 출발점 — 왜 spin shuttling인가?

반도체 spin qubit은 전자의 스핀 상태를 이용하여 양자정보를 저장한다. 많은 qubit을 집적하면 멀리 떨어진 qubit 사이의 연결이 문제가 된다. 이를 해결하는 방법 중 하나가 **electron shuttling**, 즉 양자정보를 담고 있는 전자를 물리적으로 이동시키는 것이다.

![고정 양자점 사이의 이동과 conveyor mode의 이동 퍼텐셜](figures/A1-01_shuttling.svg)

*그림 A1-1. 고정된 양자점 사이를 옮기는 방식과 이동하는 구속 퍼텐셜을 이용하는 방식의 개념도. 실선과 점선의 퍼텐셜은 서로 다른 시각을 예시한다. 실제 소자 치수나 실험 파형을 나타내는 것은 아니다.*

중요한 것은 단순히 전자를 목적지까지 보내는 것이 아니라, 전자가 가지고 있던 양자정보를 보존하면서 이동시키는 것이다.

초기 스핀 상태가

$$
|\psi_i\rangle=\alpha|\uparrow\rangle+\beta|\downarrow\rangle,
\qquad |\alpha|^2+|\beta|^2=1
$$

이라고 하자. 전자 이동에는 성공했지만 상대 위상이 예상하지 못한 값만큼 변했다면, 공통 위상을 제외한 예시 상태는

$$
|\psi_f\rangle=\alpha|\uparrow\rangle+\beta e^{i\delta\phi}|\downarrow\rangle
$$

가 된다. 스핀의 두 성분 사이에 상대 위상 오차가 생겼으므로 일반적인 중첩 상태의 양자정보에는 오류가 생긴다. 예측 가능한 일정한 위상은 보정할 수 있다. 문제는 예측하기 어렵거나 제어되지 않는 변화다. 셔틀링 오류에는 위상 오류 외에 spin flip, valley excitation 등도 있을 수 있다.

이것이 세 연구의 공통적인 물리적 배경이다.

## A-1.2. 세 논문은 전체 문제의 어느 부분을 다루는가?

![세 연구의 개념적 연결](figures/A1-02_research_map.svg)

*그림 A1-2. 세 연구를 하나의 물리적 문제로 연결한 개념도. 세 논문의 코드를 실제로 직렬 연결하여 실행했다는 뜻은 아니다. 연구 번호, 수행 시간순서와도 별개다.*

측정을 통해 필요한 물리량을 알아내고, 적절한 물리 모델로 동역학을 예측하고, 예측 결과를 실제 제어와 보정에 연결하는 과정에서는 각각 다른 문제가 발생한다.

- **Paper 3 — 측정과 역추론:** 측정 정보로부터 필요한 물리량을 얼마나 신뢰성 있게 복원할 수 있는가?
- **Paper 2 — 물리 모델:** 주어진 모델의 가정에 따라 계산 결과가 얼마나 달라지는가? 그 모델의 물리적 근거는 충분한가?
- **Paper 1 — 보정과 수치 알고리즘:** 주어진 관측과 모델에서 적절한 해를 수치적으로 찾고 위상을 예측할 수 있는가?

세 연구가 실제로 하나의 통합 실험 또는 통합 시뮬레이션을 구성한 것은 아니다. 연구 방향의 공통성을 보여주는 교육용 구조다.

## A-1.3. Paper 1 — 수치적 문제를 물리적 문제로 오인할 수 있다

**원고:** *Branch-cut-sensitive initialization in wrapped micromagnet transport-phase calibration*

전자 스핀이 공간적으로 변하는 자기장을 지나가면 위치에 따라 Larmor 주파수가 달라질 수 있다. 단순한 Zeeman 모형에서, 양의 에너지 간격을 사용하면

$$
f_L(x)=\frac{|g|\mu_B|\mathbf B(x)|}{h}.
$$

고정된 스핀 양자화축 등의 근사에서 이동 중 누적되는 동역학적 상대 위상의 한 규약은

$$
\phi=2\pi\int_0^T f_L(x(t))\,dt.
$$

여기서 $x(t)$는 전자 위치, $T$는 이동 시간, $f_L$은 Hz 단위의 주파수이다. 실제 회전축이 위치에 따라 변하면 이 스칼라 위상식만으로 전체 스핀 시간 진화를 복원할 수 없다. Paper 1에서 사용하는 기준 위상과 경로 적분의 정확한 정의는 B-1에서 확인한다.

Ramsey 실험으로 위상을 측정할 때는 주기적 신호를 관측한다. 설명용 측정 모형의 예는

$$
P(\phi)=a+b\cos(\phi+\theta),
$$

여기서 $a$는 중심값, $b$는 진폭, $\theta$는 분석 펄스의 위상이다. 따라서 모든 정수 $k$에 대해

$$
P(\phi)=P(\phi+2\pi k).
$$

![Ramsey 신호의 주기성](figures/A1-03_ramsey.svg)

*그림 A1-3. 주기적 Ramsey 관측에서 위상 $\pi/2$와 $5\pi/2$가 동일한 측정 확률을 만드는 예. $a=0.5$, $b=0.4$, $\theta=0$을 임의로 사용한 설명용 그래프이며, 원고의 실제 측정값이 아니다.*

이렇게 관측 가능한 위상만으로는 절대 감김 수(정수 $k$)를 결정할 수 없다. Paper 1은 이러한 모호성이 연속 파라미터 추정 및 유한한 후보 검색과 만나는 과정에서 발생하는 수치적 실패를 다룬다.

초기 연구에서는 물리적인 timing constraint가 실패 감소에 도움이 되었다. 그러나 후속 분석에서 기존 초기화 방식의 취약점을 발견했다. 원고의 Fig. 1(b)는 첫 경로의 위상이 $\pm\pi$ 절단선 가까이에 있어 작은 잡음이 정수 라벨을 바꿀 수 있음을 설명한다. 기준점을 관측값으로 선택하고 같은 경로 집합 안에서 위상 차이를 사용하는 초기화로 이 문제를 줄였다.

**핵심 결론:** 물리적 제약을 추가해 계산 결과가 개선되었다고 해서 반드시 물리량의 식별 가능성이 개선된 것은 아니다. 제약이 수치 알고리즘의 취약점을 보완했을 수도 있다. 두 원인을 구별하는 것이 이 연구의 핵심이다.

**실험과 시뮬레이션의 구별:** 처리된 65점 Larmor 주파수 프로파일 및 Ramsey 판독 관련 파라미터는 공개 실험 자료를 사용한다. 그러나 각 경로의 Ramsey 관측값은 합성 데이터이다. 새 소자에서 실제 보정 실험을 수행했다는 뜻은 아니다.

*근거: `pra_r7.pdf`, 초록(p. 1), Fig. 1(p. 2), Sec. II–III(pp. 2–4), Sec. IV–V(pp. 5–10). 수식은 개념 설명용이며, 실제 코드·경로별 수치의 대조는 Part B에서 진행한다.*

## A-1.4. Paper 2 — 계산이 정확해도 물리 모델이 타당한 것은 아니다

**원고:** *Model-form versus finite-sampling uncertainty in micromagnet-assisted spin–valley shuttling: a periodic-reference sensitivity atlas*

실리콘에서는 스핀뿐 아니라 valley라는 추가 자유도를 고려해야 한다. 스핀 2준위와 valley 2준위를 결합한 저에너지 모델은 총 네 개의 상태를 다룬다.

$$
\{|\downarrow,g\rangle,\ |\uparrow,g\rangle,
\ |\downarrow,e\rangle,\ |\uparrow,e\rangle\}.
$$

여기서 $g,e$는 각각 바닥 및 들뜬 valley 고유상태를 나타낸다. 이 표기는 교육용 에너지 고유기저의 예시이지, 기존 r32의 고정 diabatic 기저 순서를 그대로 나타내는 것은 아니다.

![스핀–밸리 4준위의 에너지 준위](figures/A1-04_four_levels.svg)

*그림 A1-4. 결합을 넣기 전의 스핀–밸리 에너지 준위 개념도. 같은 valley 안의 두 스핀 준위 간격은 $E_Z$이고, 같은 스핀의 두 valley 준위 간격은 $E_{\mathrm{VS}}$이다(같은 Zeeman splitting을 가정). $E_Z\simeq E_{\mathrm{VS}}$이고 두 가운데 상태를 잇는 결합 행렬원소가 0이 아닐 때 혼합이 가능하다. 실제 소자의 준위 계산 결과가 아니다.*

문제는 이 네 상태가 어떤 물리적 상호작용에 의해 결합하는가이다.

기존 연구에서는 공통된 현상론적 4준위 응답 Hamiltonian 안에서 네 가지 진단적 coupling profile을 설정하고 결과의 민감도를 비교했다. 네 profile은 동일한 연산자 구조에 곱해지는 서로 다른 공간 함수였다. 주기적인 micromagnet 배열 역시 실제 검증된 소자 구조가 아니라 비교용 기준 geometry였다.

그러나 실제 valley splitting과 spin–valley coupling의 물리적 기원이 모델 구성 과정에서 충분히 정당화되는지는 별도의 검증 문제이다. 논문에서 가정을 명시했다고 해서 가정의 물리적 대표성이 증명되는 것은 아니다.

| 구분 | 확인하려는 내용 |
|---|---|
| 수치적 검증 (numerical verification) | 주어진 Hamiltonian과 계산 정의를 코드가 올바르게 구현했는가? |
| 물리적 검증 (physical validation) | 해당 Hamiltonian이 실제 물리적 시스템을 적절히 설명하는가? |

기존 연구의 재현성·수치 검증은 첫 번째 문제에 해당한다. 두 번째 문제까지 해결해 주지는 않는다. 기존 결과는 해당 현상론적 모델 안에서의 비교로 이해해야 한다.

이후 Part C에서는 표준 복소 intervalley coupling, valley phase, 비단열 전이, spin–valley matrix element를 먼저 학습한다. 그 후 기존 모델의 물리적 한계와 개선 방향을 정리한다. 기존 식을 다시 유도하여 정당화하는 것이 학습의 목적이 아니다.


## A-1.5. Paper 3 — 측정값을 알아도 물리적 상태를 유일하게 알 수 없는 경우가 있다

**원고:** *Recovering valley landscapes for coherent silicon shuttling by multimodal inference*

표준 valley-only 2준위 모형에서는 복소 intervalley coupling을 사용한다.

$$
\Delta(x)=r(x)e^{i\phi_v(x)}, \qquad r(x)=|\Delta(x)|.
$$

물리적 valley splitting은 이 모형에서

$$
E_{\mathrm{VS}}(x)=2r(x).
$$

Paper 3에서 다루는 선도차수 g-factor 관측 모형은

$$
g=g_0-g_\tau\cos\phi_v\sin 2\theta_B.
$$

이때 다른 계수와 자기장 방향이 주어지고 위상에 대한 감도가 0이 아니라고 하면, 관측에서 $\cos\phi_v$에 대한 정보를 얻을 수 있다. 문제는

$$
\cos\phi_v=\cos(-\phi_v)
$$

라는 점이다. 즉 같은 크기 $r$와 같은 실수부 $r\cos\phi_v$에 대하여 허수부의 두 부호가 모두 가능하다.

$$
\operatorname{Im}\Delta=\pm\sqrt{r^2-(r\cos\phi_v)^2}.
$$

![복소 intervalley coupling의 국소 반사 모호성](figures/A1-05_complex_reflection.svg)

*그림 A1-5. 복소평면에서 $\Delta$와 $\Delta^*$는 동일한 크기와 실수부, 반대 허수부를 갖는다. 해당 선도차수 측정 모형은 두 경우를 구별할 수 없다. 그림은 임의의 위상으로 만든 개념도이다.*

여러 위치에서 이러한 선택지가 발생하면 많은 가능한 valley landscape가 만들어진다. 이것이 Paper 3의 **역문제(inverse problem)**이다.

그러나 가능한 모든 landscape가 똑같이 타당하다는 뜻은 아니다. 공간적 상관관계와 관측 모형을 사용하면 어떤 후보 해가 더 지지되는지 판단할 수 있다. 또한 전체 복소켤레 변환처럼 이 연구의 valley-only 동역학에서 같은 결과를 만드는 전역 변환과, 실제 동역학을 바꿀 수 있는 국소 반사를 구별해야 한다.

Paper 3의 핵심은 단일한 복원 결과만 사용하는 대신 여러 해의 후보를 탐색하고, 근사 사후분포를 통해 최종 valley excitation probability $Q_v$까지 불확실성을 전달하는 것이다.

실험에서 얻은 복원 자료에 대한 deterministic replay와, 정답을 알고 있는 모의 데이터에서의 검증은 구별해야 한다. 시뮬레이션의 우수한 복원율이나 좁은 구간을 실제 소자에서 검증된 오차 범위라고 주장할 수 없다. 특히 관측 잡음과 magnitude channel의 가능도·공분산을 실제로 규명해야 실험에 적용할 수 있다.

*근거: `Recovering_valley_landscapes_for_coherent_silicon_shuttling_by_multimodal_inference.pdf` (2026-11-22), 초록(p. 1), Fig. 1(p. 2), Sec. II.A 및 Fig. 2(pp. 3–4), Sec. II.F–G(pp. 5–8), Sec. V(pp. 8–10). 세부 물리 및 구현은 Part D에서 설명한다.*

## A-1.6. 세 연구의 공통 교훈

| 구분 | Paper 1 | Paper 2 | Paper 3 |
|---|---|---|---|
| 핵심 대상 | 수치 알고리즘 | 물리 모델 | 측정과 역추론 |
| 핵심 문제 | 초기화의 절단선 민감도 | 물리적 근거가 충분하지 않은 가정 | 불완전한 관측과 복원 실패 |
| 중요한 질문 | 계산 방법이 신뢰할 만한가? | 물리 모델이 신뢰할 만한가? | 입력 물리량을 신뢰할 수 있는가? |
| 실험과 연결 | 이동 위상 보정 | 결합항의 물리적 규명 | 물리량 측정 및 복원 |




## A-1.7. 연습문제와 해설

1. 전하 전달 성공과 양자정보 보존은 왜 다른가? — 스핀의 상대 위상 및 관련 자유도의 동역학을 고려해야 한다.
2. 주기적 Ramsey 관측에서 winding ambiguity는 왜 생기는가? — 위상에 $2\pi$ 정수배를 더해도 관측 확률이 같다. 다른 경로의 예측은 달라질 수 있다.
3. 수치 검증과 물리 모델 검증은 어떻게 다른가? — 정해진 모형을 정확히 풀었다는 사실이 모형의 미시적 타당성을 보장하지 않는다.
4. Valley splitting과 cosine 관측은 무엇을 결정하지 못하는가? — 복소 결합 허수부의 부호와 공간적 branch 선택.

### 참고 자료

- [표준 Si spin-qubit 이론 노트](https://github.com/youinuk/si-spin-qubit-notes)
- [Spin–valley model and release](https://github.com/youinuk/spin-valley_model)
- [이동 위상 보정](../transport-phase/B1_larmor_phase.md) · [복소 valley coupling](../valley-inference/D1_complex_valley_coupling.md)

그림은 개념 설명용이다. 원고 및 연구 결과에 특화된 문장과 그림은 공개 전 출처 및 공개 권한 확인이 필요하다.
