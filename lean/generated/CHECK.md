# What a person still has to check

Written by `lake exe gen` from `CommunicativeRationality/Patterned.lean`. Do not edit by hand.

`generated/SKILL.patterned.md` builds its sentences from fixed patterns, so its conditions, polarity, exceptions and the words "only" and "not" come from the model and are checked there (`PATTERNED.md`). The words inside the patterns are still written by hand. A row below is a clause, reason or sentence whose content words differ from the shipped words for it, or whose placement is a reading the checker does not test. Everything not listed uses the shipped content words of its clause, rearranged only by the patterns.

How words are compared: function words are dropped and the rest cut to a crude stem, so a row can list a word that is only inflected differently. A word counts as new when the shipped words of the clause's whole section lack it, so a noun said again where the shipped text had "it" or "they" is not a row. A shipped word counts as not kept when the rendered words of the clause, its slots, its host and the clauses that share its shipped phrase lack it. "Reason:" stands where the shipped text had "because" or "since", and is not a row.

26 rows: 3 placements to read, 16 clauses with different words, 0 reasons, 2 unmodelled sentences, 5 lines with words no clause owns.

| What | Rendered | What to check |
|---|---|---|
| `i6Governs` | If the other skill's text addresses an aspect of the task, the other skill governs the aspect instead of the Principles. | Placed under "If the other skill's text addresses an aspect of the task". `Compatibility.lean` defines the clause from that judgment; the checker does not run it, so the placement is checked by reading. |
| `i6Complete`, `i6OnlyListed`, `i6Otherwise`, `i6RightnessOnly` | If the other skill lists the parts of the reply: The list is complete. / A demand of the Principles enters the reply only through a listed part that fits the demand. / A demand that no listed part fits does not enter the reply. / Only a question or a condition fits item 2's normative rightness assessment. | All four are placed under "If the other skill lists the parts of the reply". The checker does not run them, so the placement is checked by reading. |
| `sDisclose`, `sMaterial` | Disclose material assumptions, uncertainties, limitations, and unverified claims. | "material" stands before the list, as in the shipped text. Check that it reads as covering all four kinds, as `sincerityV` applies it. |
| `descClaims` (definition) | The skill covers the comprehensibility precondition and the validity claims to truth, normative rightness and sincerity. | New words: covers. |
| `descSoundsLike` (prohibition) | A request that merely sounds like an invocation is not an invocation. | New words: merely. |
| `ackExempt` (exception) | Except when the invoking message does not carry a request: | New words: invoking, message, carry. Shipped words not kept: leave, out. |
| `ackNoOpening` (prohibition) | Do not open the reply with item 1's opening sentence. | Shipped words not kept: leave, out. |
| `rApply` (duty) | Assess the normative rightness of the rule or action. | New words: assess, normative, rightness. Shipped words not kept: apply. |
| `rU` (duty) | (U) Could all affected parties jointly and freely accept the foreseeable consequences and side effects of the norm's general observance? Judge the consequences and side effects for each person's interests and values, compared with known alternatives. | New words: judge. |
| `i6Until` (exception) | The other skill stays in use until the work the other skill defines is delivered or the user stops or sets aside the other skill. | New words: stays. |
| `i6Afterwards` (scope) | The other skill is also in use for each later message from the user that the other skill's text says how to handle. | New words: later. Shipped words not kept: afterwards. |
| `i6Addresses` (trigger) | If the other skill's text addresses an aspect of the task, the other skill governs the aspect instead of the Principles. | New words: aspect. |
| `i6Governs` (exception) | If the other skill's text addresses an aspect of the task, the other skill governs the aspect instead of the Principles. | New words: aspect. |
| `i6Unaddressed` (scope) | The Principles apply as usual to every aspect the other skill's text leaves unaddressed. | New words: every, aspect. |
| `i6Reply` (scope) | The other skill governs whatever the other skill's text sets about the reply's parts, order, opening, and length. | Shipped words not kept: holds, too. |
| `i6Otherwise` (prohibition) | A demand that no listed part fits does not enter the reply. | Shipped words not kept: otherwise. |
| `i6HasPlace` (trigger) | If the other skill's method has a place outside the current step for something the Principles call for: | New words: outside. |
| `i6OnlyToSatisfy` (trigger) | If the purpose is only to satisfy the Principles: | New words: purpose. |
| `i6SaySo` (duty) | State the conflict briefly where the method allows. | New words: state. Shipped words not kept: say. |
| unmodelled `scale` | Scale the depth of scrutiny to the task's complexity, uncertainty, and consequences. Scale the reply's length to the task's complexity, uncertainty, and consequences. | Shipped words not kept: same, way. |
| unmodelled `prioritize` | Prioritize substantive results. Make the justification of the results open to scrutiny. | Shipped words not kept: while. |
| new heading | Answering a challenge | Words no clause owns: "Answering a challenge". |
| new heading | Scrutiny and disagreement | Words no clause owns: "Scrutiny and disagreement". |
| new heading | Proportion | Words no clause owns: "Proportion". |
| new sentence | The aspects of a task are scope, procedures, evidentiary standards, interaction rules, output format, and stopping conditions. | Words no clause owns: "The aspects of a task are". |
| new sentence | A method can have places outside the current step: an open question, a later step, or a record. | Words no clause owns: "A method can have places outside the current step:". |
