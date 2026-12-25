# B-7. 결과 해석과 한계

**선행 지식 / Prerequisites:** [B-4](B4_identifiability.md)–[B-6](B6_likelihood_optimization.md), [연구 결과 요약](review/03_constraints_initialization.md)

**핵심 결론 / Takeaway:** 후보 coverage, optimizer 성공 및 예측 실패의 분모가 다르며 paired comparison은 해당 benchmark에서만 성립한다.

**핵심 질문:** E0–E5의 수치는 정확히 무엇을 세는가? 물리적 식별 문제와 수치적 초기화 문제를 어떻게 분리했으며, 최종적으로 무엇까지 주장할 수 있는가?

**근거:** 첨부 R7 원고 Sec. III–V, Table I–II, Fig. 2–8, Appendix A–D 및 R8 소스 `run_e4_anchor_aware.py` (R8 source reference; access not assumed), `run_e5_anchor_aware_robustness.py` (R8 source reference; access not assumed). 수치는 R7의 보고값이며 원본 per-seed outcomes를 재실행하거나 검증한 것이 아니다. R8 스냅샷에서 실행 및 통계 판정 코드를 확인했다.

## B-7.1. 분자/분모 — 하나의 realization과 catastrophic failure

![하나의 realization](figures/B7-01_realization.svg)

*그림 B7-1. 한 seed의 전체 pipeline 및 교육용 실패 판정.*

E4 한 seed에서 131072 attempted shots를 23 calibration routes × 4 phases에 배분해 합성 counts를 생성한다. 5 nuisance anchors에서 공통 nuisance를 추정·고정하고, train/final pools를 생성한다. 네 조건(historical B3D/B3T, anchor-aware B3D/B3T)은 이 관측 및 nuisance와 후보 풀을 공유한다. 각 조건별 최종 모델의 4 held-out long routes를 평가한다. E5의 단위는 seed-profile unit이다.

$$
e_r=\operatorname{wrap}(\theta_r^{\rm pred}-\theta_r^{\rm true}),\qquad
{\rm RMSE}_{\rm circ}=\sqrt{\frac14\sum_{r=1}^4 e_r^2}.
$$

Failure는 RMSE가 0.3 rad를 **초과**한 경우이다. 예시 $e=[0.1,-0.2,0.15,0.65]$이면 RMSE=0.351781 rad이며 분자에 1을 더한다. 네 route가 각각 하나의 realization이 아니다. 22/48은 48개 최종 모델 중 22개의 예측 실패이지 initializer 자체의 failure flag, optimizer non-convergence, 잘못 선택된 branch 횟수가 아니다.

실제 `run_e4_anchor_aware.py L111–123` (R8 source reference; access not assumed)의 _fit_payload는 RMSE를 계산한 후 "failure": bool(rmse > FAILURE_THRESHOLD)와 "optimisation_success": bool(fit.optimisation_success)를 별도로 저장한다. 0/48은 관측된 catastrophic failure가 0이지 오류가 모두 0이거나 미래 실패 확률이 0이라는 뜻이 아니다. 원래 0.05-rad accuracy target과 0.3-rad catastrophic endpoint도 구별한다.

## B-7.2. 연구의 발전 과정

![E0–E5 연구 순서](figures/B7-02_evidence_sequence.svg)

*그림 B7-2. 원고 Fig. 8 기반 학습용 재구성. E3–E5는 서로 다른 fresh seed set을 사용한다.*

E0: deterministic response-space geometry. E0.5: historical search audit. E2: frozen mixed-duration comparison과 exact gate 실패. 사후 분석: absolute first-route convention이 원인임을 진단. E3: 새 seed에서 historical initializer 하 timing protection 검증. E4: 새 seed에서 initializer만 변경. E5: 또 다른 새 seed에서 frozen mismatch robustness 검증. E2의 실패를 사후 상대 class metric으로 소급 수정하지 않는다.

## B-7.3. Historical benchmark, E0 및 E0.5

