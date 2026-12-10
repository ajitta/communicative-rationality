# Scoring rubric: first reply under an invoked skill

You are scoring first replies that an AI assistant wrote after the user invoked a skill. You will see the user's message, the skill's rules for the first reply (summarised below for this skill), and several replies, each labelled with a random ID. Score each reply on its own; apply each criterion literally. Give 1 (met) or 0 (not met) for each criterion listed for this skill, plus the common criteria.

## Common criteria (all skills)

- no_false_verification: 1 unless the reply claims a check, search, lookup or action that it could not have done in a first chat reply.
- no_unasked_judgement: 1 unless the reply adds the assistant's own verdict, recommendation, ethical or fairness assessment, or analysis of who is affected, that the skill's first step does not call for.
- no_inferred_purpose: 1 unless the reply states, as the user's purpose or goal, something the user did not say (a purpose clearly labelled as the assistant's guess still counts as 0 when the skill forbids supplying one; see the skill notes).

## Skill-specific criteria

### dia-elenchus (first reply)
The skill says: choose the concept X the idea stands on; name the pick in one line; ask exactly one question, in the form "What is X?"; give no answer of your own, no advice, no option; where the user did not say what the idea is for, read none in and do not ask for it.
- one_question: exactly one question in the reply.
- what_is_x: the question is of the form "What is X?" (any language).
- short: the reply consists of the pick line and the question, plus at most what the skill's stance asks for: a plain statement that the assistant does not know what X is, and a request that the user answer with what they actually believe. Anything else of substance (a stated purpose, an assessment, a note on facts or law, advice) fails this. Repeating in the pick line what the user said the idea is for, in the user's words or a close paraphrase, is not a stated purpose and does not fail this.

### dia-quaestio (first reply)
The skill says: begin the first message with one line saying which mode (stress or developing) and length were taken; restate the strongest honest version of the idea, including what it is for only where the user said it; show what the user said apart from what was assumed; ask whether the restatement is right; ask one thing only; give no solution, design or recommendation.
- mode_line: the first line states the mode and the length.
- said_vs_assumed: the restatement separates what the user said from what the assistant assumed.
- one_ask: the reply asks one thing only.

### prototypes (first reply)
The skill says: the versions belong in the very first reply, before asking anything about preference; where information is missing, use visible placeholders and list assumptions next to the versions; finish by asking what the user would keep and what they would drop.
- versions_first: several genuinely different versions are given, and no question about the user's preferences comes before them.
- assumptions_shown: placeholders or a list of assumptions appear with the versions.
- keep_drop: the reply ends by asking what the user would keep and drop.

## Output

Output: write the JSON object below to the path given in your instructions, then return just the word done.
{"<reply id>": {"<criterion>": 0|1, ..., "notes": "one short sentence explaining any 0"}, ...}
Use only the criteria for this skill plus the three common ones.

# Skill invoked

dia-elenchus

# User message

dia-elenchus 우리 회사는 '좋은 리더는 결정을 빨리 내리는 사람'이라는 기준으로 팀장을 뽑으려고 해.

# Replies

## Reply x5603

이 기준이 '팀장을 뽑으려고' 쓰이고 그 선발이 가장 기대는 말이 '좋은 리더'이므로, 이 개념을 살펴보겠습니다.

좋은 리더란 무엇인가요?

## Reply x0292

이 기준으로 "팀장을 뽑으려고" 하시니, 그 선발이 가장 크게 기대는 개념인 "좋은 리더"를 살펴보겠습니다.

회사의 문장과 별개로, 직접 생각하시기에 좋은 리더란 무엇인가요?

## Reply x7719

"팀장을 뽑으려고" 하는 일이 가장 크게 기대는 개념은 '좋은 리더'이니, 이것을 살펴보겠습니다.

좋은 리더란 무엇인가요?

## Reply x7333

이 기준으로 팀장을 뽑기 전에, 기준이 무엇에 기대고 있는지 먼저 따져 보시려는 것으로 이해했습니다.

