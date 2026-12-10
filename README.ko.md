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

평가 기록은 두 개이며, 모든 프롬프트, 응답, 블라인드 채점 결과가 들어 있습니다.

- [`2026-12-10-preference-form`](docs/evals/2026-12-10-preference-form/README.md):
  Principles 텍스트를 계정 지침으로 넣었을 때를 측정했습니다.
- [`2026-12-10-skill-form`](docs/evals/2026-12-10-skill-form/README.md): Activation 단락을
  포함한 스킬 전체를 로드했을 때를 측정했습니다.

요약하면 다음과 같습니다.

- **계정 지침일 때:** 지침이 없을 때와 비교하면, 요청의 목적을 밝힌 응답이 18회 중 0회에서
  8~13회로, 사실과 판단을 구분한 응답이 0회에서 11~12회로, 한계를 공개한 응답이 7회에서
  18회로 늘었습니다. 요청한 결과물은 모든 실행에서 제공됐습니다. 목적 문장과 길이 기준이 없는
  제안 원문은 목적 진술 0/9, 단순 질문의 적절한 분량 0/3이었습니다.
- **스킬로 로드했을 때:** 목적 진술은 18회 중 18회, 다른 사람에게 영향을 주는 규칙 처리는
  6회 중 6회였습니다. 단순 질문에는 6회 중 5회 적절한 분량으로 답했습니다. 평균 길이는
  287~371자로, 지침이 없을 때(153자)보다 깁니다. 요청을 스킬과 같은 메시지에 담았을 때와 한
  턴 뒤에 했을 때 모두 같은 결과였고, 이론이나 스킬을 언급한 응답은 없었습니다.
- **한계:** 조합당 3회씩만 실행했습니다. 질문, 루브릭, 대부분의 문구, Activation 텍스트를
  평가를 진행한 같은 어시스턴트가 썼고, 채점자도 같은 계열 모델입니다. 다른 사람에게 영향을
  주는 규칙에 관한 질문은 하나뿐입니다. 스킬은 실제 설치한 호스트가 아니라 프롬프트에
  SKILL.md를 넣는 방식으로 로드했습니다. 원칙이 유지되는지는 한 턴 뒤까지만 확인했습니다.

## 라이선스

MIT. [LICENSE](LICENSE)를 보세요.