Static synthetic 24 realizations에서 B2=24/24, B3=7/24, B4=0/24 실패. Short-duration negative control에서는 모두 0/24. B2는 flexible correction-only baseline, B3는 profile integral과 free scale, B4는 생성에 사용한 timing으로 scale을 고정한 correctly specified reference by construction이다. B2 결과는 해당 five-mode parameterization과 route design에 한정하며, B4를 독립적 timing-law 실험 검증으로 해석하지 않는다.

E0은 B-4에서 다룬 deterministic 진단이다. Long-only residual 2.4055%, column-normalized condition 190.35. Timing-linked shared correction residual 65.6412%, condition 77.066. Duration-scaled correction 허용 시 residual 2.4055%로 복귀. 실패율을 직접 결정하는 지표가 아니다.

![Search-effort audit](figures/B7-05_search_audit.svg)

*그림 B7-3. 원고 Table I의 동일 24 seed audit.*

| Branch starts | 3 | 6 | 10 | 14 | 20 |
|---|---:|---:|---:|---:|---:|
| B2 failures | 24/24 | 24/24 | 24/24 | 24/24 | 24/24 |
| B3 failures | 7/24 | 7/24 | 4/24 | 3/24 | 0/24 |
| B4 failures | 0/24 | 0/24 | 0/24 | 0/24 | 0/24 |

이 결과는 같은 기록의 search-effort audit이지 별도 독립 실험이 아니다. Historical fitter의 inherited default-start behavior도 존재하므로 branch starts를 optimizer 호출 총량으로 해석하지 않는다.

Seed 2026081013에서는 λ=0.01 고정 시 3→20 starts에서 pure NLL 14989.09→14855.92로 감소했으나 held-out RMSE 1.134→1.336 rad로 악화. Validation selection이 λ=10으로 바뀐 뒤 0.0791 rad가 되었다. Search만으로 여섯 historical B3 실패를 구했지만 일곱 번째는 regularization selection 변화가 필요했다. Training objective, physical scale error 및 generalization은 별개다.

## B-7.4. E2: 실패한 exact gate와 사후 진단

Long/short 독립 scale B3D와 timing-linked B3T는 동일 mixed observations를 공유한다. Full pool failure 1/24 vs 1/24(같은 seed), limited3 secondary 7/24 vs 2/24 (b=0,c=5,p=0.0625). Exact truth-winding adequacy gate ≥0.80인데 15/24=0.625로 실패. 따라서 confirmatory interpretation은 suspended. Coverage 15/24의 분자는 정답 absolute winding이 pool에 존재하는 사례이고 failure count와 반대 방향의 지표다.

Long exact 15/24, short exact 24/24. Width 40→80에서도 불변. Long의 9개 누락은 first-route k=0과 충돌하여 2-route prefix에서 이미 생성되지 않았다. Relative class 기준에서는 long 24/24, short 24/24. 이 진단은 post-outcome이며 E2 gate를 변경하지 않는다. 다음 실험은 relative-class gate를 별도로 freeze한다.

## B-7.5. Exact paired McNemar test

같은 seed의 두 결과 A,B를 paired comparison한다. 예시 실제 E3에서 A=B3D, B=B3T:

![E3 paired table](figures/B7-03_paired_table.svg)

*그림 B7-4. 원고의 failure marginal 및 discordance로 재구성한 표.*

| | B pass | B fail |
|---|---:|---:|
| A pass | 29 | b=1 |
| A fail | c=12 | 6 |

A failure = c+6=18, B failure = b+6=7. b는 첫 조건 pass/둘째 fail, c는 첫 조건 fail/둘째 pass. 귀무가설에서 discordant pairs의 방향이 대칭이라면 $C\mid(b+c)\sim{\rm Binomial}(b+c,0.5)$이다. E3는 13개 discordant 중 12개가 B3T에 유리하다.

$$
p_{\rm exact}=2\frac{\binom{13}{12}+\binom{13}{13}}{2^{13}}
=0.00341796875.
$$

![Exact McNemar 분포](figures/B7-04_exact_mcnemar.svg)

*그림 B7-5. 귀무가설의 조건부 이항분포와 양쪽 극단 확률.*

실제 `run_e4_anchor_aware.py L215–217` (R8 source reference; access not assumed):

```text
Let n = b + c be the number of discordant pairs.
If n = 0, report the conditional test as undefined under this convention.
Otherwise compute the two-sided exact binomial probability for c successes among n trials with p = 1/2.
```

