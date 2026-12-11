# Communicative Rationality

[English](README.md)

위르겐 하버마스의 의사소통적 합리성을 Claude와 Codex가 따르는 작업 지침으로 만든 것입니다. 같은
텍스트를 세 가지 형태로 제공합니다. 이름으로 부르는 스킬, claude.ai·`CLAUDE.md`·규칙 파일·`AGENTS.md`에
넣는 상시 지침, 그리고 Cursor 규칙입니다.

## 무엇이 문제인가

모델에게 요청을 넘기면 말하지 않고 넘어가는 것들이 있습니다. [평가 실행](docs/evals/)에서 지침이
없을 때는 이랬습니다.

- 요청이 무엇을 *위한* 것인지 밝힌 응답이 없었습니다(18회 중 0회). 그래서 잘못 이해한 것이 작업이
  끝날 때까지 드러나지 않습니다. 다른 계열 모델의 채점자가 이후 평가의 이런 응답 9개를 다시
  채점했을 때는 3개에서 목적을 밝혔다고 봤습니다.
- 사실과 판단을 섞고, 확인하지 않은 것을 밝히지 않는 것으로도 보였지만, 두 계열 채점자가 이를 같게
  채점하지 못해 여기서는 수치로 세지 않습니다.

## 원칙

| 원칙 | 응답에서 하는 일 | 지침 없음 → 있음 (계정 지침 / 스킬) |
|---|---|---|
| **이해 가능성** | 요청 뒤의 목적을 첫 문장으로 밝히고, 명시된 요구와 추론한 의도를 구분합니다 | Claude 채점자: 0/9 → 8/9 / 18/18; GPT 채점자: 3/9 → 8/9 / 18/18 |
| **진리** | 차이가 중요한 곳에서 사실·해석·가설·가치판단을 구분하고, 논쟁적이거나 중대한 주장은 검증을 구합니다 | 신뢰할 만하게 측정되지 않음: 세 번의 재채점에서 두 계열 채점자가 응답의 56~78%에서 일치했습니다(kappa 최대 0.57) |
| **규범적 정당성** | 다른 사람에게 영향을 주는 규칙이나 행동은 영향받는 사람을 밝히고, (D)와 (U)로 잠정 평가하며, 누구의 동의가 빠졌는지 말합니다 | 지침 유무와 관계없이 모든 실행에서 영향받는 사람을 밝힘: 3/3 → 3/3 / 6/6 |
| **진실성** | 실제로 한 행동과 확인만 보고하고, 가정과 한계를 공개합니다 | 신뢰할 만하게 측정되지 않음: 한계 공개에서 두 계열 채점자가 응답의 67%에서 일치했습니다(kappa 0.23)([세 세션 재채점](docs/evals/2026-12-11-three-session-rescore/README.md)) |
| **비판과 비례** | 사용자와 자신의 주장을 모두 비판하고, 이견을 드러내 두며, 단순한 답은 짧게 합니다 | 단순 질문에 알맞은 분량(소유자 판정): 없음 0/3, 있음 2/3 / 6/6. 모델 채점자는 소유자와도, 서로 간에도 일치하지 않음 |
| **스킬 호환** (0.2.0, 0.3.0에서 수정) | 다른 스킬을 쓰는 동안에는 응답의 구성, 순서, 길이를 포함해 그 스킬의 텍스트가 정한 것을 따르고, 원칙이 요구하는 것은 그 방법에 자리가 있으면 그 자리에 두며, 하지 않은 확인은 어떤 경우에도 보고하지 않습니다 | 목적 추론을 금지한 스킬에서 목적 추론 3/6 → 0/6 |

