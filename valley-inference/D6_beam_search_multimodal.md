# D-6. Beam search와 다중 모드 탐색 (multimodal discovery)

**선행 지식:** [D-3 반사 대칭](D3_global_symmetry.md), [D-4 GP innovation](D4_gaussian_process.md), [D-5 제약 MAP](D5_inverse_problem_map.md).

**핵심 질문:** 연속 위상 최적화가 정확해도 이산 sign path를 놓칠 수 있는 이유는 무엇이며, 여러 후보를 어떻게 발견하는가?

**핵심 결론:** Beam width는 계산 예산이지 신뢰수준이 아니다. 후보 발견, 연속 profiling, 최소점 인증, posterior mass 계산은 서로 다른 단계이다. 좁은 beam은 유리한 경로의 prefix를 일찍 제거할 수 있다.

**근거:** *Recovering valley landscapes for coherent silicon shuttling by multimodal inference*, Sec. II.B–D, Methods V.A, V.C–F, Fig. 3–4. 원고의 search rule과 보고값을 설명한다. 아래 계산은 작은 독립 교육용 예제로, 원본 Appendix-E replay 및 v2/v3 solver를 실행한 것이 아니다.

## D-6.1. 이산 경로의 조합 폭발

$N$개 위치의 반지름 $r_i>0$와 folded angle $\varphi_i\in[0,\pi]$를 고정하면

$$
u_i=r_i\cos\varphi_i,\quad
a_i=r_i\sin\varphi_i\ge0,\quad
v_i=s_i a_i,\quad s_i\in\{-1,+1\}.
$$

$u$는 부호와 무관하며 $v$만 달라진다. 모든 $a_i>0$이고 전역 complex conjugation을 quotient하면 대표 부호 경로 수는 $2^{N-1}$이다. 140 node라면 약 $6.97\times10^{41}$개이다. $a_i=0$이면 해당 부호는 중복 라벨이며 물리적으로 구별하지 않는다. 고정된 $\varphi$에서의 부호 탐색과 $\varphi$까지 최적화하는 joint 문제를 구분한다.

## D-6.2. Prefix energy의 가산 구조

[D-4](D4_gaussian_process.md)의 lag-$L$ GP innovation을 이용한다. $P_j$는 최근 최대 $L$개의 predecessor index, $W_{jk}$는 조건부 평균 계수, $V_j>0$는 innovation variance이다.

$$
e_j(s_{0:j})=\frac{(a_js_j-\sum_{k\in P_j}W_{jk}a_ks_k)^2}{2V_j},\qquad
E_{\rm Im}(s)=\sum_{j=0}^{N-1}e_j.
$$

단위는 무차원이다. 각 항이 비음수이므로 prefix energy는 해당 prefix를 완성한 전체 energy의 하한이다. 그러나 낮은 prefix energy가 이후에도 항상 우수할 것이라는 보장은 없다. 뒤에서 추가되는 innovation은 직전 부호들과 연결되기 때문이다.

## D-6.3. Beam search 알고리즘

1. 첫 비영 허수부의 부호를 양수로 정해 conjugation 중복을 제거한다. 아래 예제에서는 모든 $a_i>0$이다.
2. 살아 있는 각 prefix를 다음 부호 $\pm1$로 확장한다.
3. 새 innovation 항 $e_j$를 더한다.
4. 누적 비용으로 정렬하고 상위 $B$개 prefix만 유지한다. 동일 비용의 tie ordering은 미리 정한다.
5. 마지막 node에서 살아남은 경로와 비용을 반환한다.

이 구현의 후보 확장 횟수는 대략 $O(NB)$, lagged 항만 계산하는 구현의 비용은 $O(L)$이다. 제공된 교육용 코드는 간결성을 위해 전체 prefix와 zero-padded row를 사용하므로 이 비용 상한을 최적화한 구현은 아니다. 단순 전체 정렬은 단계당 $O(B\log B)$ 비교가 필요하며 prefix 복사 비용은 구현에 따라 추가된다. Beam width $B$는 확률 질량이나 HPD 수준이 아니다. 폭을 늘리면 더 많은 prefix를 보지만 일반적인 beam에서 최종 비용이 폭에 대해 단조 감소한다는 정리도 없다. 특정 작은 예제의 단조 결과를 일반화하지 않는다.

![Beam width and fixed-angle optimum](figures/D6-01_beam_budget.svg)

*그림 D6-1. 합성 10-node 예제의 폭별 최종 비용과 완전탐색 최솟값. 폭 1과 2에서 최적 경로를 놓친다.*

## D-6.4. Exact fixed-lag dynamic programming과 완전탐색

이산 문제에 대해 정확한 대조군을 만들 수 있다. 고정 $a,W,V$ 및 유한 lag에서 앞으로 추가할 비용은 마지막 $L$개 부호만으로 결정된다. 같은 suffix를 가진 두 prefix 중 더 높은 누적 비용의 prefix를 버려도 최적 비용을 잃지 않는다.