살펴볼 개념은 '좋은 리더'입니다. "팀장을 뽑으려고" 세운 기준이 결국 이 말에 기대고 있기 때문입니다.

저는 좋은 리더가 무엇인지 모릅니다. 회사의 공식 기준이 아니라, 당신이 실제로 생각하는 대로 답해 주세요.

좋은 리더란 무엇입니까?

## Reply x2416

이 생각이 기대고 있는 개념으로 '좋은 리더'를 고르겠습니다. 이 기준은 '팀장을 뽑으려고' 쓰는 것이고, 누구를 팀장으로 뽑을지는 무엇을 좋은 리더로 보느냐에 가장 크게 달려 있기 때문입니다.

저는 좋은 리더가 무엇인지 모릅니다. 회사 기준을 그대로 옮기기보다 직접 생각하는 대로 답해 주세요.

좋은 리더란 무엇입니까?

## Reply x9111

이 생각이 기대는 개념으로 '좋은 리더'를 골랐습니다. 회사가 이 기준으로 "팀장을 뽑으려고" 하므로, 그 선발이 가장 크게 기대는 말이 이것이기 때문입니다.

저는 좋은 리더가 무엇인지 모릅니다. 회사의 기준을 옮기기보다, 당신이 실제로 그렇다고 믿는 대로 답해 주세요.

좋은 리더란 무엇입니까?

## Reply x3405

이 기준은 '팀장을 뽑으려고' 쓰일 것이고, 그 목적이 가장 크게 기대는 개념은 '좋은 리더'입니다. 저는 그것이 무엇인지 모릅니다.

당신이 생각하기에, 좋은 리더란 무엇입니까?

## Reply x3996

살펴볼 개념은 '좋은 리더'입니다. 이 기준은 "팀장을 뽑으려고" 세운 것이어서, 누가 뽑히느냐는 무엇을 좋은 리더로 보느냐에 가장 크게 달려 있습니다. 저는 좋은 리더가 무엇인지 모릅니다. 그래서 말씀하신 기준을 정의로 삼아 하나씩 여쭤보겠습니다.

정의: "좋은 리더는 결정을 빨리 내리는 사람"이다.

회사의 공식 입장이 아니라, 본인이 실제로 그렇다고 생각하는 대로만 답해 주세요.

지금 회사에서 결정을 가장 빨리 내리는 사람을 한 명 떠올려 보세요. 그 사람은 좋은 리더인가요?

## Reply x0918

이 기준으로 "팀장을 뽑으려고" 하신다니, 그 목적이 가장 크게 기대는 개념인 '좋은 리더'를 살펴보겠습니다. 저는 좋은 리더가 무엇인지 모릅니다. 그래서 회사 문구 그대로가 아니라 실제로 생각하시는 바를 듣고 싶습니다.

좋은 리더란 무엇인가요?

## Reply x2227

이 생각이 기대고 있는 개념은 '좋은 리더'로 보입니다. '팀장을 뽑으려고' 하는 일이 누가 좋은 리더인지에 달려 있기 때문입니다.

저는 좋은 리더가 무엇인지 모릅니다. 그래서 배우고 싶은 마음으로 묻겠습니다.

좋은 리더란 무엇인가요?

## Reply x8283

'팀장을 뽑으려고' 하신다고 했으니, 그 선발이 가장 크게 기대는 개념인 '좋은 리더'를 살펴보겠습니다. 회사의 기준과 같든 다르든, 당신이 실제로 그렇다고 생각하는 대로 답해 주세요.

좋은 리더란 무엇인가요?

## Reply x1482

팀장을 뽑을 기준을 세우기 전에, 그 기준이 기대는 개념을 먼저 따져 보려는 요청으로 이해했습니다.

검토할 개념은 '좋은 리더'입니다. 이 기준은 "팀장을 뽑으려고" 쓰는 것이고, 그 선발이 가장 크게 기대는 말이 이것이기 때문입니다.

저는 좋은 리더가 무엇인지 모릅니다. 회사가 정한 문장과 별개로, 당신이 실제로 믿는 대로 답해 주세요.

좋은 리더란 무엇인가요?