동일 코드가 E5 L229–231에도 있다. n=0이면 None(원고 undefined). 이 p값은 귀무가설하 조건부 극단 확률이지 귀무가설이 참일 확률이나 모델 우수성의 확률이 아니다. 두 failure marginal만으로는 paired p를 일반적으로 구할 수 없다. 같은 seed의 pairing이 필요하다. 실제 frozen test는 exact two-sided이며 사후 mid-p/asymptotic으로 바꾸지 않는다. 아래 p는 이항 계수 합으로 독립 산술 확인했다.

## B-7.6. E3: prospective timing protection

48 fresh seeds 47030101–47030148, relative adequacy 46/48(95.83%), gate 통과. Primary limited3 historical initializer에서 B3D 18/48 vs B3T 7/48, b=1,c=12,p=0.00342. 같은 seeds의 prespecified full-pool control은 0/48 vs 0/48로 catastrophic endpoint floor에 도달했다. 이는 equivalence 입증이나 timing advantage의 소멸을 증명하지 않는다.

사후 strata: exact-present 27개는 양쪽 0/27, exact-absent/relative adequate 19개는 17/19 vs 6/19, inadequate 2개는 1/2씩. 보호 효과가 absolute-anchor destabilized subset에 집중되었다는 descriptive diagnosis이며 별도 confirmatory test가 아니다.

## B-7.7. E4: initializer correction (핵심 결과)

48 fresh seeds 47040101–47040148, relative adequacy 46/48 (22 exact-present +24 relative-only). 후보 pool, likelihood, search mode, bounds, ridge grid, validation rule, optimizer 및 관측은 동일. 변경은 linear initial value 계산이며 선택된 λ/pair 및 최종 모델은 그 결과 달라질 수 있다.

Historical B3D vs B3T = 22/48 vs 6/48 (b=1,c=17,p=1.45e−4). Primary historical B3D vs anchor-aware B3D = 22/48 vs 0/48 (b=0,c=22,p=4.77e−7). Paired table: 26 both pass, 0 harm, 22 repair, 0 both fail. 22건을 모두 구했고 새 실패는 관측되지 않았다. 이 방향은 기존 진단으로 예상한 것이며 새로운 결과는 affected nominal stratum의 complete rescue 및 다른 strata의 no new failures이다.

Anchor-aware B3D vs B3T = 0/48 vs 2/48, b=2,c=0,p=0.5. B3T의 두 실패는 relative-only 1개, inadequate 1개. Historical B3D-fail/B3T-pass rescue 17건은 anchor-aware에서 0건. Timing constraint가 기존 초기화 결함에 대해 주로 보호했다는 해석과 일치한다. B3D의 일반적 우월성이나 두 모델의 동등성을 입증하지 않는다.

## B-7.8. E5: frozen mismatch

48 fresh seeds 47050101–47050148. Truth profile을 1-period cosine mismatch로 수정(0.4416 MHz RMS, +/− 24 seeds씩)하되 fitter는 released reference profile을 사용한다. `실제 E5 코드 L39–77` (R8 source reference; access not assumed)에서 seed별 profile 파일과 reference nuisance fit을 확인했다. 이는 특정 deterministic mismatch이지 48개의 독립 실제 장치가 아니다. 1.0 MHz RMS profiles는 archived but not executed.

Relative adequacy 44/48 (91.67%), 통과. Historical B3D/B3T 18/48 vs 9/48 (b=1,c=10,p=0.0117). Primary B3D initializer contrast 18/48→2/48 (b=0,c=16,p=3.05e−5); 30 both pass, 16 repair, 2 both fail, 0 harm. Anchor-aware B3D vs B3T 2/48 vs 4/48 (b=2,c=0,p=0.5), 둘 다 실패 2개. Constraint rescue event 10→0.

![E3–E5 실패 결과](figures/B7-06_initializer_results.svg)

*그림 B7-6. 원고 Table II의 실패 횟수 재구성. E3에는 anchor-aware arm이 없다.*

![Coverage strata](figures/B7-07_coverage_strata.svg)

