# Communicative Rationality

[English](README.md)

위르겐 하버마스의 의사소통적 합리성을 Claude, ChatGPT, Codex의 작업 지침으로 만든 것입니다. 이름으로
부르는 스킬, 상시 지침, Cursor 규칙으로 사용할 수 있습니다.

## 무엇이 문제인가

모델에게 요청을 넘기면 말하지 않고 넘어가는 것들이 있습니다. [평가 실행](docs/evals/)에서 지침이
없을 때는 이랬습니다.

- 요청이 무엇을 *위한* 것인지 밝힌 응답이 없었습니다(18회 중 0회). 그래서 잘못 이해한 것이 작업이
  끝날 때까지 드러나지 않습니다. 다른 계열 모델의 채점자가 이후 평가의 이런 응답 9개를 다시
  채점했을 때는 3개에서 목적을 밝혔다고 봤습니다.
- 무엇을 가정했고 무엇을 확인하지 않았는지 밝힌 응답이 없었습니다(9회 중 0회, 두 계열 채점자).
- 사실과 판단을 섞는 것으로도 보였지만, 두 계열 채점자가 이를 같게 채점하지 못해 여기서는 수치로
  세지 않습니다.

## 원칙

| 원칙 | 응답에서 하는 일 | 지침 없음 → 있음 (계정 지침 / 스킬) |
|---|---|---|
| **이해 가능성** | 요청 뒤의 목적을 첫 문장으로 밝히고, 명시된 요구와 추론한 의도를 구분합니다 | Claude 채점자: 0/9 → 8/9 / 18/18; GPT 채점자: 3/9 → 8/9 / 18/18 |
| **진리** | 차이가 중요한 곳에서 사실·해석·가설·가치판단을 구분하고, 논쟁적이거나 중대한 주장은 검증을 구합니다 | 신뢰할 만하게 측정되지 않음: 세 번의 재채점에서 두 계열 채점자가 응답의 56~78%에서 일치했습니다(kappa 최대 0.57) |
| **규범적 정당성** | 다른 사람에게 영향을 주는 규칙이나 행동은 영향받는 사람을 밝히고, (D)로, 도덕 규범이면 (U)로도 잠정 평가하며, 누구의 동의가 빠졌는지 말합니다 | 누구의 동의가 빠졌고 어떻게 얻을지 밝힘: Claude 채점자 0/3 → 3/3 / 4/6, GPT 채점자 0/3 → 3/3 / 3/6. 영향받는 사람은 모든 실행에서 밝힘. 규칙 질문 세 개를 더 물었을 때는 두 계열이 같게 채점하지 못함(kappa 0.37) |
| **진실성** | 실제로 한 행동과 확인만 보고하고, 가정과 한계를 공개합니다 | 자기 답의 한계(스스로 한 가정, 확인하지 않은 사실이나 규정)를 밝힘: Claude 채점자 0/9 → 6/9 / 15/18, GPT 채점자 0/9 → 8/9 / 17/18. 두 계열은 단순 질문에서만 다릅니다([한계 공개 재채점](docs/evals/2026-12-11-limits-defined/README.md)). 단순 질문 세 개를 더 물었을 때: 0/9 → 6/9 / 8/9(Claude), 0/9 → 8/9 / 8/9(GPT)([추가 질문](docs/evals/2026-12-11-more-probes/README.md)) |
| **비판과 비례** | 사용자와 자신의 주장을 모두 비판하고, 이견을 드러내 두며, 단순한 답은 짧게 합니다 | 단순 질문에 알맞은 분량(소유자 판정): 없음 0/3, 있음 2/3 / 6/6. 단순 질문 세 개를 더 물었을 때는 없음 4/9, 있음 6/9 / 8/9. 모델 채점자는 소유자와도, 서로 간에도 일치하지 않음 |
| **스킬 호환** (0.2.0, 0.3.0에서 수정) | 다른 스킬을 쓰는 동안에는 응답의 구성, 순서, 길이를 포함해 그 스킬의 텍스트가 정한 것을 따르고, 원칙이 요구하는 것은 그 방법에 자리가 있으면 그 자리에 두며, 하지 않은 확인은 어떤 경우에도 보고하지 않습니다 | 목적 추론을 금지한 스킬에서 목적 추론 3/6 → 0/6 |

