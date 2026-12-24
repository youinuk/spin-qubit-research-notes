# Paper 1 교육용 계산과 그림 재현

기존 B-1–B-7의 수치 예제를 단원별 Python 스크립트로 실행할 수 있다. [검증 기록](VERIFICATION.md), [35개 원본 그림과 코드 출처표](provenance.csv), [테스트](tests/), [R8 소스 대조](sources/R8_COMPARISON.md)를 함께 본다.

## 실행

[requirements.txt](requirements.txt)에는 계산과 그림 생성에 직접 쓰는 NumPy, SciPy, Matplotlib 세 패키지의 버전만 고정했다. 패키지 메타데이터상 공통 지원 범위는 Python 3.10–3.13이며, 실제 실행 검증에는 Python 3.10.20을 사용했다. 아래 명령은 이 `code/` 디렉터리에서 실행한다.

```text
python -m pip install -r requirements.txt
python B1_larmor_phase.py
python B5_beam_search.py --extended
python B6_likelihood_optimization.py --extended
python generate_figures.py
python -m unittest discover -s tests -v
```

| 단원 | 스크립트 | 기본 실행에서 확인하는 내용 |
| --- | --- | --- |
| [B-1](../B1_larmor_phase.md) | [B1_larmor_phase.py](B1_larmor_phase.py) | 편도 공간 적분과 왕복 위상 및 이동 시간 |
| [B-2](../B2_ramsey_measurement.md) | [B2_ramsey_measurement.py](B2_ramsey_measurement.py) | `phi - alpha` 규약의 count, quadrature 및 scalar fit |
| [B-3](../B3_phase_wrapping.md) | [B3_phase_wrapping.py](B3_phase_wrapping.py) | `[-pi, pi)` wrapping, winding 및 family 차분 |
| [B-4](../B4_identifiability.md) | [B4_identifiability.py](B4_identifiability.py) | projection residual, SVD 및 condition number |
| [B-5](../B5_beam_search.md) | [B5_beam_search.py](B5_beam_search.py) | 절대 target 적합과 family 차분 초기화 |
| [B-6](../B6_likelihood_optimization.md) | [B6_likelihood_optimization.py](B6_likelihood_optimization.py) | `theta + alpha` 규약의 두 경로 count NLL 및 네 시작점 |
| [B-7](../B7_results_limitations.md) | [B7_results_statistics.py](B7_results_statistics.py) | 보고된 discordant counts의 exact McNemar p-value |

B-5의 `--extended`는 B-5.3의 가상 endpoint와 대표 위상을 받아 폭 2 beam의 단계별 후보와 점수를 출력한다. 첫 winding을 0으로 놓고 본문에 설명된 단조성 허용치와 기울기 비용을 계산한다. 확장 가능한 후보가 없는 단계는 빈 결과로 드러낸다. 기본 실행의 선형 예제와 확장 실행의 beam 예제가 사용하는 입력은 서로 다르다.

B-6의 `--extended`는 고정된 합성 설계에서 expected count를 반올림한 뒤, `+alpha` 규약으로 두 family의 대표 위상을 추정한다. B-5 beam을 각 family에 적용하고, 절단선에서 먼 anchor의 행으로 설계와 target을 함께 차분한다. 네 후보 조합별 시작점을 만든 뒤 원래 count likelihood에 보정 계수 ridge를 더해 L-BFGS-B로 적합한다. 공유 scale 한 개, 보정 계수 한 개, 고정 `lambda=5`를 사용한다. 실제 fit과 달라지는 축, 범위와 검증 규칙은 [R8 대조](sources/R8_COMPARISON.md)에 기재했다.

## 그림과 검증 수준

`generate_figures.py`는 [outputs/figures/](outputs/figures/)에 25개 SVG를 직접 계산해 쓴다. 생성 SVG와 [검증 JSON](outputs/verification.json)을 저장소에서 추적하므로 독자가 수치 출력과 그림 해시를 바로 대조할 수 있다. `--output-dir`로 별도 검증 디렉터리를 지정할 수 있다. 35개의 기존 SVG는 [../figures/](../figures/)에 있으며, 각 원본의 Git blob과 SHA-256을 출처표에서 확인할 수 있다.

| 원본 분류 | 개수 | 처리 |
| --- | ---: | --- |
| 정적 개념도 | 16 | 10개는 기존 그림을 소스로 유지. 6개는 같은 주제를 새 정량 예제로 보여 준다. |
| 수식 기반 정량 그림 | 9 | 명시된 각도, 수식 또는 frozen 설정으로 다시 계산했다. |
| 교육용 수치 계산 그림 | 5 | 기존 합성 입력과 예제 계산으로 다시 그렸다. |
| 논문 보고값 시각화 | 5 | 노트에 전사된 보고값을 그리거나 그 값에서 산술량을 계산했다. |

`recovered_snippet`은 기존 Markdown 예제에서 가져온 계산을, `reconstructed`는 확인된 수식·수치·보고값으로 그린 새 출력을, `new_educational`은 별도 교육용 예제를 뜻한다. 정적 그림을 그대로 참조하는 행은 `asset_only`다. 이 표의 `reported_arithmetic`·`reported_values_only`는 보고값을 입력으로 사용한 검산·시각화이며 연구 benchmark 실행 여부는 [검증 기록](VERIFICATION.md)에서 확인한다.

후속 단원도 **노트의 최소 예제 → 코드와 의미 있는 테스트 → 그림별 입력·출처·검증 수준 → 기준 커밋과 해시** 순서로 추적할 수 있다. 기존 복구 조사 기록은 별도 비공개 자료로 보존한다.