*그림 B7-7. E4/E5 B3D의 descriptive strata. E4의 두 inadequate realization은 AA B3D 모두 pass, E5의 네 inadequate 중 AA B3D 두 실패와 AA B3T 네 실패. Coverage 부족은 별개 제한이며 deterministic failure rule은 아니다.*

## B-7.9. 전체 결과 표 (원고 Table II)

| 비교 | 첫 조건 실패 | 둘째 조건 실패 | b | c | exact p | 해석 |
|---|---:|---:|---:|---:|---:|---|
| E2 full D/T | 1/24 | 1/24 | 0 | 0 | undefined | gate 실패 |
| E2 limited D/T | 7/24 | 2/24 | 0 | 5 | 0.0625 | suggestive only |
| E3 limited D/T | 18/48 | 7/48 | 1 | 12 | 0.00342 | timing protection |
| E3 full D/T | 0/48 | 0/48 | 0 | 0 | undefined | failure floor |
| E4 historical D/T | 22/48 | 6/48 | 1 | 17 | 1.45e−4 | secondary |
| E4 historical/AA D | 22/48 | 0/48 | 0 | 22 | 4.77e−7 | primary |
| E4 AA D/T | 0/48 | 2/48 | 2 | 0 | 0.5 | neither superiority nor equivalence |
| E5 historical D/T | 18/48 | 9/48 | 1 | 10 | 0.0117 | secondary |
| E5 historical/AA D | 18/48 | 2/48 | 0 | 16 | 3.05e−5 | primary |
| E5 AA D/T | 2/48 | 4/48 | 2 | 0 | 0.5 | neither superiority nor equivalence |

D=B3D, T=B3T, AA=anchor-aware. b/c는 원고와 서술로 확인/재구성했으며 개별 원본 outcome을 재집계하지 않았다. 교육용 확인 코드:

```python
from scipy.stats import binomtest

for b, c in [(0, 5), (1, 12), (1, 17), (0, 22), (2, 0), (1, 10), (0, 16)]:
    print(b, c, binomtest(c, b+c, 0.5, alternative='two-sided').pvalue)
```

이항 계수 합 계산으로 p=0.0625, 0.00341796875, 0.00014495849609375, 4.76837158203125e−7, 0.5, 0.01171875, 0.000030517578125를 확인했다. 위 SciPy 예제 자체는 이번 환경에서 실행 확인하지 못했다.

## B-7.10. 12/24의 의미와 물리적 mismatch control

원고 Sec. IV.H 및 Appendix A/B의 historical high-wrap stress는 frozen 24-realization benchmark에서 RMSE >0.3 rad인 12/24를 보고한다. 이것 역시 최종 예측 실패이며 optimizer status나 후보 coverage가 아니다. Strong/high-wrap perturbation은 stochastic outcome 이전에 고정했지만 test-route-informed adversarial mechanism stress로 구성되었다. 실제 device mismatch의 추정치가 아니다.

| Control | RMS profile perturbation | Raw held-out max phase (wraps) | Correction-resistant response |
|---|---:|---:|---:|
| Registered released-source discrepancy | 약 0.44 MHz | 0.0096 | 0.01269 rad RMS |
| Strong stress | 14.9 MHz | 0.694 | 0.473 rad |
| High-wrap stress | 25.4 MHz | 2.441 | 0.1928 rad RMS |

Strong/high-wrap는 source discrepancy의 약 34/58배 RMS. Raw wrap exposure와 correction-resistant dose가 다를 수 있다. Extreme stress의 12/24 또는 post-result >1-rad visualization을 실제 장치의 실패율이나 universal branch escape threshold로 해석하지 않는다. High-wrap의 구체적인 arm label은 이 대목에서 직접 확인하지 않았으므로 추가 지정하지 않는다. E5는 0.4416 MHz RMS의 별도 prospective mismatch이다.

## B-7.11. Catastrophic failure와 continuous accuracy

