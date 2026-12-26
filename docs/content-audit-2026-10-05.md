# 콘텐츠 감사 — 2026-10-05

> 이 문서는 2026년 10월 5일 원고의 검토 기록입니다. 당시의 기능, 장과 문항 수, 검증 결과 및 배포 상태는 이후에 변경되었을 수 있습니다. 현재 구성은 [README](../README.md)와 [학습 자료](../src/content/docs/)를 참고하세요.
>
> 현재 [검증 스크립트](../scripts/verify-content-audit.py)는 문서 속 Python 코드를 구문 분석하고, 별도의 계산 예제로 수치 결과를 확인합니다. 문서에 적힌 코드를 자동으로 실행하지 않습니다.

## 범위와 목차 결정

홈 및 11개 섹션의 60개 장을 전문으로 읽고, README·TERMS·Astro 설정·콘텐츠 스키마·학습 컴포넌트 4개·MarkdownContent·퀴즈 JSON 11개(132문항)를 함께 검토했다. 기존 11개 섹션·60개 장의 순서를 유지한다. GSPO, Dr. GRPO의 집계와 보상 정규화, 최신 비동기 프레임워크와 감독 연구는 이미 해당 기초를 다루는 장에 통합했다. 근거 없이 신기법의 이름만 추가하는 별도 장은 만들지 않았다. 안정적인 기초 설명은 유지하고 수식·예제·부정확한 수치·논문 식별자 및 학습 목표를 교정했다.

## 자료 확인

자료 확인일은 2026-10-05이다. arXiv 초록 페이지 124개에서 현재 제목·저자·날짜를 확인하여 식별자가 다른 논문을 가리키는 인용을 교체했다. 초록은 방법 확인의 시작점이며, 핵심 수식·실험 수치와 현재 API는 아래 원문 및 공식 소스를 추가로 읽어 확인했다. 검색 결과의 요약만을 근거로 사용하지 않았다.

