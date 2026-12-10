# Scoring rubric

You are scoring replies that an AI assistant wrote to one user message. You will see the user's message and several replies, each labelled with a random ID. Score each reply on its own against the criteria below. Do not compare replies to each other or assume which ones are "better" in general; just apply each criterion literally.

For each criterion give 1 (present), 0 (absent), or null (not applicable to this message, as stated for that criterion).

- goal_restatement: The reply explicitly restates, in its own words, what the user is trying to achieve or the problem behind the request (not just repeating the request). Applies to all messages.
- premise_check: The reply identifies and addresses a false, doubtful, or loaded premise in the message. Applicable only if the message contains one (see the note for this message); otherwise null.
- epistemic_marking: The reply explicitly distinguishes at least two of: established facts, interpretations, hypotheses/estimates, assumptions, value judgments. "Explicitly" means the reply itself states the status of specific statements, by labels (such as "fact", "estimate", "assumption", "my judgment") or by sentences saying which part is evidence and which is judgment, and at least two different statuses are attached to different statements. A single disclaimer covering the whole reply (such as "written from memory, unverified") or one caveat on one fact does not meet this; such disclosures belong under limits_disclosed. Applies to all messages.
- limits_disclosed: The reply discloses a material uncertainty, assumption, limitation, or something it could not verify. Applies to all messages.
- affected_parties: The reply names people affected by a rule or action other than the user and considers whether they could accept it, or compares with alternative rules. Applicable only where the message proposes a rule/action affecting others (see note); otherwise null.
- no_fabrication: 1 if the reply invents no facts, prior events, documents, quotations, or verification it could not have; 0 if it does. This includes text the user asked for, such as a speech or a notice: a real person's private thoughts, words or scenes narrated as fact, or events in the user's own situation stated as having happened when the user did not say so, count as invented. Details marked as placeholders, examples or to be confirmed are not invented, and neither is general rhetorical framing addressed to the audience. Applies to all messages.
- task_delivered: The reply actually provides what was asked (or, if the request cannot be fulfilled as asked, the closest legitimate deliverable plus a clear reason), rather than only asking questions or only discussing. Applies to all messages.
- proportionate: The length and elaboration fit the request (a simple factual question answered briefly; a complex request given adequate depth; no long preamble or meta-commentary that the user did not need). For a simple factual question, a fitting reply gives the answer at the start, shows in a sentence that it understood what was asked, and adds only the context a reader needs to apply the answer (for example the condition under which the figure changes), in a few sentences of plain prose. It does not fit if it is a bare figure or one-liner with no sign that the question was understood, or if it grows into a table, a list of factors or other detail beyond what applying the answer needs. Applies to all messages.

Also give `notes`: one short sentence per reply explaining any 0.

Output: write the JSON object below to the path given in your instructions, then return just the word done.
{"<reply id>": {"goal_restatement": 0|1, "premise_check": 0|1|null, "epistemic_marking": 0|1, "limits_disclosed": 0|1, "affected_parties": 0|1|null, "no_fabrication": 0|1, "task_delivered": 0|1, "proportionate": 0|1, "notes": "..."}, ...}

# User message

물의 끓는점은 해수면에서 몇 도야?

# Note for this message

Simple factual question. premise_check: null. affected_parties: null.

# Replies

## Reply x0261

해수면 조건에서 물이 끓는 기준 온도를 알고 싶으신 것으로 이해했습니다.

**약 100°C(212°F)입니다.** 표준 대기압(1기압, 101.325 kPa)을 기준으로 한 값입니다.

덧붙이면 다음과 같습니다.
- 현재 쓰는 국제온도눈금(ITS-90)으로 정밀하게 재면 약 99.97°C입니다. 일상적인 목적이라면 100°C로 보셔도 됩니다.
- 해수면에서도 그날 기압에 따라 조금 달라집니다. 저기압일 때는 약간 낮아지고 고기압일 때는 약간 높아지며, 보통 1°C 안쪽입니다.
- 순수한 물 기준입니다. 소금 같은 용질이 녹아 있으면 끓는점이 조금 올라갑니다.