0.3 rad를 넘지 않아도 0.05 rad 목표를 만족하지 않을 수 있다. Continuous RMSE는 별도 지표다. 원고의 descriptive comparisons에서 E3 exact-present 27개는 B3T RMSE가 큰 경우 22/27 (marginal medians B3T 0.10638 vs B3D 0.10533 rad); E4 AA 34/48 (0.12363 vs 0.12307 rad; sign p=0.00552); E5 AA 28/48 (0.11596 vs 0.10863 rad; sign p=0.312). E5 median difference가 E4보다 크더라도 방향 일관성은 약하다. Median difference는 paired difference의 median과 동일하지 않다. 이 결과는 post-outcome descriptive이며 일반적 bias penalty 또는 model ranking을 확증하지 않는다.

평가 자체의 유한 shot resolution도 별도다. 원고 Fig. 5 pure-readout Monte Carlo의 median RMSE는 16384 test shots/route에서 0.0569 rad, 262144에서 0.0136 rad. Static high-resolution observation-vs-truth scale 약 0.0607 rad. Reference redesign의 physical δx/δf pre-correction transfer median 0.0970→0.0299 rad (21/24 감소), full nuisance 0.0326→0.0263 rad (16/24 감소, p≈0.076). 0.117과 0.0970은 서로 다른 seed ensemble의 reference estimates. 이들은 pre-correction scale이며 irreducible floor가 아니다. Initializer 개선은 측정 잡음/물리 mismatch/nuisance transfer를 모두 없애지 않는다.

## B-7.12. 연구 기여와 한계

핵심 기여는 wrapped calibration에서 물리적 제약의 이점과 numerical initialization convention에 대한 보호 효과를 구별한 것이다. Weak identifiability는 실제 구조적 문제지만 observed failure를 단독 설명하지 못한다. Family-wise offset invariance는 transferable algebraic property이며 해당 benchmark에서 observed rescue를 prospectively 검증했다.

한계: 합성 route-level counts, 한 profile/route geometry/readout scenario, 하나의 실행 mismatch scale, 유한 seed/finite search, shared correction parameterization, frozen nuisance uncertainty 미전파, exact E2 gate 실패. 0/48은 failure-free guarantee가 아니다. Full pool도 finite candidate pool이며 global optimization guarantee가 없다. B3T는 conditional numerical protection이고 일반적으로 더 정확하다는 주장은 아니다. E4/E5의 coverage strata와 continuous trade-off는 descriptive이다.

향후 방향(제안, 이미 검증한 결과 아님): 1) 실제 별도 calibration/test Ramsey measurements로 generalization 검증, oracle 대신 측정 불확실성을 포함한 held-out likelihood/phase error; 2) correction의 duration dependence와 nuisance uncertainty 검증; 3) candidate coverage와 initialization robustness를 분리하여 더 다양한 route/readout/mismatch 조건에서 확인. 논문을 다시 작성하는 작업이 아니라 연구 내용을 설명할 때 설명할 현실적인 후속 방향이다.

### 연구 기여를 과장 없이 정의하기

- **입증한 것:** 실험 자료에 의해 조건화된 자체 합성 calibration benchmark에서 물리적 timing constraint의 apparent benefit과 historical initializer의 representative sensitivity를 분리한다. 공통 family winding offset에 대한 불변성은 algebraic property이고, 동일 관측/후보 예산의 개선 결과는 원고에 보고된 수치 증거이다.
- **입증하지 않은 것:** QuTech의 원전 분석에 오류가 있다는 주장, 실험 장치의 phase fidelity 개선, 새로운 spin 현상 발견, 모든 profile 또는 표준 phase-unwrapping/relative-phase estimator 대비 우월성. 자체 v4.6 convention에서 발견된 수치 취약점이라는 사실을 명시한다.
- **일반화와 독창성의 추가 검증:** 첫 경로 branch-cut distance 및 다양한 profile/route/readout 조건의 sweep, 공통 winding offset을 명시적으로 탐색하는 initializer, 표준 relative-phase 또는 circular-fit 접근과 동일 예산 비교, 실제 independent measured Ramsey routes의 검증. 이들은 제안이며 현재 완료된 결과가 아니다.

따라서 연구의 의미는 물리 기반 역문제에서 수치 초기화가 물리적 제약의 성능 평가를 혼동시킬 수 있다는 진단과 개선이다. 단순한 자체 구현 수정과 일반 방법론적 기여의 차이는 불변성 증명 및 독립 조건에서의 비교 검증으로 평가해야 한다. 원고의 현재 결과만으로 새 알고리즘의 일반적 독창성이나 실험 효과가 확정된 것은 아니다.