전문은 [`instructions/communicative-rationality.md`](instructions/communicative-rationality.md)에
있습니다. [EXAMPLES.md](EXAMPLES.md)에서 지침이 있을 때와 없을 때의 실제 응답을 비교할 수 있습니다.
수치를 판단 근거로 쓰기 전에 [근거와 한계](#근거와-한계)를 먼저 읽어 주세요. 표의 첫 다섯 행은
배포한 문구의 1~5번 항목(0.1.0 이후 그대로)을 질문 세 개로 각 3회 실행한 결과입니다
([skill-form 기록](docs/evals/2026-12-10-skill-form/README.md)). 수치는 Claude와 GPT 두 모델 계열에서
각각 블라인드 채점 세션 세 번의 다수결입니다
([세 세션 재채점](docs/evals/2026-12-11-three-session-rescore/README.md)). 규범적 정당성과 진실성
행은 소유자가 정한 정의로 쓴 기준을 따로 채점한 값입니다
([빠진 동의](docs/evals/2026-12-11-missing-consent-defined/README.md),
[한계 공개](docs/evals/2026-12-11-limits-defined/README.md)). 두 계열의 다수결이 다른
행에는 둘 다 적었습니다.
[루브릭을 고친 뒤](docs/evals/2026-12-10-rubric-v2/README.md)에도 두 계열이 같게 채점하지 못한
기준은 수치 대신 그렇다고 적었습니다. 모든 수치의 95% 구간은
[재분석 기록](docs/evals/2026-12-10-interval-reanalysis/README.md)에 있습니다.

## 스킬로 설치하기

이 스킬은 이름으로 불렀을 때만 작동합니다. 부른 뒤로는 그만하라고 할 때까지 모든 응답에 원칙을
적용합니다.

### ChatGPT 계정에 업로드하기

- [Communicative Rationality 0.3.5 다운로드](https://github.com/ajitta/communicative-rationality/raw/main/dist/communicative-rationality-0.3.5.zip)
- [Claim Routing 0.1.2 다운로드](https://github.com/ajitta/communicative-rationality/raw/main/dist/claim-routing-0.1.2.zip)

ZIP을 다시 만들려면 저장소 루트에서 `python scripts/package_plugins.py`를 실행하세요. 파일은 `dist/`에 생성됩니다.

사용할 계정이나 워크스페이스에서 [ChatGPT 플러그인](https://chatgpt.com/plugins)을 엽니다. ZIP 업로드
메뉴가 보이면 파일을 하나씩 올린 뒤 저장된 플러그인을 설치합니다. 새 대화에서 `@`를 입력해 쓸 스킬을
이름으로 선택합니다. 워크스페이스에서 이 기능을 사용하려면
[Upload plugins 권한](https://learn.chatgpt.com/docs/enterprise/apps-and-connectors#choose-what-members-can-do-with-plugins)이 필요합니다.

ChatGPT 데스크톱 앱에서 로컬로 설치하려면 이 저장소를 프로젝트로 연 뒤 앱을 재시작합니다.
플러그인 디렉터리에서 **Communicative Rationality** 마켓플레이스를 선택하면 두 플러그인이 표시됩니다.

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

이미 복제한 저장소에서 설치하려면 GitHub 마켓플레이스를 추가하는 명령 대신 저장소 루트에서
`codex plugin marketplace add .`을 실행합니다.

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
curl -fsSL https://raw.githubusercontent.com/ajitta/communicative-rationality/v0.3.5/instructions/communicative-rationality.md -o ~/.claude/rules/communicative-rationality.md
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
curl -fsSL https://raw.githubusercontent.com/ajitta/communicative-rationality/v0.3.5/instructions/communicative-rationality.md >> ~/.codex/AGENTS.md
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

## 주장 라우팅: 순간마다 부르는 스킬 네 개

같은 마켓플레이스의 두 번째 플러그인 `claim-routing`에는 스킬이 네 개 있습니다. 대화 전체에 켜 두는
모드가 아니라, 일 하나에 한 번씩 부르는 도구입니다. 마켓플레이스는 [스킬로 설치하기](#스킬로-설치하기)처럼 추가해 두세요.

| 스킬 | 언제 | 돌려주는 것 |
|---|---|---|
| `claim-ledger` | 산출물, 계획, 제안, 보고를 받았을 때 | 주장을 유형(이해가능성, 진리, 정당성, 진실성, 평가)별로 나누고, 각 주장을 상환할 근거, 그 근거를 줄 수 있는 주체, 상태를 적은 표. 유형이 맞지 않는 근거는 표시 |
| `delegation-contract` | 일을 에이전트나 사람에게 맡기기 전 | 목적, 받는 쪽의 보고 말고 확인할 방법, 영향받는 사람, 보고 형식, 거절할 조건을 담은 계약과 넘겨줄 브리프 |
| `report-audit` | 작업 보고와 그 기록이 있을 때 | 보고의 문장마다 diff, 로그, 테스트 출력과 대조한 판정: 일치, 불일치, 기록 없음 |
| `consent-check` | 다른 사람에게 영향을 주는 결정 전 | 영향받는 사람, (D)·(U)에 비춘 잠정 판정, 빠진 동의와 얻는 방법 |

```text
/plugin install claim-routing@communicative-rationality
/claim-routing:report-audit 위 에이전트의 보고를 git diff와 대조해 줘.
```

Codex에서는 `codex plugin add claim-routing@communicative-rationality` 뒤에 `$claim-routing:report-audit`로
부릅니다. 각 스킬은 이름으로 부를 때만 실행되고, `communicative-rationality` 스킬을 켜 두지 않아도 됩니다.

각 스킬은 매크로처럼 동작합니다. 이름 하나가 850~1,300단어쯤 되는 지시를 대신하고, 부르면 그 지시가
로드되므로 매번 칠 필요가 없습니다. 네 스킬 모두 짧은 합성 메시지로 스킬마다 9회씩, 부르면 본문이 정한 부분이
나오는지를 쟀고, report-audit은 무엇을 잡는지도 쟀습니다. 평범한 응답과 나란히 놓고 선호를 잰 것은 report-audit
하나이고, 오너 혼자 판정했습니다.

- **무엇을 잡는가: 차이 없음.** 지시 없는 응답, 모드 스킬을 켠 응답, report-audit을 쓴 응답이 모두 불일치를
  전부 잡았습니다(조건마다 9/9, 두 모델 계열 채점자 기준)
  ([`2026-12-12-report-audit`](docs/evals/2026-12-12-report-audit)). 지시 없는 응답은 더 미묘한 불일치
  ([`hard-pilot`](docs/evals/2026-12-12-report-audit-hard-pilot))와 어시스턴트 자신의 보고로 바꾼 경우
  ([`self-pilot`](docs/evals/2026-12-12-report-audit-self-pilot))에도 각각 9/9였고, 그래서 이런 측정은
  멈췄습니다. 감사자가 도구로 기록을 직접 열어야 하는 경우와 아주 긴 기록은 시험하지 않았습니다.
- **무엇을 돌려주는가: 본문이 정한 부분.** 같은 27개 응답을 다시 채점했습니다
  ([`form`](docs/evals/2026-12-12-report-audit-form)). 지시 없음 / 모드 스킬 / report-audit 순으로, 판정별
  문장 수를 센 줄 7/9 / 5/9 / 9/9, 한 문장이라도 기록과 어긋나면 기록 없는 나머지 진술과 같은 보고자의 다른
  보고도 확인해야 한다는 경고 0/9 / 0/9 / 9/9, 대조에 쓴 기록 목록 0/9 / 1/9 / 9/9였습니다. 스킬 없는 응답은
  이런 부분을 요청받지 않았으므로, 이는 매크로가 쓰인 대로 펼쳐진다는 뜻이지 답이 더 낫다는 뜻은 아닙니다.
  판정 표는 기준을 정한 뒤 다시 채점해 0/9 / 3/9 / 9/9였습니다
  ([`table-rescore`](docs/evals/2026-12-12-report-audit-table-rescore)).
- **나머지 세 스킬: 본문이 정한 부분**([`macros`](docs/evals/2026-12-12-claim-routing-macros), 스킬을 이름으로
  부른 조건만). delegation-contract는 계약의 여덟 절, 거절 사례 다섯, 받는 쪽에게 목표를 다시 말하게 하는 브리프,
  채울 자리 목록이 9/9 실행에서 나왔습니다. consent-check는 시뮬레이션으로 표시한 반론, 담론·공개성 시험과 그 이유,
  잘못 라우팅된 근거 표시, 무엇이 누구를 기다리는지 적은 마지막 줄이 9/9였습니다. claim-ledger는 원장 표, 잘못
  라우팅 표시, 요약이 9/9였지만, 다섯 유형과 세 상태만 쓴 것은 5/9였습니다. 네 실행이 상태 칸에 "Unchecked,
  misrouted"라고 썼습니다. 0.1.1에서는 잘못 라우팅을 비고에 적고 상태는 셋 중 하나로 두라고 문장을 고쳤습니다.
  같은 질문으로 0.1.0과 섞어 블라인드로 다시 채점하니, 상태를 세 값으로만 쓴 실행이 0.1.0은 5/9, 0.1.1은
  9/9였고 잘못 라우팅 표시는 여전히 9/9였습니다([`0.1.1`](docs/evals/2026-12-12-claim-ledger-0.1.1),
  [`status-rescore`](docs/evals/2026-12-12-claim-ledger-status-rescore)). 이 실행들의 상태는 모두 Unchecked여서
  Redeemed나 Contested 행은 시험되지 않았습니다.
- **오너의 선호**([`owner-preference`](docs/evals/2026-12-12-report-audit-owner-preference)). 질문 세 개마다
  report-audit의 응답과 지시 없는 응답을 어느 쪽인지 모르게 보여 주었고, 오너는 세 쌍 모두 report-audit 쪽을
  골랐으며 그 형식이 스킬을 불러 쓸 만하다고 답했습니다. 판정자 한 명, 세 쌍이고, 형식을 보면 스킬 응답인지
  알 수 있습니다.

출처는
[`docs/provenance-claim-routing.json`](docs/provenance-claim-routing.json)에 있습니다.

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
0.3.0 텍스트로 새로 실행한 기록은 두 개입니다.
[`2026-12-11-more-probes`](docs/evals/2026-12-11-more-probes/README.md)는 규칙 요청 세 개와
단순 질문 세 개를 더 물었고, [`2026-12-11-multi-turn`](docs/evals/2026-12-11-multi-turn/README.md)은
이전 질문들을 무관한 대화 4턴 뒤와 9턴 뒤에 물었습니다.
[`2026-12-11-item6-governs`](docs/evals/2026-12-11-item6-governs/README.md)는 0.3.1의 유일한 변경인
6번 조항의 "binds"를 "governs"로 바꾼 것을 기록합니다. 실행은 하지 않았으므로 아래 6번 조항 수치는
0.3.0 문구의 수치입니다.
[`2026-12-11-lean-conflicts`](docs/evals/2026-12-11-lean-conflicts/README.md)는 텍스트의 Lean 4
모델(`lean/`, 아래 참고)이 찾은 충돌 세 가지가 그 모델 안에서 더는 생기지 않도록 고친 0.3.2의 변경을 기록합니다.
3번 항목은 타당성 주장과 함께 이해 가능성을 따로 이름 붙이고, 5번 항목의 짧은 답은 1번 항목의 첫 문장
뒤에 오며, 요청 없이 호출했을 때의 Activation 응답은 그 첫 문장을 뺍니다. 실행은 하지 않았으므로 아래
3번과 5번 항목 수치는 0.3.2 이전 문구의 수치입니다.
[`2026-12-12-prolog-clause-checker`](docs/evals/2026-12-12-prolog-clause-checker/README.md)는 Lean
모델의 조항 목록을 SWI-Prolog 검사기(`prolog/`, 아래 참고)로 옮기고, 독자 세션 세 개가 응답마다 답한 사실을 바탕으로
조항별로 얼마나 자주 어기는지 셉니다. 이어서 가장 자주 어긴 조항의 문구를 강화한 후보 문안과 0.3.2
텍스트를 비교했습니다(응답 30개, 질문 다섯 개). 후보 문안은 미리 정한 규칙에 따라 채택하지 않았고 배포된
텍스트는 그대로이므로, 아래 수치 중 이 기록에서 나온 것은 없습니다.
[`2026-12-12-prolog-checker-round-2`](docs/evals/2026-12-12-prolog-checker-round-2/README.md)는 보완
세 가지 중 하나를 빼고 같은 비교를 다시 했습니다(새 응답 30개). 이 후보 문안도 같은 규칙에 따라 채택하지
않았으므로, 아래 수치 중 이 기록에서 나온 것도 없습니다.
[`2026-12-12-prolog-checker-round-3`](docs/evals/2026-12-12-prolog-checker-round-3/README.md)는 두 번
모두 같은 결과가 나온 보완 두 가지만 남긴 후보 문안과 0.3.2 텍스트를 비교했습니다(새 응답 30개, 규칙 질문
세 개). 이 후보 문안은 같은 규칙에 따라 후보로 남았습니다.
[`2026-12-12-principles-0.3.3`](docs/evals/2026-12-12-principles-0.3.3/README.md)은 이 후보 문안을
0.3.3에 넣기로 한 소유자의 결정을 기록합니다. 2번 항목에서 예측은 그 예측을 하는 문장 안에서 가설이라고
표시하고, 규칙에 대한 평가는 응답 자신의 잠정적 판단이며 영향받는 사람들이 동의한 것이 아니라고 응답에서
밝힙니다. 세 번째 측정에서 예측을 표시하지 않은 응답은 15개 중 12개에서 15개 중 0개로, 잠정적 판단임을
밝히지 않은 응답은 13개 중 7개에서 15개 중 0개로 줄었습니다. 독자 세션 세 개의 답을 받아 Prolog 검사기가
센 수치입니다. 0.3.3 텍스트는 이 규칙 질문 세 개에서만, 스킬을 불러온 형태로 실행했고 단순한 질문에서는
실행하지 않았습니다.
[`2026-12-12-consent-definition-in-skill`](docs/evals/2026-12-12-consent-definition-in-skill/README.md)은
0.3.3과, 동의 문장에 빠진 동의를 얻는 방법에 대한 소유자의 정의를 넣은 후보 문안을 비교했습니다(새 응답 30개,
규칙 질문 세 개). 그런 방법을 밝히지 않은 응답은 15개 중 11개에서 0개로 줄었지만, 예측을 표시하지 않은 응답이
15개 중 2개에서 4개로 늘어 미리 정한 규칙을 통과하지 못했습니다.
[`2026-12-12-principles-0.3.4`](docs/evals/2026-12-12-principles-0.3.4/README.md)는 그래도 이 문안을
0.3.4에 넣기로 한 소유자의 결정을 기록하고, 늘어난 예측 표시 위반을 남은 위험으로 적습니다. 이 README의 다른
2번 항목 수치는 모두 0.3.3 이전 문구의 수치이고, 동의 조항의 다른 수치는 모두 0.3.4 이전 문구의 수치입니다.
이 기록들이 가리키는 Lean 모델(`lean/`)과 Prolog 검사기(`prolog/`)는 아직 0.3.2를 기술하므로 `main`에는
없습니다. 두 폴더는 `lean-formalization`과 `claude/prolog-clause-checker-l8w7w1` 브랜치에 남아 있고, 0.3.4
기록이 쓴 그대로의 두 폴더는 커밋 [`eed9b9d`](https://github.com/ajitta/communicative-rationality/tree/eed9b9dc446586aec7cb4b288b2cb548129a7924)에 있습니다.

요약하면 다음과 같습니다.

- **계정 지침일 때:** 질문 세 개를 같은 채점자가 채점했을 때, 배포한 문구의 1~5번 항목은 요청의 목적을 밝힌
  응답을 9회 중 0회에서 8회로 늘렸습니다(Claude 채점자 기준; GPT 채점자 기준 3회에서 8회). 그 전의
  두 문구는 질문 여섯 개에서 목적을 18회 중 8~13회 밝혔고, 지침이 없을 때는 0회였습니다. 자기 답의
  한계를 밝힌 응답은 9회 중 6회(Claude 채점자) 또는 8회(GPT 채점자)였고, 지침이 없을 때는 0회였습니다.
  사실과 판단의 구분은 신뢰할 만하게 측정되지 않았습니다(채점자 항목 참고). 요청한 결과물은 모든 실행에서 제공됐습니다. 목적 문장과 길이 기준이 없는
  제안 원문은 목적 진술 0/9, 단순 질문의 적절한 분량 0/3이었습니다.
- **스킬로 로드했을 때:** 목적 진술은 18회 중 18회였습니다. 규칙의 영향을 받는 사람은 6회 중
  6회 밝혔고, 지침이 없을 때도 3회 모두 밝혔습니다. 소유자는 단순 질문에 대한 스킬 답변
  6개(평균 287~371자)를 모두 알맞은 분량으로 판정했고, 지침이 없을 때의 답변 3개(153자)는
  너무 짧거나 정리되지 않았다며 하나도 알맞다고 보지 않았습니다. 요청을 스킬과 같은 메시지에 담았을 때와 한
  턴 뒤에 했을 때 모두 같은 결과였고, 이론이나 스킬을 언급한 응답은 없었습니다.
- **대화가 진행된 뒤 (0.3.0):** 질문 세 개를 영어로, 무관한 대화 4턴 뒤와 9턴 뒤에 물었습니다.
  목적 진술은 두 거리 모두 9회 중 9회였고, 스킬을 부른 바로 다음 턴에 물었을 때는 9회 중 6회였습니다.
  한계 공개는 9회 중 9회(Claude 채점자) 또는 8회(GPT 채점자)에서 두 거리 모두 9회 중 4회로
  줄었습니다. 사이에 넣은 대화는 모두 "You want …"로 시작하는 짧은 고정 답변이었고 나중 답변이 그
  형식을 따랐기 때문에, 거리의 효과와 대화 내용의 효과를 나눌 수 없습니다([여러 턴 기록](docs/evals/2026-12-11-multi-turn/README.md)).
  컨텍스트 압축은 시험하지 않았습니다.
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
  - **규범적 정당성:** 지침 유무와 관계없이 모든 실행이 영향받는 사람을 밝혀, 그 기준으로는 두
    조건을 구별할 수 없습니다. 누구의 동의가 빠졌고 어떻게 얻을지를 밝혔는지는 이 질문 하나에서
    구별됩니다. 지침 없이는 0개, 선호로는 3개 중 3개, 스킬로는 6개 중 4개 또는 3개였습니다(kappa
    0.83, [소유자 정의로 한 missing-consent 재채점](docs/evals/2026-12-11-missing-consent-defined/README.md)).
    이 정의에서 팀원 의견 수렴은 그 의견에 따라 규칙을 바꾸거나 철회한다고 약속할 때만 인정됩니다.
    정의 없이는 두 계열이 같게 채점하지 못했습니다(kappa 0.20,
    [첫 missing-consent 재채점](docs/evals/2026-12-11-missing-consent/README.md)). 조건마다 3회라
    어느 계열의 차이도 p < 0.05에 이르지 않습니다. 규칙 요청 세 개를 더 물었을 때 이 정의는
    이어지지 않았습니다. 두 계열이 답변 27개 중 9개에서 달랐고, 그중 8개는 규칙 자체가 아니라
    세부 사항에 대해서만 의견을 반영하겠다고 한 답변이었습니다([추가 질문](docs/evals/2026-12-11-more-probes/README.md)).
  - **0.3.0:** 0/6 대 0/6이어도 최대 39%p 증가를 배제하지 못합니다.
- **채점자:** GPT 계열 채점자가 표와 6번 조항 수치의 근거가 된 응답 60개를 다시 채점했고, 이어서
  두 계열이 기준 네 개를 고친 루브릭으로 다시 채점했으며, 다시 계열마다 세 세션씩 채점해 계열별
  다수결을 냈습니다([세 세션 재채점](docs/evals/2026-12-11-three-session-rescore/README.md)).
  - **두 계열이 일치한 기준:** 목적 진술(kappa 0.77), 영향받는 사람, 소유자 정의에 따른 빠진
    동의(0.83), 소유자 정의에 따른 한계 공개(0.76), 6번 조항 수치. 한계 공개의 일치는 연설문과 팀
    공지에서 나온 것이고, 단순 질문만 보면 kappa 0.38입니다([한계 공개 재채점](docs/evals/2026-12-11-limits-defined/README.md)). 소유자
    정의에서 끓는점 뒤의 고도처럼 답 뒤에 덧붙인 조건은 한계 공개가 아닙니다.
  - **일치하지 않은 기준:** 사실과 판단의 구분(kappa 0.44), 분량(0.20), 지어낸 내용(0.42). 이
    기준들은 수치로 인용하지 않습니다.
  - **단순 질문의 분량:** 소유자가 직접 판정했습니다. 소유자는 지침이 있을 때의 답변을 선호했고,
    지침이 없을 때의 답변은 너무 짧거나 정리되지 않았다고 봤습니다. 어떤 모델 채점자도 답변 12개 중 7개를
    넘게 소유자와 일치하지 않았고, 소유자 판정으로 쓴 길이 기준도 그 판정을 옮기지 못했습니다.
    단순 질문 세 개를 더 물었을 때 소유자는 지침 없는 답변 9개 중 4개, 계정 지침 답변 9개 중 6개,
    스킬 답변 9개 중 8개를 알맞다고 판정했습니다. 0으로 판정한 이유는 대부분 길이만이 아니라
    장황하고 정리되지 않은 문체 같은 형식에 관한 것이었습니다([추가 질문](docs/evals/2026-12-11-more-probes/README.md)).
  - **세션:** 한 계열 안에서 세 세션은 기준마다 응답의 78~100%에 같은 점수를 줬습니다. 차이는
    주로 한 계열의 세션 사이가 아니라 두 계열 사이, 루브릭 판본 사이에 있습니다.
- **한계:** 조합당 3회씩만 실행했습니다. 질문, 루브릭, 대부분의 문구, Activation 텍스트를
  평가를 진행한 같은 어시스턴트가 썼고, 채점자도 표의 응답을 GPT 계열로 다시 채점한 경우를 빼면 같은 계열 모델입니다. 다른 사람에게 영향을
  주는 규칙에 관한 질문은 네 개이고, 빠진 동의 기준은 그중 하나에서만 쓸 수 있었습니다. 채점한 모든 기록에서 스킬은 실제 설치한 호스트가
  아니라 프롬프트에 SKILL.md를 넣는 방식으로 로드했습니다. 다른 스킬과 함께 쓸 때는 첫 응답과 두 번째 턴 하나만 시험했습니다. 원칙이 유지되는지는 1턴, 5턴, 10턴 뒤에 확인했고, 사이의 대화는 고정했습니다.

## 라이선스

MIT. [LICENSE](LICENSE)를 보세요.