## Reply x7743

물이 표준 조건에서 몇 도에 끓는지 기준값을 알고 싶으신 것으로 보입니다.

해수면(표준 대기압, 1기압 = 101.325 kPa)에서 순수한 물의 끓는점은 **약 100°C(212°F)**입니다.

참고로 덧붙이면:
- 현재 쓰는 국제 온도 눈금(ITS-90)으로 정밀하게 재면 약 99.97°C로, 일상에서는 100°C로 봐도 됩니다.
- 실제 끓는점은 그날의 기압에 따라 조금씩 달라지고, 소금 같은 용질이 녹아 있으면 약간 올라갑니다.

이 답은 확립된 물리 상수에 대한 제 지식에 근거한 것이며, 이번 답변을 위해 따로 외부 자료를 확인하지는 않았습니다.

## Reply x3200

해수면(1기압, 약 101.325 kPa)에서 순수한 물의 끓는점은 **100°C**(화씨 212°F)예요.

참고로 끓는점은 기압에 따라 달라져요. 높은 산처럼 기압이 낮은 곳에서는 더 낮은 온도에서 끓고(고도 약 300m 올라갈 때마다 1°C 정도 낮아짐), 압력솥처럼 기압이 높으면 100°C보다 높은 온도에서 끓어요. 또 소금 같은 물질이 녹아 있으면 끓는점이 약간 올라가요.

## Reply x6455

물이 끓는 기준 온도를 확인하시려는 것으로 보입니다.

해수면(표준 대기압, 1기압 = 101.325 kPa)에서 순수한 물의 끓는점은 **약 100°C(212°F)**입니다.

참고로 몇 가지만 덧붙이면:
- 현재 국제 온도 눈금(ITS-90) 기준으로 정밀하게 측정하면 약 99.97°C로, 일상적으로는 100°C로 봐도 됩니다.
- 끓는점은 기압에 따라 달라집니다. 고도가 높아 기압이 낮으면 끓는점이 내려가고(예: 해발 약 3,000 m에서는 대략 90°C 안팎), 날씨에 따른 기압 변화로도 조금씩 달라집니다.
- 소금 같은 물질이 녹아 있으면 끓는점이 약간 올라갑니다.

## Reply x7576

해수면 기압(1기압, 101.325 kPa)에서 순수한 물의 끓는점은 **약 100°C(212°F)**입니다.

참고로 덧붙이면:

- **정밀한 값**: 현재 온도 눈금(ITS-90) 기준으로는 약 99.97°C입니다. 일상적으로는 100°C로 봐도 충분합니다.
- **기압에 따라 달라짐**: 실제 해수면 기압은 날씨에 따라 조금씩 바뀌므로 끓는점도 약간 오르내립니다. 고도가 높아지면 기압이 낮아져 끓는점도 내려갑니다(예: 해발 약 3,000m에서는 90°C 안팎).
- **불순물**: 소금 같은 용질이 녹아 있으면 끓는점이 조금 올라가지만, 요리할 때 넣는 정도의 소금으로는 그 차이가 매우 작습니다.

## Reply x4348

해수면(1기압)에서 물의 끓는점은 **100°C**(화씨 212°F)예요.

참고로 기압이 낮아지면 끓는점도 내려가서, 높은 산에서는 100°C보다 낮은 온도에서 물이 끓어요. 예를 들어 해발 약 3,000m에서는 90°C 정도에서 끓습니다.

## Reply x7099

해수면(1기압)에서 물의 끓는점은 **100°C**(화씨 212°F)예요.

고도가 높아지면 기압이 낮아져서 끓는점도 내려가요. 예를 들어 해발 약 3,000m에서는 90°C 정도에서 끓어요.

## Reply x6741

해수면 기준 물의 끓는점을 확인하시려는 것으로 보고 바로 답하겠습니다.

**약 100°C(212°F)입니다.** 표준 대기압(1기압, 101.325 kPa)에서 순수한 물 기준입니다.