$$
F_{j+1}(q')=\min_{q,t:\,\operatorname{suffix}_L(q,t)=q'}
\left[F_j(q)+e_{j+1}(q,t)\right].
$$

$F_j$는 현재 suffix의 최저 누적 비용이고 $t=\pm1$이다. suffix 상태는 최대 $2^L$개이다. 증명은 동일 suffix의 모든 미래 extension이 같은 추가 비용을 갖는다는 optimal-substructure 성질이다. 한 개의 최적 경로를 찾는 DP는 모든 저비용 모드나 posterior mass를 보존하지 않는다. 또한 full GP, 연속 각도를 함께 움직이는 joint target, 연구 Appendix-E의 다른 lookahead 목적함수에는 이 DP의 정확성 결론을 그대로 적용할 수 없다.

작은 $N$에서는 $2^{N-1}$개 경로를 직접 열거해 DP와 비교할 수 있다. 이는 교육용으로 추가한 검증 대조군이며 원고의 solver가 DP였다는 의미가 아니다.

## D-6.5. 계산 예제: 최적 prefix가 사라지는 경우

$x_i=10i$ nm ($i=0,\ldots,9$), SE component std 1 µeV, length 15 nm, lag 3, diagonal numerical jitter $10^{-8}$ µeV²를 사용한다. 양의 고정 허수부 크기는

$$
a=(1.16,0.52,0.12,0.08,1.47,1.65,1.11,1.33,1.00,1.69)\;\mu{\rm eV}.
$$

이는 임의의 합성 예제이며 measured field가 아니다. 실수부는 고정되어 sign ranking에 공통 상수이므로 생략한다. [실행 코드](code/d6/D6_beam_search.py)는 동일한 innovation energy를 greedy/beam, 완전탐색, DP 및 interval-reflection 개선으로 비교한다.

![Sign paths and their energy contributions](figures/D6-02_sign_paths.svg)

*그림 D6-2. 좁은 beam의 sign path와 정확한 fixed-lag 최적 경로, node별 innovation 비용. 초기의 작은 $a_i$에서 부호가 바뀌어도 뒤쪽 비용에 영향을 준다.*

반례의 해석은 다음과 같다. 작은 prefix 비용만 보고 branch를 제거하면 미래의 큰 $a_i$와 결합할 때 생기는 비용을 반영하지 못한다. 폭 512는 이 예제의 모든 quotient path를 유지할 수 있어 완전탐색과 일치한다. 이 결과로 실제 140-node 연구의 completeness를 주장하지 않는다.

실행 결과 (동일한 fixed-angle energy):

| 탐색 | 최종 에너지 | 정확한 최솟값 도달 | 최적 prefix 첫 탈락 (0-based) |
| --- | ---: | --- | --- |
| Beam 1 | 16.675363 | 아니오 | 3 |
| Beam 2 | 16.413758 | 아니오 | 3 |
| Beam 4 | 14.074934 | 예 | — |
| Beam 8, 16, 512 | 14.074934 | 예 | — |
| 완전탐색 (512 paths) | 14.074934 | 예 | — |
| Exact lag-3 DP | 14.074934 | 예 | — |

Beam 1의 네 번째 node ($x=30$ nm) 부호는 최적 경로와 다르다. Beam 2 역시 이 node에서 최적 prefix를 제거한다. 이 예제에서는 width 4로 충분하지만, 다른 입력이나 연속 profiling을 포함한 문제에서 같은 폭을 보장하지 않는다.

[수치 결과 및 경로](code/d6/outputs/D6_examples.json).

## D-6.6. Reflection을 이용한 이산 후보 개선

연속 구간 $I$에 대해 $s'_i=-s_i$ ($i\in I$), 그 밖에서는 $s'_i=s_i$로 정한다. 고정 각도에서 이는 허수부만 반사하므로 $r,u,\cos\varphi$를 보존한다. 단, local reflection은 일반적으로 GP energy와 $Q_v$를 보존하지 않는다.

교육용 코드에서는 첫 node 이후의 모든 연속 구간을 반사하여 낮은 fixed-angle energy를 찾는 단순 local search를 구현한다. 엄격한 개선만 수용하고 최대 반복 수를 둔다. 이는 아래 v2의 구조적 아이디어를 보여 주되 원래 후보 선정·continuous profiling·cap 규칙을 재현하지 않는다. 반사 이웃에 대한 local optimum은 전역 최적을 보장하지 않는다. 이 예제에서는 beam 1의 경로를 한 번 반사하여 16.675363에서 14.074934로 낮추고 정확한 이산 최적 경로에 도달했다.

## D-6.7. 원고의 두 탐색 문제와 v2/v3