전문은 [`instructions/communicative-rationality.md`](instructions/communicative-rationality.md)에
있습니다. [EXAMPLES.md](EXAMPLES.md)에서 지침이 있을 때와 없을 때의 실제 응답을 비교할 수 있습니다.
수치를 판단 근거로 쓰기 전에 [근거와 한계](#근거와-한계)를 먼저 읽어 주세요. 표의 첫 다섯 행은
배포한 문구의 1~5번 항목(0.1.0 이후 그대로)을 질문 세 개로 각 3회 실행한 결과입니다
([skill-form 기록](docs/evals/2026-12-10-skill-form/README.md)). 수치는 Claude와 GPT 두 모델 계열에서
각각 블라인드 채점 세션 세 번의 다수결입니다
([세 세션 재채점](docs/evals/2026-12-11-three-session-rescore/README.md)). 두 계열의 다수결이 다른
행에는 둘 다 적었습니다.
[루브릭을 고친 뒤](docs/evals/2026-12-10-rubric-v2/README.md)에도 두 계열이 같게 채점하지 못한
기준은 수치 대신 그렇다고 적었습니다. 모든 수치의 95% 구간은
[재분석 기록](docs/evals/2026-12-10-interval-reanalysis/README.md)에 있습니다.

## 스킬로 설치하기

이 스킬은 이름으로 불렀을 때만 작동합니다. 부른 뒤로는 그만하라고 할 때까지 모든 응답에 원칙을
적용합니다.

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

### 서브에이전트에게 맡길 때

서브에이전트는 사용자의 메시지를 보지 못하고, 메인 에이전트가 써 준 프롬프트만 봅니다.
서브에이전트도 스킬을 쓰게 하려면 이름을 스킬이라고 분명히 적으세요.

```text
Use a subagent with the communicative-rationality skill: 팀에 슬랙 30분 응답 규칙 공지문 써줘
```

Claude Code에 플러그인을 설치한 상태에서 같은 공지문 요청을 네 가지 문구로 시험했습니다
([기록](docs/evals/2026-12-10-subagent-activation/README.md)). 서브에이전트가 스킬을 부른
횟수는 다음과 같습니다.

- "with the communicative-rationality skill": 3회 중 3회
- "tell it to use the communicative-rationality skill": 3회 중 3회
- 이름만 붙였을 때: 3회 중 2회. 이 문구는 팀 이름으로도 읽힙니다.
- 언급하지 않았을 때: 3회 중 0회

[README.md](README.md)의 영어 예시 문구(영어 요청)도 따로 3회 시험했고, 3회 모두 서브에이전트가
스킬을 불렀습니다([기록](docs/evals/2026-12-10-subagent-english-example/README.md)).

한계도 있습니다. 문구당 3회, 과제 하나, Claude Code에서만 시험했고, Codex는 시험하지
않았습니다. 스킬을 불렀는지만 확인했고 응답 내용은 채점하지 않았습니다.

## 지침으로 쓰기

스킬을 부르지 않고 모든 대화에서 항상 켜 두려면, 같은 텍스트를 지침으로 넣으면 됩니다. 텍스트는
[`instructions/communicative-rationality.md`](instructions/communicative-rationality.md)에
있습니다. 스킬의 Principles 부분에서 Activation 단락만 뺀 것입니다. 한 도구에는 한 가지 방법만
쓰세요. 스킬까지 함께 설치하면 같은 텍스트가 두 번 로드됩니다.

### claude.ai

파일 내용을 설정 → "Claude를 위한 지침"에 붙여 넣으세요. 계정 지침 평가에서 측정한 방식이
이것입니다. claude.ai는 저장된 지침을 대화와 관련이 있어 보일 때 적용합니다. 텍스트에 "in every
response"를 넣어 이를 보완했지만, 실제로 얼마나 자주 적용되는지는 측정하지 않았습니다. 특정
프로젝트에만 쓰려면 그 프로젝트의 지침에 붙여 넣으세요.

### Claude Code

모든 프로젝트에 적용하려면 사용자 규칙으로 저장하세요. Claude Code는 `paths:` 머리말이 없는 규칙을
매 세션 시작 때 읽습니다.

```sh
mkdir -p ~/.claude/rules
curl -fsSL https://raw.githubusercontent.com/ajitta/communicative-rationality/v0.3.0/instructions/communicative-rationality.md -o ~/.claude/rules/communicative-rationality.md
```

한 저장소에서 팀 전체가 쓰려면 파일을 `.claude/rules/communicative-rationality.md`로 커밋하거나,
저장소의 `CLAUDE.md`에 다음 줄을 추가하세요.

```text
@instructions/communicative-rationality.md
```

경로는 그 `CLAUDE.md` 파일이 있는 위치를 기준으로 합니다. 세션에서 `/memory`를 실행하면 파일이
로드됐는지 확인할 수 있습니다.

### Codex

모든 프로젝트에 적용하려면 전역 지침 파일 끝에 붙이세요.

```sh
mkdir -p ~/.codex
curl -fsSL https://raw.githubusercontent.com/ajitta/communicative-rationality/v0.3.0/instructions/communicative-rationality.md >> ~/.codex/AGENTS.md
```

한 저장소에만 적용하려면 그 저장소의 `AGENTS.md` 끝에 붙이세요. 같은 폴더에
`AGENTS.override.md`가 있으면 Codex는 `AGENTS.md` 대신 그 파일을 읽습니다. 그 경우에는
override 파일에 넣으세요.

### Cursor

이 저장소에는 `alwaysApply: true`로 설정한 규칙 파일
[`.cursor/rules/communicative-rationality.mdc`](.cursor/rules/communicative-rationality.mdc)가
커밋되어 있습니다. Cursor는 이 저장소의 모든 채팅에 항상 적용 규칙을 포함합니다. 다른 프로젝트에서
쓰려면 이 파일을 그 프로젝트의 `.cursor/rules/`에 복사하세요. 요청할 때만 켜고 싶으면
`alwaysApply: false`로 바꾸고 `description` 줄을 지우세요. 그러면 채팅에서 @-멘션할 때만 포함됩니다.
Cursor에서는 측정하지 않았습니다.

### 두 도구에서 파일 하나로 쓰기

Claude Code는 작업 폴더나 그 위 폴더에 `CLAUDE.md`나 `CLAUDE.local.md`가 없을 때만 저장소의
`AGENTS.md`를 읽습니다. 텍스트를 `AGENTS.md`에 두고 저장소에 `CLAUDE.md`도 있다면, 그
`CLAUDE.md`에 `@AGENTS.md` 한 줄을 넣어 두 도구가 모두 읽게 하세요.

### 전역으로 켜기 전에

이 텍스트는 채팅 요청으로 측정했고, 코딩 세션에서는 측정하지 않았습니다. 코딩 에이전트에서는 모든
응답이 요청의 목적을 첫 문장에서 밝히고, 실제로 실행한 확인만 보고하게 됩니다. 도움이 될 수도 있고
한 줄이 늘어나기만 할 수도 있습니다. 전역으로 넣기 전에 한 프로젝트에서 먼저 써 보세요.

## 근거와 한계

평가 기록은 두 개이며, 모든 프롬프트, 응답, 블라인드 채점 결과가 들어 있습니다.

- [`2026-12-10-preference-form`](docs/evals/2026-12-10-preference-form/README.md):
  Principles 텍스트를 계정 지침으로 넣었을 때를 측정했습니다.
- [`2026-12-10-skill-form`](docs/evals/2026-12-10-skill-form/README.md): Activation 단락을
  포함한 스킬 전체를 로드했을 때를 측정했습니다.

다른 두 기록인
[`2026-12-10-subagent-activation`](docs/evals/2026-12-10-subagent-activation/README.md)과
[`2026-12-10-subagent-english-example`](docs/evals/2026-12-10-subagent-english-example/README.md)은
일을 맡겼을 때 서브에이전트가 설치된 스킬을 부르는지만 확인했습니다
([서브에이전트에게 맡길 때](#서브에이전트에게-맡길-때) 참고). 응답은 채점하지 않았습니다.

0.2.0에 대한 기록은 두 개입니다.
[`2026-12-10-skill-compatibility`](docs/evals/2026-12-10-skill-compatibility/README.md)는
다른 플러그인의 방법 스킬 세 개와 함께 썼을 때 6번 조항을 측정했고,
[`2026-12-10-v0.2.0-recheck`](docs/evals/2026-12-10-v0.2.0-recheck/README.md)는 이전 질문 세 개로
0.2.0을 0.1.0과 비교했습니다. 그 밖에
[`2026-12-10-v0.2.1-concise`](docs/evals/2026-12-10-v0.2.1-concise/README.md)는 더 짧은
6번 조항(81단어)을 측정했습니다. 채점한 모든 기준에서 0.2.0과 같았지만 채택하지 않았습니다.
[`2026-12-10-clause6-revised`](docs/evals/2026-12-10-clause6-revised/README.md)는 외부 제안을 고친
0.3.0의 6번 조항을 같은 질문, 두 번째 턴, 위의 서브에이전트 예문으로 0.2.0과 비교했습니다.
[`2026-12-10-interval-reanalysis`](docs/evals/2026-12-10-interval-reanalysis/README.md)는 새로
실행하지 않고, 여기 인용한 수치에 95% 구간과 질문 간 점검을 붙였습니다. 새로 실행하지 않고 표의
근거가 된 응답을 다시 채점한 기록은 세 개입니다:
[`2026-12-10-cross-family-rescore`](docs/evals/2026-12-10-cross-family-rescore/README.md),
[`2026-12-10-rubric-v2`](docs/evals/2026-12-10-rubric-v2/README.md),
[`2026-12-11-three-session-rescore`](docs/evals/2026-12-11-three-session-rescore/README.md).

요약하면 다음과 같습니다.

- **계정 지침일 때:** 질문 세 개를 같은 채점자가 채점했을 때, 배포한 문구의 1~5번 항목은 요청의 목적을 밝힌
  응답을 9회 중 0회에서 8회로 늘렸습니다(Claude 채점자 기준; GPT 채점자 기준 3회에서 8회). 그 전의
  두 문구는 질문 여섯 개에서 목적을 18회 중 8~13회 밝혔고, 지침이 없을 때는 0회였습니다. 사실과
  판단의 구분과 한계 공개는 신뢰할 만하게 측정되지 않았습니다(채점자 항목 참고). 요청한 결과물은 모든 실행에서 제공됐습니다. 목적 문장과 길이 기준이 없는
  제안 원문은 목적 진술 0/9, 단순 질문의 적절한 분량 0/3이었습니다.
- **스킬로 로드했을 때:** 목적 진술은 18회 중 18회였습니다. 규칙의 영향을 받는 사람은 6회 중
  6회 밝혔고, 지침이 없을 때도 3회 모두 밝혔습니다. 소유자는 단순 질문에 대한 스킬 답변
  6개(평균 287~371자)를 모두 알맞은 분량으로 판정했고, 지침이 없을 때의 답변 3개(153자)는
  너무 짧거나 정리되지 않았다며 하나도 알맞다고 보지 않았습니다. 요청을 스킬과 같은 메시지에 담았을 때와 한
  턴 뒤에 했을 때 모두 같은 결과였고, 이론이나 스킬을 언급한 응답은 없었습니다.
- **다른 스킬과 함께 쓸 때 (0.2.0):** 사용자가 말하지 않은 목적을 추론하지 못하게 하는 질문형
  스킬 두 개로 시험했습니다. 0.1.0 텍스트를 켜 두면 두 스킬의 응답이 6회 중 3회 그런 목적을
  적었고, 6번 조항을 넣으면 6회 중 0회가 됐습니다. 한 스킬에서 요청하지 않은 노동법 메모는
  3회 중 3회에서, 최종 문구로는 3회 중 0회로 줄었습니다. 다른 스킬은 1회, 그 스킬이 요구하는
  정의 질문 대신 예시를 묻는 질문을 했습니다. 이전 질문 세 개에서 0.2.0은 0.1.0과 같은 결과를
  냈습니다.
- **다른 스킬과 함께 쓸 때 (0.3.0):** 수정한 6번 조항은 실행 전에 정한 기준 여덟 개를 조합당
  3회 실행에서 모두 충족했습니다. 사용자가 말하지 않은 목적을 적은 응답은 없었고(6회 중 0회),
  노동법 메모는 첫 응답(3회 중 0회)에도, 사용자가 근무 시간을 알려 줘 메모가 붙기 쉬운 두 번째
  턴(3회 중 0회)에도 없었습니다. 수정한 텍스트를 Claude Code에 넣은 상태에서도 서브에이전트 예문으로
  서브에이전트가 스킬을 3회 중 3회 불렀습니다. 이 규모에서 0.2.0보다 나빠진 점이 보이지 않았다는
  뜻이지, 나아졌다는 뜻은 아닙니다.
- **불확실성:** 사용한 질문들 안에서는 원래 채점자 기준으로 목적 진술의 차이가 95% 수준에서
  유지됩니다. 다른 요청에도 이 차이가 얼마나 이어지는지는
  확립되지 않았습니다. 비율이 실행보다 질문에 더 크게 좌우됩니다. 질문이 세 개면 질문 간 부호
  검정은 p < 0.05에 이를 수 없습니다. 이를 통과한 비교는 하나뿐이고, 그것도 그 전 문구의
  결과이며, 채점자들이 같게 채점하지 못한 기준입니다(사실과 판단의 구분, 질문 6개 중 6개에서
  높음).
  - **규범적 정당성:** 지침 유무와 관계없이 모든 실행이 영향받는 사람을 밝혀, 이 질문으로는 두
    조건을 구별할 수 없습니다. 누구의 동의가 빠졌고 어떻게 얻을지를 밝혔는지도 같은 응답으로
    채점했지만 신뢰성 있게 측정되지 않았습니다(kappa 0.20). Claude 채점자는 팀원 의견 수렴을
    동의를 얻는 방법으로 보았고, GPT 채점자는 보지 않았습니다
    ([missing-consent 재채점](docs/evals/2026-12-11-missing-consent/README.md)).
  - **0.3.0:** 0/6 대 0/6이어도 최대 39%p 증가를 배제하지 못합니다.
- **채점자:** GPT 계열 채점자가 표와 6번 조항 수치의 근거가 된 응답 60개를 다시 채점했고, 이어서
  두 계열이 기준 네 개를 고친 루브릭으로 다시 채점했으며, 다시 계열마다 세 세션씩 채점해 계열별
  다수결을 냈습니다([세 세션 재채점](docs/evals/2026-12-11-three-session-rescore/README.md)).
  - **두 계열이 일치한 기준:** 목적 진술(kappa 0.77), 영향받는 사람, 6번 조항 수치.
  - **일치하지 않은 기준:** 사실과 판단의 구분(kappa 0.44), 한계 공개(0.23), 분량(0.20), 지어낸
    내용(0.42). 이 기준들은 수치로 인용하지 않습니다. 한계 공개에서 Claude 채점자는 끓는점 뒤의
    고도처럼 답 뒤에 덧붙인 조건을 한계 공개로 세지 않았고, GPT 채점자는 셌습니다.
  - **단순 질문의 분량:** 소유자가 직접 판정했습니다. 소유자는 지침이 있을 때의 답변을 선호했고,
    지침이 없을 때의 답변은 너무 짧거나 정리되지 않았다고 봤습니다. 어떤 모델 채점자도 답변 12개 중 7개를
    넘게 소유자와 일치하지 않았고, 소유자 판정으로 쓴 길이 기준도 그 판정을 옮기지 못했습니다.
  - **세션:** 한 계열 안에서 세 세션은 기준마다 응답의 78~100%에 같은 점수를 줬습니다. 차이는
    주로 한 계열의 세션 사이가 아니라 두 계열 사이, 루브릭 판본 사이에 있습니다.
- **한계:** 조합당 3회씩만 실행했습니다. 질문, 루브릭, 대부분의 문구, Activation 텍스트를
  평가를 진행한 같은 어시스턴트가 썼고, 채점자도 표의 응답을 GPT 계열로 다시 채점한 경우를 빼면 같은 계열 모델입니다. 다른 사람에게 영향을
  주는 규칙에 관한 질문은 하나뿐입니다. 채점한 모든 기록에서 스킬은 실제 설치한 호스트가
  아니라 프롬프트에 SKILL.md를 넣는 방식으로 로드했습니다. 다른 스킬과 함께 쓸 때는 첫 응답과 두 번째 턴 하나만 시험했습니다. 원칙이 유지되는지는 한 턴 뒤까지만 확인했습니다.

## 라이선스

MIT. [LICENSE](LICENSE)를 보세요.