| 주요 자료 | 확인한 내용 |
| --- | --- |
| [DeepSeekMath](https://arxiv.org/abs/2402.03300)·[PPO](https://arxiv.org/abs/1707.06347) | GRPO 토큰별 중요도 비율·응답 평균, PPO 부호별 클리핑 |
| [DAPO](https://arxiv.org/abs/2503.14476)·[Dr. GRPO](https://arxiv.org/abs/2503.20783)·[GSPO](https://arxiv.org/abs/2507.18071) | 네 설계 요소, 보상 표준편차와 길이 집계 편향, 시퀀스 비율의 길이 정규화 |
| [DeepSeek-R1 v1](https://arxiv.org/html/2501.12948v1)·[InstructGPT](https://arxiv.org/abs/2203.02155) | 원 버전 실험 수치·단계·데이터 수·KL 계수 |
| [TRL GRPO 공식 문서](https://huggingface.co/docs/trl/main/grpo_trainer)·[설정 코드](https://github.com/huggingface/trl/blob/main/trl/trainer/grpo_config.py) | 현재 dapo/group/beta=0 기본값, dr_grpo와 scale_rewards의 독립성 |
| [OpenRLHF README](https://github.com/OpenRLHF/OpenRLHF) | 2026/9 FlashREINFORCE와 현재 이름공간 CLI 설정 |
| [verl](https://github.com/verl-project/verl)·[v0.9.1 릴리스](https://github.com/verl-project/verl/releases/tag/v0.9.1)·[ROLL](https://github.com/alibaba/ROLL) | 현재 프로젝트 위치·릴리스·병렬/비동기/다중 턴 지원 범위 |
| [AceMath 공식 연구 페이지](https://research.nvidia.com/labs/adlr/acemath_rl/)·[RLFactory](https://github.com/Simple-Efficient/RL-Factory) | 실제 연구·구현 출처; 기존 잘못된 식별자 제거 |

연구 결과는 논문에 제시된 모델·데이터·샘플 예산 조건에서 해석한다. 현재 main 브랜치의 설정은 설치 버전에 따라 바뀔 수 있어 재현 실험은 버전을 고정하도록 설명했다.

## 용어

요청된 poc.terms.kr/llms.txt는 404였다. PyTorchKR 저장소 CNAME과 홈페이지를 확인하여 [현재 용어집](https://terms.kr/llms.txt)의 23개 색인 JSON·263개 용어를 확인했다. meanings의 한국어 표기와 공식 동의어를 모두 허용한다. 문맥/컨텍스트, 미세조정/파인튜닝을 동의어로 처리하며 제품·프로토콜 고유명은 보존했다. 이미 등록된 전문가 혼합(MoE)을 미등록 목록에서 제거했다. TERMS에는 실제 미등록된 강화학습 분야 용어와 원문 출처를 기록했다.

## 장별 검토

각 행의 자료는 장의 대표 출처이며 전체 참고문헌은 해당 장의 frontmatter에 있다. ‘유지’는 전문 검토 후 기초 설명을 유지한 경우이며 참고문헌 제목·저자 정합성 및 섹션 마지막의 퀴즈 연결은 별도로 교정했다.

| 파일 / 제목 | 결정·변경 | 대표 근거 |
| --- | --- | --- |
| [index.mdx — 홈](../src/content/docs/index.mdx) | 학습 순서 유지; 검토일·퀴즈 안내 보강 | 전체 목차 및 아래 장별 자료 |
| [01-rl-fundamentals/00-notation.mdx — 기호 약속 (Notation)](../src/content/docs/01-rl-fundamentals/00-notation.mdx) | 보상 시점, KL 방향, GRPO 토큰별 비율 표기 교정 | [1차 자료](http://incompleteideas.net/book/the-book-2nd.html) |
| [01-rl-fundamentals/01-what-is-rl.mdx — 강화학습이란?](../src/content/docs/01-rl-fundamentals/01-what-is-rl.mdx) | 체스 상태의 마르코프 조건과 할인 조건 교정 | [1차 자료](http://incompleteideas.net/book/the-book-2nd.html) |
| [01-rl-fundamentals/02-policy-value.mdx — 정책과 가치 함수](../src/content/docs/01-rl-fundamentals/02-policy-value.mdx) | 종료 가치 0·즉시 보상 1 예제 교정, 의사코드 표시 | [1차 자료](http://incompleteideas.net/book/the-book-2nd.html) |
| [01-rl-fundamentals/03-policy-gradient.mdx — 정책 경사법 (Policy Gradient)](../src/content/docs/01-rl-fundamentals/03-policy-gradient.mdx) | 할인 목적의 시간 가중치와 표본 추정 구분 | [1차 자료](https://papers.nips.cc/paper/1999/hash/464d828b85b0bed98e80ade0a5c43b0f-Abstract.html) |
| [01-rl-fundamentals/04-actor-critic-ppo.mdx — Actor-Critic과 PPO](../src/content/docs/01-rl-fundamentals/04-actor-critic-ppo.mdx) | GAE 가중 합과 클리핑의 한계 교정 | [1차 자료](https://arxiv.org/abs/1707.06347) |
| [01-rl-fundamentals/05-reward-design.mdx — 보상 설계와 보상 해킹](../src/content/docs/01-rl-fundamentals/05-reward-design.mdx) | 잠재 함수 보상 조정의 종료 조건 보강 | [1차 자료](https://people.eecs.berkeley.edu/~russell/papers/icml99-shaping.pdf) |
| [02-rl-meets-llm/01-why-rl-for-llm.mdx — 왜 LLM에 RL을 쓰는가?](../src/content/docs/02-rl-meets-llm/01-why-rl-for-llm.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/2203.02155) |
| [02-rl-meets-llm/02-llm-as-rl-agent.mdx — LLM을 RL 에이전트로 보기](../src/content/docs/02-rl-meets-llm/02-llm-as-rl-agent.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/2203.02155) |
| [02-rl-meets-llm/03-kl-penalty.mdx — KL 페널티와 레퍼런스 모델](../src/content/docs/02-rl-meets-llm/03-kl-penalty.mdx) | 단일 로그비 음수와 기대 KL 양수 예제, 임의 임계값 제거 | [1차 자료](https://arxiv.org/abs/2203.02155) |
| [02-rl-meets-llm/04-online-vs-offline.mdx — 온라인 vs 오프라인 RL](../src/content/docs/02-rl-meets-llm/04-online-vs-offline.mdx) | 정책·선호 데이터의 온라인/오프라인 구분과 교육용 비교 보강 | [1차 자료](https://arxiv.org/abs/2305.18290) |
| [02-rl-meets-llm/05-instability.mdx — RL 학습의 불안정성과 대응](../src/content/docs/02-rl-meets-llm/05-instability.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/1707.06347) |
| [03-rlhf/01-rlhf-overview.mdx — RLHF 개요와 파이프라인](../src/content/docs/03-rlhf/01-rlhf-overview.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/1706.03741) |
| [03-rlhf/02-reward-model.mdx — 보상 모델 학습](../src/content/docs/03-rlhf/02-reward-model.mdx) | 보상 모델·검증기 구분 및 비용·정확도 보장 주장 교정 | [1차 자료](https://arxiv.org/abs/2203.02155) |
| [03-rlhf/03-ppo-finetuning.mdx — PPO로 LLM 미세조정](../src/content/docs/03-rlhf/03-ppo-finetuning.mdx) | 고정 표적 critic 손실과 정책 목적 부호 교정 | [1차 자료](https://arxiv.org/abs/1707.06347) |
| [03-rlhf/04-rlhf-limitations.mdx — RLHF의 한계와 도전](../src/content/docs/03-rlhf/04-rlhf-limitations.mdx) | 근거 없는 비용·평가자 일치율 수치 제거 | [1차 자료](https://arxiv.org/abs/2307.15217) |
| [03-rlhf/05-constitutional-ai.mdx — Constitutional AI와 RLAIF](../src/content/docs/03-rlhf/05-constitutional-ai.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/2212.08073) |
| [03-rlhf/06-case-study-instructgpt.mdx — 사례 연구: InstructGPT에서 ChatGPT까지](../src/content/docs/03-rlhf/06-case-study-instructgpt.mdx) | 원 논문의 프롬프트 수·단계·고정 KL 계수 교정 | [1차 자료](https://arxiv.org/abs/2203.02155) |
| [04-direct-preference/01-dpo.mdx — DPO — 보상 모델 없는 선호 학습](../src/content/docs/04-direct-preference/01-dpo.mdx) | 보상 해킹 면역 주장 제거, Llama 사례 교정 | [1차 자료](https://arxiv.org/abs/2305.18290) |
| [04-direct-preference/02-dpo-math.mdx — DPO의 수학적 유도](../src/content/docs/04-direct-preference/02-dpo-math.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/2305.18290) |
| [04-direct-preference/03-ipo-kto-orpo.mdx — IPO, KTO, ORPO — DPO 변형들](../src/content/docs/04-direct-preference/03-ipo-kto-orpo.mdx) | IPO·KTO 기준점·ORPO 길이 정규화 확률 구분 | [1차 자료](https://arxiv.org/abs/2310.12036) |
| [04-direct-preference/04-simpo.mdx — SimPO — 참조 모델 없는 선호 최적화](../src/content/docs/04-direct-preference/04-simpo.mdx) | 길이 평균 로그확률·유한 마진 손실·실험 조건 교정 | [1차 자료](https://arxiv.org/abs/2405.14734) |
| [04-direct-preference/05-rainbow-po.mdx — Rainbow PO와 최신 변형들](../src/content/docs/04-direct-preference/05-rainbow-po.mdx) | 논문의 실제 통합 관점과 비교 조건 보강 | [1차 자료](https://arxiv.org/abs/2410.04203) |
| [04-direct-preference/06-dpo-vs-rlhf.mdx — DPO vs RLHF 심층 비교](../src/content/docs/04-direct-preference/06-dpo-vs-rlhf.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/2405.07863) |
| [05-reasoning-rl/01-reasoning-need.mdx — 추론 강화의 필요성](../src/content/docs/05-reasoning-rl/01-reasoning-need.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/2201.11903) |
| [05-reasoning-rl/02-grpo.mdx — GRPO — Group Relative Policy Optimization](../src/content/docs/05-reasoning-rl/02-grpo.mdx) | 토큰 비율·부호별 클리핑·응답 집계·수치 예제 교정 | [1차 자료](https://arxiv.org/abs/2402.03300) |
| [05-reasoning-rl/03-dapo-drgrpo.mdx — DAPO, Dr. GRPO, REINFORCE++, GSPO](../src/content/docs/05-reasoning-rl/03-dapo-drgrpo.mdx) | DAPO 네 요소·overlong shaping/mask·Dr. GRPO 편향·GSPO·TRL 기본값 교정 | [1차 자료](https://arxiv.org/abs/2503.14476) |
| [05-reasoning-rl/04-prm.mdx — Process Reward Model vs Outcome Reward Model](../src/content/docs/05-reasoning-rl/04-prm.mdx) | PRM/ORM·Monte Carlo 추정과 논리적 검증 구분 | [1차 자료](https://arxiv.org/abs/2305.20050) |
| [05-reasoning-rl/05-star-quietstar.mdx — STaR과 Quiet-STaR — 자기 학습 추론](../src/content/docs/05-reasoning-rl/05-star-quietstar.mdx) | STaR 정답 필요 조건·Quiet-STaR 방식·미확인 변형 제거 | [1차 자료](https://arxiv.org/abs/2203.14465) |
| [05-reasoning-rl/06-exploration.mdx — 탐색과 내재적 동기](../src/content/docs/05-reasoning-rl/06-exploration.mdx) | IMAGINE/MERCI 이름·보상 방식·동점 그룹 예제 교정 | [1차 자료](https://arxiv.org/abs/2505.17621) |
| [05-reasoning-rl/07-test-time-scaling.mdx — 테스트 타임 스케일링](../src/content/docs/05-reasoning-rl/07-test-time-scaling.mdx) | 추론 계산·선택기·상관 샘플의 한계 교정 | [1차 자료](https://arxiv.org/abs/2408.03314) |
| [06-rlvr/01-rlvr-overview.mdx — RLVR 개요 — Verifiable Rewards의 정의와 동기](../src/content/docs/06-rlvr/01-rlvr-overview.mdx) | 이진 보상 필수·보상 해킹 차단 주장 교정 | [1차 자료](https://arxiv.org/abs/2506.14245) |
| [06-rlvr/02-math-code-rlvr.mdx — 수학·코딩에서의 RLVR](../src/content/docs/06-rlvr/02-math-code-rlvr.mdx) | 테스트·형식 명세의 검증 범위 및 수학 성능 근거 교정 | [1차 자료](https://arxiv.org/abs/2402.03300) |
| [06-rlvr/03-deepseek-r1.mdx — DeepSeek-R1 심층 분석](../src/content/docs/06-rlvr/03-deepseek-r1.mdx) | v1 실험 수치·4단계·일반 과제 학습 보상 모델 교정 | [1차 자료](https://arxiv.org/abs/2501.12948) |
| [06-rlvr/04-rule-based-reward.mdx — 규칙 기반 보상 설계](../src/content/docs/06-rlvr/04-rule-based-reward.mdx) | 가중치 예시와 논문 설정 구분 | [1차 자료](https://arxiv.org/abs/2501.12948) |
| [06-rlvr/05-rlvr-scaling.mdx — RLVR의 스케일링과 일반화](../src/content/docs/06-rlvr/05-rlvr-scaling.mdx) | 일반화 보장 제거, RLVE 환경 다양성과 검증 조건 교정 | [1차 자료](https://arxiv.org/abs/2511.07317) |
| [06-rlvr/06-curriculum-rl.mdx — 커리큘럼 강화학습](../src/content/docs/06-rlvr/06-curriculum-rl.mdx) | SEC의 TD 신호와 교육용 MAB 예제 구분 | [1차 자료](https://arxiv.org/abs/2505.14970) |
| [07-code-rl/01-code-rl-basics.mdx — 코드 RL의 기초](../src/content/docs/07-code-rl/01-code-rl-basics.mdx) | 허구 비교 수치 제거, 실행 검증 범위 보강 | [1차 자료](https://arxiv.org/abs/2207.01780) |
| [07-code-rl/02-stepcoder-rlef.mdx — StepCoder와 RLEF](../src/content/docs/07-code-rl/02-stepcoder-rlef.mdx) | 정답 접두사 커리큘럼·미실행 코드 마스크·반복 피드백 교정 | [1차 자료](https://arxiv.org/abs/2402.01391) |
| [07-code-rl/03-process-reward-code.mdx — 코드를 위한 Process Reward](../src/content/docs/07-code-rl/03-process-reward-code.mdx) | PSPO/ThinkPRM의 실제 목적·생성형 과정 검증 구분 | [1차 자료](https://arxiv.org/abs/2504.16828) |
| [07-code-rl/04-acemath-rl.mdx — AceMath-RL — 수학 추론 모델의 순수 RL](../src/content/docs/07-code-rl/04-acemath-rl.mdx) | 정확한 AceMath 출처·학습된 검증기·실험 해석 교정 | [1차 자료](https://arxiv.org/abs/2412.15084) |
| [07-code-rl/05-open-source-reasoning.mdx — 코드 RL과 저장소 수준 평가](../src/content/docs/07-code-rl/05-open-source-reasoning.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://openreview.net/forum?id=VTF8yNQM66) |
| [08-vision-rl/01-vl-rl-intro.mdx — 멀티모달 LLM의 RL 적용](../src/content/docs/08-vision-rl/01-vl-rl-intro.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/2304.08485) |
| [08-vision-rl/02-vision-rlvr.mdx — Vision RLVR — 시각적 검증 가능 보상](../src/content/docs/08-vision-rl/02-vision-rlvr.mdx) | 행동 토큰·IoU/precision·관측 근거 검증 교정 | [1차 자료](https://openreview.net/forum?id=jpiSagi8aV) |
| [08-vision-rl/03-rlsd.mdx — 자기 개선, 과정 보상과 컴퓨터 사용](../src/content/docs/08-vision-rl/03-rlsd.mdx) | 기초 설명 유지; 인용 제목·저자 및 기존 설명의 조건 검토 | [1차 자료](https://arxiv.org/abs/2404.07972) |
| [08-vision-rl/04-multimodal-rlhf.mdx — 멀티모달 RLHF](../src/content/docs/08-vision-rl/04-multimodal-rlhf.mdx) | Fact-RLHF 조건·RLHF-V·생성형 보상 모델 구분 | [1차 자료](https://arxiv.org/abs/2309.14525) |
| [08-vision-rl/05-rlaif-v-critic.mdx — RLAIF-V와 LLaVA-Critic](../src/content/docs/08-vision-rl/05-rlaif-v-critic.mdx) | 비평 모델과 답변 모델·실제 기반 모델 구분 | [1차 자료](https://arxiv.org/abs/2405.17220) |
| [08-vision-rl/06-visual-reasoning.mdx — Visual Reasoning 강화](../src/content/docs/08-vision-rl/06-visual-reasoning.mdx) | CoT-VLA 출처·시각적 근거·연속 표현의 행동 의미 교정 | [1차 자료](https://arxiv.org/abs/2510.23925) |
| [08-vision-rl/07-diffusion-rl.mdx — RL for Diffusion Models](../src/content/docs/08-vision-rl/07-diffusion-rl.mdx) | DDPO 다음 잠재 상태 행동·DPPO·DRIFT 출처 교정 | [1차 자료](https://arxiv.org/abs/2305.13301) |
| [09-agent-rl/01-agent-rl-paradigm.mdx — LLM 에이전트와 RL](../src/content/docs/09-agent-rl/01-agent-rl-paradigm.mdx) | SFT 한계의 과장 제거, Reflexion 텍스트 메모리와 가중치 학습 구분 | [1차 자료](https://arxiv.org/abs/2210.03629) |
| [09-agent-rl/02-web-agent-rl.mdx — 웹 에이전트 RL](../src/content/docs/09-agent-rl/02-web-agent-rl.mdx) | WebArena-Lite·DigiRL 조건과 결과 출처 교정 | [1차 자료](https://arxiv.org/abs/2411.02337) |
| [09-agent-rl/03-tool-calling-rl.mdx — RL with Tool Calling](../src/content/docs/09-agent-rl/03-tool-calling-rl.mdx) | ReTool 조건·RLFactory 실제 저장소·도구 실패 궤적 예제 보강 | [1차 자료](https://arxiv.org/abs/2504.11536) |
| [09-agent-rl/04-multi-turn-rl.mdx — 멀티턴 RL](../src/content/docs/09-agent-rl/04-multi-turn-rl.mdx) | LMRL Gym/REFUEL·후속 턴 보상과 신용 할당 구분 | [1차 자료](https://arxiv.org/abs/2311.18232) |
| [09-agent-rl/05-agentrl-framework.mdx — 에이전트 RL 시스템: RAGEN과 비동기 학습](../src/content/docs/09-agent-rl/05-agentrl-framework.mdx) | RAGEN의 탐색·관찰·정책 최신성 검사 보강 | [1차 자료](https://arxiv.org/abs/2504.20073) |
| [09-agent-rl/06-multi-agent-rl.mdx — 멀티 에이전트 RL](../src/content/docs/09-agent-rl/06-multi-agent-rl.mdx) | MARFT/MAGRPO 실제 방식·확장 비용·팀 기여 추정 구분 | [1차 자료](https://arxiv.org/abs/2504.16129) |
| [10-infrastructure/01-frameworks.mdx — RLHF 프레임워크 비교](../src/content/docs/10-infrastructure/01-frameworks.mdx) | OpenRLHF 2026/9 FlashREINFORCE·verl 0.9.1·ROLL·TRL 공식 설정 반영 | [1차 자료](https://arxiv.org/abs/2405.11143) |
| [10-infrastructure/02-distributed-training.mdx — 분산 학습과 최적화](../src/content/docs/10-infrastructure/02-distributed-training.mdx) | 가중치만의 메모리와 전체 학습 비용·병렬 확장 조건 구분 | [1차 자료](https://github.com/volcengine/verl) |
| [10-infrastructure/03-bon-inference.mdx — Best-of-N 샘플링과 추론 최적화](../src/content/docs/10-infrastructure/03-bon-inference.mdx) | 독립 성공 확률 수치·선택기 한계·MBR/SWIFT 조건 교정 | [1차 자료](https://arxiv.org/abs/2404.01054) |
| [11-safety-future/01-safety-alignment.mdx — RL 기반 안전 정렬](../src/content/docs/11-safety-future/01-safety-alignment.mdx) | SIRL 엔트로피 보상·MTSA 실험 조건과 보장 구분 | [1차 자료](https://arxiv.org/abs/2505.17147) |
| [11-safety-future/02-scalable-oversight.mdx — Scalable Oversight](../src/content/docs/11-safety-future/02-scalable-oversight.mdx) | ASD·상보적 지식 발산·능력 격차·NSO 구분 | [1차 자료](https://arxiv.org/abs/2407.04622) |
| [11-safety-future/03-open-problems.mdx — 열린 문제와 미래 전망](../src/content/docs/11-safety-future/03-open-problems.mdx) | pass@1/pass@k와 생성/선택 능력의 미해결 조건 교정 | [1차 자료](https://arxiv.org/abs/2507.13158) |

홈은 학습 순서·2026-10-05 검토 범위와 퀴즈 안내를 보강했다. README에는 이 감사 문서를 연결했다. 콘텐츠 스키마와 안정적인 학습 컴포넌트 구조는 유지했다. Quiz fetch의 BASE_URL 끝 슬래시를 정규화해 실제 배포 경로 아래 JSON을 가져오도록 수정하고, 11개 섹션의 마지막 장에 해당 퀴즈를 연결했다.

## 검증과 한계

- `pnpm check:docs`: 통과. 기존 Tier A 12개 문서의 인용·표기·직관 검사이며 전체 60개 장에 대한 자동 증명은 아니다.
- `pnpm verify:scripts`: 통과. 기존 검사 스크립트의 통과/실패 fixture 검증.
- `python3 scripts/verify-content-audit.py`: 60개 장의 1,500자 이상 본문·시각자료, 실행용 Python 블록 구문, 11개 퀴즈 연결·132문항의 선택지/정답 인덱스·설명 검사 및 수정한 수치 회귀 예제 통과.
- 수치 회귀에는 양수·음수 어드밴티지 클리핑, 종료 상태 가치, 시퀀스 비율의 길이 정규화, 음수 표본 로그비와 양수 기대 KL, 응답/토큰 집계, 독립 샘플 Best-of-N, 유한 SimPO 마진의 양수 손실을 포함한다. 교육용 의사코드는 실행 API와 구분했다. DAPO의 본문 Python 예제는 실제로 실행하여 세 클리핑 assertion도 확인했다.
- `pnpm build`: 62개 정적 페이지 생성 통과. Markdown 설정과 Node module.register의 deprecation, 큰 번들 경고가 남아 있으며 실패는 아니다. 기존 gfm 명시 설정은 현재 MDX 렌더링 수정을 위해 유지했다.
- `git diff --check`: 통과.

실제 GPU 학습·유료 API 호출·모든 논문의 결과 재현은 수행하지 않았다. 수치 fixture와 소스 대조는 이 교육 자료의 예제·설명 오류를 검증하며 원 논문의 일반화 주장을 입증하지 않는다. 웹 브라우저에서의 퀴즈 로딩과 제출 동작은 전체 사이트 검토 단계에서 추가 확인한다. 새로운 배포는 수행하지 않았다.