**Measured-device replay:** 원전의 Appendix-E deterministic reconstruction은 초기화, tie 순서, pruning 및 lookahead를 포함한다. 원고는 이 목적함수를 고정하고 beam budget을 넓혀 여섯 measured row 중 세 row의 reconstruction과 dynamics가 변한다고 보고한다. 더 낮은 reconstruction cost는 truth recovery 또는 posterior sample을 의미하지 않는다. 이 절의 단순 beam 예제와 원전의 Appendix-E 구현을 동일시하지 않는다.

**Matched known-truth simulator:** D-5의 joint target에 대해 sign 후보를 발견하고 각 후보의 $\varphi$를 profile한다. 원고 Methods V.D에 따르면:

- v2: primary contiguous-reflection 탐색을 유지한다. 개선 이동이 없을 때 인접한 $|\operatorname{Im}\Delta|$의 local minimum에 기반한 structural-rescue 후보군을 연다. 최대 여섯 accepted iterations 및 cap 32는 등록 탐색 예산이다. 원본 archive를 확인하지 않아 cap의 세부 집계·tie 구현은 단정하지 않는다.
- v3: Re-posterior geometry에서 16개 정규 난수 방향 및 그 반대 방향의 32 starts를 만든다. 각각 phase로 매핑하고 fixed-lag sign MAP를 계산한다. 동일 raw joint energy로 정렬한 상위 16 starts를 fully profile한다. 얻은 모드를 frozen v2 catalog와 union한다.
- Truth는 일반 후보 생성에 사용하지 않는다. known-truth 검증에서 사후 recovery를 판단하거나 명시적 oracle diagnostic을 수행할 때만 사용한다.

Multistart의 목적은 서로 다른 attraction basin을 발견하는 것이며, starts의 빈도를 posterior weight로 쓰지 않는다. Antithetic pair도 독립 posterior draw라는 뜻이 아니다. 같은 sign path에서도 서로 다른 연속 basin이 있을 수 있으므로 sign label만으로 joint mode를 병합하면 안 된다. 중복 joint mode의 제거 및 mass 인증은 D-7에서 다룬다.

## D-6.8. Recovery와 물리적 relevance

원고 Sec. II.C의 후속 독립 seed 61–100 block 보고값은 plug-in 3/40 all-five groups (111/200 traces), v2 35/40 (195/200), v3 union 39/40 (199/200)이다. 같은 seed의 다섯 trace는 상관되어 있으므로 group 수가 주요 검증 단위이고 trace 수는 기술 통계이다. 남은 한 실패는 diagnostic truth basin이 발견 catalog보다 훨씬 낮은 에너지였다는 점에서 search miss로 분석된다. 다섯 v2 miss에 cap을 64로 늘린 targeted replay에서도 추가 회복이 없었다고 보고한다. 이 값은 원고 보고값이며 여기서 재실행하지 않았다.

부호 Hamming distance는 고정된 격자에서 서로 다른 라벨 수를 센다. 전체 부호를 바꾼 경로는 quotient하여 비교해야 하고, 실축에서 $v_i=0$인 라벨 중복도 주의해야 한다. 한 node의 차이도 동역학에 중요할 수 있고, 큰 branch distance가 반드시 큰 $Q_v$ 차이를 의미하지 않는다. D-8에서는 절대 차이, 비율 및 velocity-specific scale에 대한 상대 차이를 구분한다.

## D-6.9. 개념 확인 및 연습문제

1. $N=10$, 모든 $a_i>0$이면 conjugation을 quotient한 경로 수는? — 512.
2. Prefix 비용이 낮은 후보가 항상 최종 최저 비용인가? — 아니다. 미래 innovation에 이전 부호가 영향을 준다.
3. Fixed-lag DP에서 같은 suffix의 비용이 높은 prefix를 버릴 수 있는 이유는? — 모든 동일 미래 extension에 같은 추가 비용이 붙기 때문이다. 단, 고정 각도/고정 lag에 한한다.
4. Beam width를 늘리면 95% 신뢰수준인가? — 아니다. 탐색 계산 예산이다.
5. Multistart에서 특정 basin에 도달한 횟수를 posterior mass로 쓸 수 있는가? — 아니다. start 분포와 optimizer의 attraction basin은 target density 적분과 다르다.
6. 낮은 최종 energy의 후보가 누락된 경우 Hessian weight를 정교화하면 해결되는가? — 아니다. discovery failure와 weighting failure는 별개이다.
7. 왜 200 traces를 독립 200회로 취급하지 않는가? — 동일 seed의 다섯 trace가 simulator 구조를 공유하기 때문이다.

**실행 자료:** [Python](code/d6/D6_beam_search.py) · [실행 안내](code/d6/RUN.md) · [검증](code/d6/VERIFICATION.md) · [출처](code/d6/provenance.csv).

**다음:** D-7 Hessian, KKT 인증, constrained Laplace와 finite-catalog local mass.