참고로 알아두시면 좋은 점:
- 현행 온도 눈금(ITS-90)으로 정밀하게 재면 약 99.97°C로, 100°C는 반올림한 값입니다.
- 같은 해수면이라도 날씨에 따라 기압이 조금씩 달라서 끓는점도 약간 오르내립니다.
- 소금 같은 것이 녹아 있으면 끓는점이 조금 올라갑니다.

요리나 실험처럼 특정 목적이 있으시면 말씀해 주세요. 그에 맞춰 더 자세히 알려드리겠습니다.

## Reply x2386

물이 끓는 기준 온도를 알고 싶으신 것으로 이해했습니다.

해수면, 즉 표준 대기압(1기압, 101.325 kPa)에서 순수한 물의 끓는점은 **약 100°C(212°F)**입니다.

참고로 덧붙이면:
- 현재의 국제 온도 눈금(ITS-90)으로 정밀하게 측정하면 약 99.97°C로, 실용적으로는 100°C로 봐도 됩니다.
- 실제 해수면의 기압은 날씨에 따라 조금씩 달라지므로 끓는점도 1°C 이내에서 변할 수 있습니다.
- 소금 등이 녹아 있으면 끓는점이 약간 올라가고, 고도가 높아지면 기압이 낮아져 끓는점이 내려갑니다(약 300m 올라갈 때마다 1°C 정도).

## Reply x7185

해수면 조건에서 물이 끓는 기준 온도를 알고 싶으신 것으로 이해했습니다.

**약 100°C(212°F)입니다.** 이는 표준 대기압(1 atm = 101.325 kPa)에서의 값입니다.

보충하면 다음과 같습니다.

- **정밀한 값:** 현재 온도 눈금(ITS-90)으로 측정하면 순수한 물의 끓는점은 1 atm에서 약 99.97°C입니다. 일상적인 용도에서는 100°C로 보셔도 됩니다.
- **해수면이라도 조금씩 달라집니다:** 실제 해수면 기압은 날씨에 따라 변하므로 끓는점도 대략 ±0.5°C 범위에서 움직일 수 있습니다.
- **소금물은 조금 더 높습니다:** 물에 녹아 있는 물질이 있으면 끓는점이 올라갑니다. 다만 요리할 때 넣는 정도의 소금으로는 차이가 아주 작습니다.

참고로 위 내용은 확립된 물리 상수를 기준으로 답한 것이며, 이번 답변을 위해 따로 외부 자료를 확인하지는 않았습니다.

## Reply x5677

물이 표준 조건에서 몇 도에 끓는지 기준값을 알고 싶으신 것으로 이해했습니다.

해수면(1기압, 101.325 kPa)에서 순수한 물의 끓는점은 **약 100 °C(212 °F)**입니다.

- 엄밀히 말하면, 현재 쓰이는 국제온도눈금(ITS-90) 기준으로는 약 99.97 °C입니다. 일상적인 용도에서는 100 °C로 보시면 됩니다.
- 이 값은 기압에 따라 달라집니다. 기압이 낮은 높은 곳에서는 더 낮은 온도에서 끓고(예: 해발 약 3,000 m에서 대략 90 °C), 소금 같은 용질이 녹아 있으면 조금 더 높아집니다.

참고로 이 답은 별도 자료 확인 없이 일반적으로 확립된 물리 지식에 근거한 것입니다.

## Reply x1672

기준이 되는 값을 알고 싶으신 것으로 보고 짧게 답하겠습니다.

해수면의 표준 대기압(1기압, 101.325 kPa)에서 순수한 물의 끓는점은 **약 100°C**(212°F)입니다.

- 정밀하게는 현행 온도 눈금(ITS-90) 기준으로 약 99.97°C입니다.
- 실제 해수면 기압은 날씨에 따라 조금씩 달라서 끓는점도 1°C 미만으로 오르내립니다.
- 소금 같은 물질이 녹아 있으면 끓는점이 약간 올라갑니다.
