# Paper 1 검증 기록

2026-12-24 KST. GitHub main의 `ba4c231d3b387919cc3b82eb91af324dc8a40e2e`에서 로컬 브랜치 `deep-study-paper1-reproducibility`를 만들었다. Python 3.10.20, NumPy 2.2.5, SciPy 1.15.3, Matplotlib 3.10.9로 검증했다. 출력 전문과 그림별 SHA-256은 [outputs/verification.json](outputs/verification.json)에 있다.

## 계산과 테스트

기준 커밋의 B-1–B-7 Markdown에서 기존 독립 실행형 Python 예제를 하나씩 실행했다. 같은 환경에서 새 스크립트 7개의 기본 **stdout이 모두 일치**했다. B-5와 B-6의 확장 예제도 각각 실행했다. 계산 테스트 20개와 그림 출처·출력 테스트 3개가 통과했다.

| 단원 | 기존 예제 재실행 | 추가 검증 |
| --- | --- | --- |
| B-1 | scale 0.015514037795505151 rad/(MHz nm), 위상 27.925268031909273 rad, 왕복 74.07407407407408 ns | 일정한 주파수에서 해석적 왕복 적분과 비교 |
| B-2 | counts `[744, 751, 256, 249]`, 사분면 위상 0.799538634987202 rad, fit 0.7995405618126729 rad | `-alpha` 규약과 2π 주기성. 노트에 기록된 당시 fit과 차이는 약 4.6×10⁻¹⁵ rad |
| B-3 | winding `[1, 1, 2]`, 상대 winding `[0, 0, 1]`, anchor index 1 | `[-pi, pi)` 경계, winding 재조합, 공통 offset을 가한 anchor-relative winding |
| B-4 | condition number 40.024984, 2.794682, 40.024984 | 직교 residual, 동일한 SVD 결과, zero column과 rank deficiency |
| B-5 | 원래 차분 LS `[1, 0.5]`가 두 family offset에도 유지 | 폭 2의 최종 score 7.16699997×10⁻⁶, 0.394791343. 넓은 beam의 모든 feasible 경로·점수를 별도 완전탐색과 대조 |
| B-6 | 시작점 0.3, 4, 7, 10에서 각각 약 0.799556, 12, 12, 7.938873 | `+alpha` likelihood 주기성, correction에만 걸리는 ridge, 경계 해와 초기값 의존성. 새 예제의 최소 penalized NLL을 찾은 후보는 `(0, 0)`, fit은 약 `[0.80148, 0.28103]` |
| B-7 | 기존 discordant counts에서 exact p-value 7개 일치 | E3의 전체 분모 48과 discordant 분모 13 구별, 이항계수 합 독립 검산, 원형 RMSE |

## 그림

[출처표](provenance.csv)에서 35개 원본을 전수 분류했다. [outputs/figures/](outputs/figures/)에 **25개 SVG**를 생성했다. 기존 수식·예제·보고값을 다시 그린 `reconstructed`가 17개, 같은 주제를 새 수치 예제로 보완한 `new_educational`이 8개다. 나머지 정적 개념도 10개는 원본을 직접 참조한다.

- 25개 출력의 XML 파싱을 확인하고, 별도 작업 폴더에 재생성한 바이트와 SHA-256이 모두 일치함을 확인했다. Matplotlib 렌더링으로 전체 그림도 육안 점검했다. 생성 SVG의 줄바꿈을 LF로 지정해 checkout의 줄바꿈 설정이 이 해시를 바꾸지 않도록 했다.
- 새 그림은 원본 SVG와 모두 바이트가 다르다. 각 쌍의 수식·데이터·표현 차이는 출처표의 `comparison` 열에 기재했다. 예를 들어 B1-04는 공간 경로 개념도를 합성 프로파일의 시간 적분으로 보완하고, B7-07은 보고된 층별 분자와 분모를 비율로 표시한다.
- 기존 `B1-02_bloch.svg`의 중복 XML 속성은 기준 커밋에도 있다. 35개 원본을 모두 그대로 보존했고, 새 적도 투영 그림은 XML 파싱을 통과했다.

## 연구 근거와 확인 범위

[R8 대조](sources/R8_COMPARISON.md)의 소스·설정 8개가 기존 B-5/B-6 인용의 Git blob ID와 일치했다. 초기 계산 노트북에서는 B-1 기준 거리·시간과 B-3/B-5 공통 offset 차분의 연결을 확인했다. E3 McNemar 검산, E0.5 failure count, E4/E5 층별 표시에는 B-7의 보고값을 사용했다. 원고 보고값을 seed별 연구 결과에서 다시 생성하거나 frozen benchmark를 재실행한 항목은 없다. 최초 대화의 raw Python tool 입력과 정적 SVG 생성기도 미확인 상태다.

## 원본 보존 (이전 검증 기록)

B-1–B-7 본문 7개는 기준 Git blob과 대조했다. Windows checkout의 줄바꿈을 고려해 비교했으며, 기존 그림 35개는 기준 blob과 로컬 파일의 바이트 및 SHA-256이 모두 같다. 기존 파일의 diff는 [Part B README](../../README.md)에 실행 자료 링크를 추가한 변경만 포함한다. 연구 저장소, frozen ZIP과 학습 진도 문서에는 변경이 없다.

다음 명령은 이전 저장소 구조의 검증 기록이며 현재 경로에서는 그대로 실행하지 않는다.

```text
git diff --check
git diff ba4c231 -- deep-study/paper1/README.md
git diff --exit-code ba4c231 -- "deep-study/paper1/B*.md" deep-study/paper1/figures deep-study/CURRENT_STATE.md round-study
```

## Migration display correction

The original B1-02 SVG remains in the 35-file provenance set. The display copy `../figures/display/B1-02_bloch_corrected.svg` removes the three duplicate stroke-width attributes (retains width 4). No geometry or data changed. Migration execution is separate from the prior verification.
