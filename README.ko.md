# Communicative Rationality

[English](README.md)

위르겐 하버마스의 의사소통적 합리성을 응답마다 적용하는 Claude Code·Codex 스킬입니다.
스킬을 부른 때부터 그만하라고 할 때까지 적용되며, 그동안 각 응답은 다음을 지킵니다.

- 요청 뒤에 있는 목적을 첫 문장에서 한 문장으로 밝힙니다.
- 차이가 중요한 곳에서는 사실, 해석, 가설, 가치판단을 구분합니다.
- 다른 사람에게 영향을 주는 규칙이나 행동은 담론 원칙 (D)와 보편화 원칙 (U)로 검토하고,
  그 결과를 합의가 아니라 잠정 평가로 다룹니다.
- 실제로 한 행동과 실제로 한 확인만 보고합니다.
- 해소되지 않은 이견은 설득이나 근거 없는 양보로 덮지 않고 드러내 둡니다.
- 답변 길이를 과제에 맞춥니다. 단순한 사실 질문에는 짧게 답합니다.

이름으로 불렀을 때만 작동하고, 스스로 로드되지는 않습니다.

## 설치

### Claude Code

```text
/plugin marketplace add ajitta/communicative-rationality
/plugin install communicative-rationality@communicative-rationality
```

새 세션을 연 뒤 이렇게 부릅니다.

```text
/communicative-rationality:communicative-rationality 팀에 슬랙 30분 내 응답 규칙을 도입하는 공지문 써줘.
```

### Codex

```sh
codex plugin marketplace add ajitta/communicative-rationality
codex plugin add communicative-rationality@communicative-rationality
```

새 세션에서는 이렇게 부릅니다.

```text
$communicative-rationality:communicative-rationality 팀에 슬랙 30분 내 응답 규칙을 도입하는 공지문 써줘.
```

요청 없이 스킬 이름만 부르면, 원칙이 켜졌다고 한 문장으로 확인하고 다음 메시지부터 적용합니다.

## 스킬로 쓸까, 계정 지침으로 쓸까

[`SKILL.md`](plugins/communicative-rationality/skills/communicative-rationality/SKILL.md)의
**Principles** 부분은 계정 지침으로도 그대로 쓸 수 있습니다. claude.ai에서는 설정 →
"Claude를 위한 지침"에 붙여 넣으면 됩니다. 계정 지침은 모든 대화에 적용되고, 스킬은 부른
대화에만 적용됩니다. 어디서나 적용하고 싶으면 지침으로, 필요할 때만 쓰거나 Claude Code와
Codex에서 쓰려면 스킬로 쓰세요.

## 근거와 한계

원칙 텍스트는 **계정 지침 형태로** 측정했고, 스킬 형태로는 측정하지 않았습니다. 모든 프롬프트,
응답, 블라인드 채점 결과는
[`docs/evals/2026-12-10-preference-form`](docs/evals/2026-12-10-preference-form/README.md)에
있습니다. 요약하면 다음과 같습니다.

- 지침이 없을 때와 비교하면, 지침을 넣었을 때 요청의 목적을 밝힌 응답이 18회 중 0회에서
  8~13회로, 사실과 판단을 구분한 응답이 0회에서 11~12회로, 한계를 공개한 응답이 7회에서
  18회로 늘었습니다. 요청한 결과물은 모든 실행에서 제공됐습니다.
- 최종 문구(통합안)는 9회 중 8회 목적을 밝혔고, 단순한 사실 질문에는 3회 모두 짧게
  답했습니다. 평균 329자로, 지침이 없을 때(153자)보다는 깁니다. 목적 문장과 길이 기준이 없는
  제안 원문은 둘 다 하지 못했습니다(0/9, 0/3).
- 조합당 3회씩만 실행했습니다. 질문, 루브릭, 대부분의 문구를 평가를 진행한 같은 어시스턴트가
  썼고, 채점자도 같은 계열 모델입니다. 다른 사람에게 영향을 주는 규칙에 관한 질문은 하나뿐입니다.

대화가 끝날 때까지 원칙을 유지하게 하는 **Activation** 단락은 측정하지 않았습니다. 스킬로
로드됐을 때 원칙이 어떻게 작동하는지도 아직 측정하지 않았습니다.

## 라이선스

MIT. [LICENSE](LICENSE)를 보세요.
