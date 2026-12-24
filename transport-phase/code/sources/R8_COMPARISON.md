# Paper 1 연구 소스와 교육용 코드 대조

`paper1_qutech_reproducibility_r8.zip`을 읽기 전용으로 열어 아래 파일의 바이트에서 Git blob ID를 계산하고 B-5·B-6의 인용과 대조했다. ZIP SHA-256은 `527970c9919d086410fa3b9cca722a637793dab327a3e75ba018f829db18dae2`다. 원고 보고값의 버전은 R7이며, 이 ZIP에서 검토한 구현은 R8이다. [B-5 본문](../../B5_beam_search.md) · [B-6 본문](../../B6_likelihood_optimization.md)

| R8 ZIP 내 경로 | Git blob ID | 확인한 구현 |
| --- | --- | --- |
| `repo/reference/v4p6/repo/experiment/src/micromagnet_phase/models.py` | `119c04836e1c3ea4fa57dc4fd533f94308706f90` | `_beam_monotone_unwrap` 121행. first winding 0부터 시작. `-2…24`, 감소 허용치 0.10 rad, 초기 기울기 비용 `1e-4`, 이후 기울기 변화 제곱. 함수 기본 폭 20과 빈 확장 시 `np.unwrap` fallback 확인. |
| `repo/e2/mixed_duration.py` | `d4459543a37d9eccb6e12f8c6c2f5133500a6fd7` | `prepare_pair_pool` 191행에서 endpoint 정렬, family별 폭 40 및 Cartesian pairs. `PairPool.indices_for` 74행의 limited3 순서 `(0,0),(1,0),(0,1)`. `_features`·`_design_matrix` 224·241행에서 위치·시간 기여 및 B3D/B3T 구조 확인. |
| `repo/e4/anchor_aware.py` | `84208460754a4101f6cbf7f43e41fd200bc614e4` | `choose_cut_distant_anchor` 47행에서 관측 대표 위상의 `abs` 최소를 선택하고 앞 순서를 동률 기준으로 사용. `_family_difference_system`·`anchor_aware_linear_initial` 71·110행에서 두 family의 design/target 차분, ridge augmentation, pseudoinverse와 clipping. |
| `repo/reference/v4p6/repo/experiment/src/micromagnet_phase/observation.py` | `da810994d3050ac9cc67b88bb6e4ced41c89cccc` | `simulate_aggregated_ramsey` 55행. attempted shots를 셀에 균등 배분하고 acceptance, success를 순서대로 샘플링. `bernoulli_count_nll` 97행, `estimate_wrapped_route_phase_quadrature` 166행. `+alpha`에 대응하는 sine 차분은 `p270 - p90`. |
| `repo/reference/v4p6/repo/experiment/src/micromagnet_phase/nuisance.py` | `d30eb79000ece21be97ce56380ea1663c2cbf705` | `nuisance_identifiability`·`fit_common_nuisance_anchor` 50·91행. 0.001 nm 차분, 열 정규화 상대 rank 허용치 `1e-6`, rank 3 요구. 초기값 다섯 개, nuisance `gtol=1e-7`. |
| `repo/reference/v4p6/repo/experiment/src/micromagnet_phase/routes.py` | `4867998bde03c0ac0b456062bfaf4f461035085f` | `EffectiveProfile`, `profile_route_phase_rad`, `spatial_profile_integral_MHz_nm` 48·97·137행. 위치별 PCHIP antiderivative의 두 끝점 차이로 적분하고, 범위 밖을 거부한다. 위상에 이동·정지·주파수 offset의 시간 항을 합한다. |
| `repo/scripts/run_e4_anchor_aware.py` | `d6c0a88de9b94806aff980bde58aa6d46bd5385f` | `run_seed` 130행에서 합성 counts 생성, 공통 nuisance, 학습 및 최종 pool을 구성하고 네 조건을 적합한다. `_exact_p_from_directional` 215행에서 discordance 0이면 undefined, 그 외 exact two-sided binomial p-value. |
| `repo/reference/v4p6/repo/experiment/configs/route_generalization_frozen.yaml` | `f63dde6805de6f7f6712da0770fe907ff38a3477` | 기준 거리 77.76 nm, 편도 시간 96.0와 6.7 ns, RBF 중심 5개와 width 17.0 nm. `a=0.3858272448979184`, `b=0.1610013531531465`, acceptance 0.27581, 네 분석 위상. |