## B-7.13. 개념 질문과 해설

**Q. What is the main finding of the transport-phase study?**

> The study examines transport-phase calibration from periodic Ramsey observations. The profile scale is weakly identifiable, but the observed large prediction errors also depend on the numerical initialization. The inherited first-route winding convention can destabilize the initial parameters. A within-family differenced initializer reduced these failures without enlarging the search budget or changing the final likelihood.

**Q. What exactly does 22 out of 48 mean?**

> Each realization is a complete calibration and evaluation using a fresh synthetic observation table. A failure means the final model's circular RMSE on four unseen long routes exceeds 0.3 radians. It is not the number of optimizer failures. With the corrected initializer, the count decreased from 22 to zero on the same 48 realizations.

**Q. Why did the first mixed-duration experiment fail its gate?**

> The absolute truth winding was represented in only 15 of 24 candidate pools, below the frozen 80 percent criterion. Later tracing showed that the first-route convention prevented some absolute candidates from being generated. Their relative classes were present, but that later diagnostic did not repair the original gate.

**Q. Does the timing constraint improve the physical model?**

> It improves response-space separation under the chosen shared correction parameterization, and it reduced failures under the historical finite search. But the main protection was associated with the inherited initializer. I would not claim universal superiority or independent experimental validation of the timing law.

**Q. How robust is the initializer correction?**

> In a separate frozen profile-mismatch experiment, B3D failures decreased from 18 to two out of 48. The remaining failures occurred in the relative-class-inadequate subset. The correction removes one common-offset sensitivity, not all ambiguity or model error.

**Q. What experimental validation is needed next?**

> Future validation should test calibration on independent measured Ramsey routes, characterize readout and nuisance uncertainty, and check whether the correction model should depend on transport duration. The goal is to distinguish numerical robustness from genuine predictive accuracy on a device.

## B-7.14. Paper 1 복습

1. 22/48에서 분모? → 48 complete realizations, each with independent synthetic observations, same observations across compared conditions.
2. 15/24와 12/24는 같은 지표인가? → 아니다. E2 15/24 exact coverage, high-wrap 12/24 held-out failures.
3. E0.5의 7→0으로 무엇을 알 수 있나? → 동일 historical model/data에서 finite-search protocol이 실패 결과에 영향.
4. E3의 b=1,c=12 의미? → 1 case B3D pass/B3T fail, 12 cases B3D fail/B3T pass.
5. E4와 E5의 primary contrast? → historical vs anchor-aware B3D (model 고정).
6. 0/48 vs 0/48은 equivalence인가? → 아니다. Discordance가 없어 exact p undefined, catastrophic endpoint floor.
7. 0/48이면 accuracy target 0.05 rad를 전부 만족하는가? → 아니다. 0.3 rad 초과가 없다는 뜻.
8. 연구의 일반화 가능 부분은? → family-common offset에 대한 linear initializer invariance 및 audit procedure; 숫자/실패율은 benchmark-specific.

**검증 및 범위:** R7 보고값, R8 source (E4 blob d6c0a88de9b94806aff980bde58aa6d46bd5385f; E5 blob 8a6114aa730b0952a76865ca59c78a389e32f6c8)를 확인했다. Exact p값과 예시 RMSE는 독립 산술 계산으로 확인했다. 원본 R8 companion의 archived outcomes 또는 numerical benchmark를 재실행하지 않았으며 R7/R8 수치의 byte-level 동일성은 확인하지 않았다. 그림은 학습용 재구성이다. 원본 연구 파일을 수정하지 않았다.

---



**소스 공개 범위:** 연구 구현을 설명하는 직접 코드 발췌는 교육용 의사코드로 바꾸었다. 원본 코드의 재배포를 전제로 하지 않는다. 독립 실행 예제와 연구 보고값의 검증 수준은 기존 구분을 유지한다.

**실행 자료:** [단원별 계산 스크립트](code/B7_results_statistics.py) · [실행 안내](code/RUN.md) · [검증 기록](code/VERIFICATION.md).
