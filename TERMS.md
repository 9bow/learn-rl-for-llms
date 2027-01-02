# 용어 추가 제안

이 파일은 [AI/ML 용어집(terms.kr)](https://terms.kr/llms.txt)을 2026-12-26에 확인했을 때 수록되어 있지 않았고, 이 학습 사이트에서 반복적으로 사용하는 용어만 모은 보조 용어집입니다. 강화학습(reinforcement learning), 정책 그래디언트(policy gradient), 직접 선호 최적화(direct preference optimization), 롤아웃(rollout), 거부 샘플링(rejection sampling), 전문가 혼합(mixture of experts)은 사전 표기를 따릅니다.

| 영어 | 권장 한국어 | 간단한 정의 | 공식·원문 근거 |
| --- | --- | --- | --- |
| Reinforcement Learning from Human Feedback (RLHF) | 인간 피드백 기반 강화학습 | 사람이 비교·평가한 선호를 보상 신호 또는 정책 학습에 사용하는 후학습 방법. | [InstructGPT](https://arxiv.org/abs/2203.02155) |
| Reinforcement Learning from AI Feedback (RLAIF) | AI 피드백 기반 강화학습 | AI가 생성·평가한 피드백을 사용해 정책을 개선하는 방법. 인간 피드백을 완전히 대체한다는 뜻은 아니다. | [Constitutional AI](https://arxiv.org/abs/2212.08073) |
| Reinforcement Learning with Verifiable Rewards (RLVR) | 검증 가능한 보상 기반 강화학습 | 수학 정답, 프로그램 실행, 형식 검증처럼 자동 판정 가능한 결과를 보상으로 쓰는 강화학습. | [DeepSeek-R1](https://arxiv.org/abs/2501.12948) |
| Proximal Policy Optimization (PPO) | 근접 정책 최적화 | 클리핑 대리 목표 등으로 과도한 정책 변화 유인을 줄이는 정책 그래디언트 알고리즘. 실제 확률 비율 상한을 보장하지 않는다. | [PPO](https://arxiv.org/abs/1707.06347) |
| Group Relative Policy Optimization (GRPO) | 그룹 상대 정책 최적화 | 같은 프롬프트의 여러 응답을 한 그룹으로 두고 상대 보상으로 advantage를 추정하는 방법. | [DeepSeekMath](https://arxiv.org/abs/2402.03300) |
| Group Sequence Policy Optimization (GSPO) | 그룹 시퀀스 정책 최적화 | 길이 정규화 시퀀스 비율로 클리핑·최적화를 정의하는 그룹 정책 최적화 방법. | [GSPO](https://arxiv.org/abs/2507.18071) |
| Process Reward Model (PRM) | 과정 보상 모델 | 최종 답뿐 아니라 중간 추론 단계에도 점수를 부여하는 보상 모델. | [Let’s Verify Step by Step](https://arxiv.org/abs/2305.20050) |
| Outcome Reward Model (ORM) | 결과 보상 모델 | 완성된 응답이나 최종 답에 점수를 부여하는 보상 모델. | [Let’s Verify Step by Step](https://arxiv.org/abs/2305.20050) |
| Process Supervision | 과정 감독 | 최종 결과가 아니라 중간 추론 또는 행동 단계를 감독·평가하는 방식. | [Let’s Verify Step by Step](https://arxiv.org/abs/2305.20050) |
| Outcome Supervision | 결과 감독 | 최종 결과의 정오·선호만으로 감독 신호를 만드는 방식. | [Let’s Verify Step by Step](https://arxiv.org/abs/2305.20050) |
| Verifier | 검증기 | 출력이나 실행 결과가 규칙·테스트·형식 명세를 만족하는지 판정하는 프로그램 또는 절차. | [TreeRL](https://arxiv.org/abs/2506.11902) |
| Reference Model | 참조 모델 | 정책 변화의 기준 또는 KL 제약 계산에 쓰는 고정 모델. | [DPO](https://arxiv.org/abs/2305.18290) |
| Test-Time Scaling | 추론 시점 스케일링 | 학습 뒤 추론 때 더 긴 탐색·여러 샘플·검증을 사용해 성능을 높이는 전략. | [OpenAI o1 System Card](https://openai.com/index/openai-o1-system-card/), [계산 최적 추론 연구](https://arxiv.org/abs/2408.03314) |
| Credit Assignment | 신용 할당 | 지연된 결과를 앞선 여러 행동 또는 추론 단계에 얼마나 배분할지 정하는 문제. | [Sutton & Barto](http://incompleteideas.net/book/the-book-2nd.html) |
| Long Horizon | 장기 지평 | 보상이 나오기까지 많은 단계가 필요한 의사결정 구간. | [RAGEN](https://arxiv.org/abs/2504.20073) |
| Trajectory | 궤적 | 환경에서 관찰·행동·보상이 시간 순서로 이어진 기록. | [RAGEN](https://arxiv.org/abs/2504.20073) |
| Agentic Reinforcement Learning | 에이전트형 강화학습 | 도구·환경과 여러 단계로 상호작용하는 에이전트를 강화학습으로 개선하는 접근. | [RAGEN](https://arxiv.org/abs/2504.20073) |
| Asynchronous Reinforcement Learning | 비동기 강화학습 | 롤아웃 생성과 정책 학습을 동시에 진행해 장치 유휴 시간을 줄이는 학습 방식. | [OpenRLHF](https://github.com/OpenRLHF/OpenRLHF) |
| Policy Staleness | 정책 최신성 저하 | 롤아웃을 만든 정책과 현재 업데이트 중인 정책의 차이로 생기는 오프폴리시 편향. | [IMPALA](https://arxiv.org/abs/1802.01561) |
| Computer Use | 컴퓨터 사용 | 화면 관찰과 키보드·마우스 행동을 통해 실제 컴퓨터 환경을 조작하는 에이전트 능력. | [OSWorld](https://arxiv.org/abs/2404.07972) |
| pass@k | k회 이내 한 번 이상 성공할 확률 | 문제마다 k개 답안 중 하나라도 검증을 통과할 확률을 구하고 문제 전체에서 평균한 값. | [HumanEval](https://arxiv.org/abs/2107.03374) |
| Isomorphic Perturbation Testing (IPT) | 동형 변형 검사 | 관계 구조를 보존한 채 식별자 등을 바꾸고, 같은 출력 규칙이 변형된 사례에도 적용되는지 확인하는 검사. | [Helff 등](https://arxiv.org/abs/2604.15149) |
| Decoupled Clip and Dynamic Sampling Policy Optimization (DAPO) | 분리 클리핑 및 동적 샘플링 정책 최적화 | 비대칭 클립, 동적 샘플링, 토큰 집계, 과도한 길이 보상 조정을 결합한 정책 최적화. | [DAPO](https://arxiv.org/abs/2503.14476) |
| Dr. GRPO | 편향 감소 그룹 상대 정책 최적화 | 응답별 길이·그룹 표준편차 정규화에서 생기는 최적화 편향을 다루는 GRPO 변형. | [Dr. GRPO](https://arxiv.org/abs/2503.20783) |
| Intrinsic Reward | 내재적 보상 | 외부 과제 결과 외에 새 궤적 탐색·불확실성 같은 내부 기준으로 주는 보상. | [MERCI](https://arxiv.org/abs/2510.16614) |
| Overlong Reward Shaping | 과도한 길이 보상 조정 | 생성 길이 제한 부근의 점진적인 벌점으로 길이와 잘림의 학습 신호를 다루는 기법. | [DAPO](https://arxiv.org/abs/2503.14476) |
| Importance Sampling Ratio | 중요도 샘플링 비율 | 대상 정책 확률을 샘플 생성 정책 확률로 나눈 비율. 표본 분포 차이를 보정하는 데 사용한다. | [PPO](https://arxiv.org/abs/1707.06347) |
| On-Policy Distillation (OPD) | 온폴리시 증류 | 학생 모델이 생성한 응답에서 교사의 다음 토큰 분포에 맞추는 증류. | [GKD](https://arxiv.org/abs/2306.13649) |
| Rubric Reward | 루브릭 보상 | 문제별 평가 항목의 충족 여부를 가중 합산한 보상. | [Rubrics as Rewards](https://arxiv.org/abs/2507.17746) |
| Training-Inference Mismatch (TIM) | 학습·추론 불일치 | 롤아웃 엔진과 학습 엔진이 같은 토큰에 서로 다른 확률을 주는 현상. | [Score Centering](https://arxiv.org/abs/2609.20807) |
| Score Centering | 스코어 센터링 | 토큰 스코어에서 롤아웃 분포 아래의 기대 스코어를 빼 드리프트를 없애는 보정. | [Score Centering](https://arxiv.org/abs/2609.20807) |
| Agent Score Difference (ASD) | 에이전트 점수 차이 | 감독 프로토콜이 진실한 주장에 기만보다 주는 상대 이득을 평가하는 지표. | [감독 벤치마크](https://arxiv.org/abs/2504.03731) |
| REINFORCE Leave-One-Out (RLOO) | 하나 제외 REINFORCE | 같은 프롬프트에서 뽑은 나머지 응답의 평균 보상을 기준선으로 쓰는 critic 없는 정책 그래디언트. | [RLOO](https://arxiv.org/abs/2402.14740) |
| Implicit Process Reward | 암묵적 과정 보상 | 결과 레이블로 학습한 모델의 로그 확률비를 토큰별로 나누어 얻는 보상. | [PRIME](https://arxiv.org/abs/2502.01456) |
| Spurious Reward | 허위 보상 | 정답과 상관이 없거나 거의 없는 보상. 학습 절차만의 효과를 확인하는 대조군으로 쓴다. | [Spurious Rewards](https://arxiv.org/abs/2506.10947) |