두 mixed-duration fit은 `p = a + b cos(theta + phi0 + alpha)`를 `[1e-9, 1-1e-9]`에 clip하고 accepted counts의 Bernoulli NLL에 `lambda * ||c||²`를 더한다. `c`는 보정 계수 벡터다. scale 범위는 `[0, 0.05]`, correction 범위는 `[-80, 80]`이고, L-BFGS-B 옵션은 `maxiter=400`, `ftol=1e-10`, `gtol=1e-6`다. Ridge grid는 `[0.01, 0.1, 1, 10, 100, 1000]`이다. 순수 validation NLL을 accepted shot 수로 나눈 값으로 고르고 정확한 동률에서는 큰 lambda를 택한다. 이후 train+validation에서 refit하고 held-out oracle circular RMSE를 계산한다.

## 교육용 예제가 생략한 단계

| 범위 | 이 폴더의 구현 | R8에서 추가되는 단계 |
| --- | --- | --- |
| B-1/B-2 | 가상 프로파일 trapezoid, B-2의 `phi - alpha`, 고정된 accepted count | PCHIP 적분, `+alpha` 분석 위상, 유한 shot allocation·acceptance·sampling, 공통 nuisance |
| B-5 | B-5.7의 차분 LS. 확장 예제는 B-5.3의 한 family에서 폭 2, 최고 winding 3 및 단계별 score | family별 최대 40개, full/limited3 pair rules, 실패 시 fallback, RBF와 모델별 scale 구조, ridge 및 bounds 적용 |
| B-6 | 기존 scalar 예제와 별도로 두 합성 family·scale 1개·보정 1개. 두 후보씩 결합해 고정 `lambda=5`로 원래 count NLL을 적합 | B3D의 independent scales 또는 B3T의 timing-linked scale, frozen nuisance, stochastic accepted shots, 전체 pool·validation grid·refit·held-out 평가 |
| B-7 | paired table과 discordant count에서 p-value 재계산 | seed별 route 학습과 예측에서 failure 및 paired outcome을 산출 |

## 관찰된 노트북

`Paper1_First_Calculations_v01.ipynb`의 SHA-256은 `a8c8b3ef676a8992ea7d9db171075c88a98c035b4c9d730bdb241a9b8ebb79b8`이며 13개 셀을 읽기 전용으로 검토했다. 출처 대조에 사용한 부분은 셀 3의 기준 거리·편도 시간·왕복 scale과 셀 9의 family 공통 phase offset 차분이다. 셀 3에 남은 `0.81 nm/ns` 및 `0.015514037795505 rad/(MHz nm)`는 B-1과 일치한다. 셀 9는 B-3/B-5와 같은 대수 관계를 별도 toy 입력으로 보여 준다. 이 두 확인은 노트북이 deep-study SVG를 생성했거나 R8 결과를 낸 실행이었다는 근거를 제공하지 않는다.

## 증거 경계

R8 확인은 소스와 설정의 바이트 검증이다. R7 그림의 수치는 B-4·B-7에 전사된 보고값에서 가져왔다. E0 구조 수치와 E0.5·E3–E5 결과를 seed부터 다시 생성하지 않았다. ZIP에 포함된 별도 release 결과 파일의 유무와도 구별된다. 첨부 ZIP, 노트북, 원고 PDF 및 실제 연구 소스 전문은 이 폴더에 복제하지 않았다.
