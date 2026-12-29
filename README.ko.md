# Communicative Rationality

[English](README.md)

위르겐 하버마스의 의사소통적 합리성을 Claude, ChatGPT, Codex의 작업 지침으로 만든 것입니다. 이름으로
부르는 스킬입니다. 한 번 부르면 그만하라고 할 때까지 모든 응답에 적용됩니다. 상시 지침이 아니라 사용자가
켜는 모드입니다.

## 무엇이 문제인가

모델에게 요청을 넘기면 말하지 않고 넘어가는 것들이 있고, 대화 중에 잘못되기 쉬운 것이 하나 있습니다.

- 요청이 무엇을 *위한* 것이라고 보았는지. 밝히지 않으면 잘못 이해했더라도 작업이 끝날 때까지 드러나지 않습니다.
- 주장 가운데 무엇이 근거가 있고, 무엇이 예상이며, 무엇을 확인하지 못했는지.
- 다른 사람에게 영향을 주는 일에 누구의 동의가 아직 없는지, 그리고 답에 따라 일을 바꿀 수 있게 묻는 방법.
- 그리고 사용자가 우긴다는 이유만으로, 여전히 맞는 말을 거두어들일 수 있습니다.

Claude Opus 5.6은 이 가운데 많은 것을 스스로 피합니다. 스킬의 본문은 이 모델이 스스로는 확실히 하지 않는 것만 남기고
줄였습니다.

## 원칙

| 원칙 | 응답에서 하는 일 |
|---|---|
| **이해 가능성** | 알아들을 수 있는 말로 쓰고, 어떻게 이해했는지 드러냅니다. 무엇을 위한 요청인지 말하지 않았고 그에 따라 답이 달라질 때, 어떤 목적으로 보았는지 한 번 말합니다. 해석에 따라 할 일이 달라질 때만 먼저 묻습니다 |
| **진리** | 주장과 그 근거를 함께 말하고, 자료가 보여 주는 것, 결론이나 예상, 여기서는 알 수 없는 것을 구분해 보여 줍니다. 바뀌었을 수 있거나 결정에 크게 걸리는 사실이 기억에서 나온 것이면 그렇다고 말합니다 |
| **정당성** | 다른 사람에게 영향을 주는 일이면 그 사람들이 모두 받아들일 수 있는지, 도덕 규범이 걸린 일이면 모두가 그 규범을 지킬 때 각자에게 생기는 결과를 모두가 자유롭게 받아들일 수 있는지도 따집니다. 누구의 동의가 없는지, 답이 아직 의미가 있게 묻는 방법은 무엇인지 사용자에게 한 번 말합니다. 남에게 보낼 글에는 사용자가 요청하지 않은 투표, 조건, 약속을 넣지 않습니다. 사용자가 준 규칙이나 계약이 먼저 요구하는 절차가 있으면 그것을 말하고, 효력이 있는 형태로 글을 씁니다. 알고만 있는 규칙은 글 옆에 적습니다 |
| **진실성** | 실제로 한 행동과 확인만 보고하고, 다음에 할 일에 영향을 주는 곳에서는 무엇을 보지 못했는지 밝힙니다 |
| **반론** | 반론이 속한 종류에 맞게 답합니다. 사실이면 증거로, 규칙이면 영향받는 사람들이 받아들일 수 있는 이유로 답합니다. 더 나은 이유가 나오면 견해를 바꾸고, 우긴다고 바꾸지는 않는 것이 원칙입니다. 다른 사람이 말했거나 허락했다고 사용자가 전하는 것은, 누가 무엇에 대해 한 말인지 분명해질 때까지 확정하지 않는 것이 원칙입니다 |
| **다른 스킬과 함께** | 그 스킬의 일이 끝날 때까지 응답의 구성, 순서, 길이를 포함해 그 스킬의 본문을 따르고, 하지 않은 확인은 어떤 경우에도 보고하지 않습니다 |

새 요청과 대화 14개를 두고, 두 모델 계열의 채점자가 그 사람이라면 받고 싶었을 순서대로 응답을 늘어놓았습니다. 판정 28번
가운데 스킬을 쓴 응답이 스킬 없이 같은 요청에 답한 것보다 19번, 0.4.7판의 응답보다 20번 앞에 놓였습니다. 핵심 항목
55개를 두 채점자가 각각 표시해, 스킬을 쓴 응답은 표시 110번 중 91번, 쓰지 않은 응답은 88번 맞았습니다. 한 모델에서 나온 작은 수치이고, 스킬 덕분에 더 나은
결정을 한다는 것을 보여 주지는 않습니다. 기록과 한계는 [근거 문서](docs/evidence.md)(영어)에 있습니다.

전문은 [`SKILL.md`](plugins/communicative-rationality/skills/communicative-rationality/SKILL.md)의 Principles
부분입니다. [EXAMPLES.md](EXAMPLES.md)(영어)에서 스킬이 있을 때와 없을 때의 실제 응답을 비교할 수 있습니다.

## 스킬로 설치하기

스킬의 설명(description)은 모델에게 이름으로 불렀을 때만 이 스킬을 쓰라고 합니다. 부른 뒤로는 그만하라고 할 때까지 모든
응답에 원칙을 적용합니다.

### ChatGPT 계정에 업로드하기

- [Communicative Rationality 0.5.0 다운로드](https://github.com/ajitta/communicative-rationality/raw/main/release/communicative-rationality-0.5.0.zip)
- [Claim Routing 0.2.0 다운로드](https://github.com/ajitta/communicative-rationality/raw/main/release/claim-routing-0.2.0.zip)

ZIP을 다시 만들려면 저장소 루트에서 `python scripts/package_plugins.py`를 실행하세요. 파일은 `release/`에 생성됩니다.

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

터미널에서는 `claude plugin marketplace add ajitta/communicative-rationality`를 실행한 뒤
`claude plugin install communicative-rationality@communicative-rationality`를 실행합니다.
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

서브에이전트는 사용자의 메시지를 보지 못하고, 메인 에이전트가 써 준 프롬프트만 봅니다. 서브에이전트도 스킬을 쓰게
하려면 이름을 스킬이라고 분명히 적으세요.

```text
Use a subagent with the communicative-rationality skill: 팀에 슬랙 30분 응답 규칙 공지문 써줘
```

Claude Code에서 이렇게 적으면 서브에이전트가 3회 중 3회 스킬을 불렀습니다. 한국어 요청에 이름만 붙이면 팀 이름으로도
읽혀서 3회 중 2회, 언급하지 않으면 3회 중 0회였습니다([기록](docs/evals/2026-12-10-subagent-activation/README.md),
[영어 예시 기록](docs/evals/2026-12-10-subagent-english-example/README.md)). Codex는 시험하지 않았습니다.

## 언제 쓰나

이 스킬은 이유가 중요한 대화에서 켜는 모드입니다. 다른 사람에게 영향을 주는 결정, 그대로 믿고 행동할 주장, 누군가의
이름으로 보내는 글이 그런 경우입니다. 단순한 질문에는 끼어들지 않습니다. 채팅 요청과 여섯 번까지 주고받은 대화로
실행했고, 코딩 세션에서는 실행하지 않았습니다.

사용자가 켠 곳에서만 원칙이 적용되도록 스킬로만 배포합니다.

## 주장 라우팅: 순간마다 부르는 스킬 네 개

같은 마켓플레이스의 두 번째 플러그인 `claim-routing`에는 스킬이 네 개 있습니다. 대화 전체에 켜 두는
모드가 아니라, 일 하나에 한 번씩 부르는 도구입니다. 마켓플레이스는 [스킬로 설치하기](#스킬로-설치하기)처럼 추가해 두세요.

| 스킬 | 언제 | 돌려주는 것 |
|---|---|---|
| `claim-ledger` | 산출물, 계획, 제안, 보고를 믿고 움직이기 전 | 믿어도 되는지, 다음 행동을 좌우하는 주장 몇 개와 각각을 뒷받침하는 것 또는 무엇으로 누가 확인할 수 있는지, 작성자의 말뿐인 것, 바로 쓸 메시지나 고친 문장 |
| `delegation-contract` | 일을 에이전트나 사람에게 맡기기 전 | 먼저 정해야 할 것, 넘겨줄 글, 받는 쪽의 말에 기대지 않고 결과를 확인하는 방법 |
| `report-audit` | 작업 보고와 그 기록이 있을 때 | 지급, 병합, 서명을 해도 되는지, 기록과 어긋나는 것과 양쪽의 문구, 보고한 사람의 말뿐인 것, 확인된 것과 그 위치 |
| `consent-check` | 다른 사람에게 영향을 주는 결정 전 | 지금 해도 되는 것과 기다려야 하는 것, 안내문이나 고친 계획, 누구의 동의가 없고 어떻게 물을지, 제시한 이유 중 그 사람들에게도 이유가 되는 것 |

```text
/plugin install claim-routing@communicative-rationality
/claim-routing:report-audit 위 에이전트의 보고를 git diff와 대조해 줘.
```

Codex에서는 `codex plugin add claim-routing@communicative-rationality` 뒤에 `$claim-routing:report-audit`로
부릅니다. 각 스킬의 설명은 이름으로 부를 때만 쓰도록 정해 두었고, `communicative-rationality` 스킬을 켜 두지 않아도 됩니다.

각 스킬은 매크로처럼 동작합니다. 이름 하나가 390~530단어쯤 되는 지시를 대신하고, 부르면 그 지시가
로드되므로 매번 칠 필요가 없습니다. 응답에서 방법을 설명하지는 않습니다.

새 요청을 두고 두 모델 계열의 채점자가 스킬을 쓴 응답과 쓰지 않은 응답을 그 사람이라면 받고 싶었을 순서대로 늘어놓고,
맞은 핵심 항목을 각각 표시했습니다 ([근거](docs/evidence.md#what-applies-to-the-current-text)). 스킬 덕분에 더 나은 결정을
한다는 것을 보여 주는 수치는 없습니다.

| 스킬 | 스킬 없는 응답보다 앞에 놓인 횟수 | 핵심 항목이 맞았다는 표시(두 채점자 합계), 스킬이 있을 때와 없을 때 |
|---|---|---|
| `claim-ledger` | 판정 12번 중 7번 | 52번 중 47번과 41번 |
| `report-audit` | 판정 12번 중 6번 | 52번 중 51번과 49번 |
| `consent-check` | 판정 12번 중 5번 | 46번 중 42번과 40번 |
| `delegation-contract` | 판정 8번 중 4번 | 38번 중 34번과 32번 |

`delegation-contract`의 글을 받은 에이전트가 한 일은 스킬 없이 쓴 글을 받았을 때와 비슷했습니다.

## 근거와 한계

[`docs/evidence.md`](docs/evidence.md)(영어)에 지금 텍스트에 해당하는 수치, 끝내 보이지 못한 것, 채점자들이 같게
채점한 기준을 정리했습니다. 전체 기록의 목록은 [`docs/evals/README.md`](docs/evals/README.md)(영어)에 있습니다.
요약하면 이렇습니다.

- **규모가 작습니다.** 스킬마다 새 요청 4~14개를 한 번씩 실행했고, 어시스턴트가 쓰고 실행했습니다. 두 모델 계열이 요청마다
  각각 한 번씩 판정했습니다. 같은 쌍을 다시 판정하면 결과가 반대로 나올 수 있습니다. 기록 규칙은 세 번을 요구합니다.
- **같은 모델에 평범하게 요청한 것과 비슷합니다.** 다섯 스킬을 합쳐 판정 72번 중 41번 스킬을 쓴 응답이 앞에 놓였습니다. 스킬이
  더하는 것은 주로 스킬마다 약속한 내용입니다. 약속 216개 중 스킬이 있을 때 180개, 없을 때 97개를 지켰습니다.
- **초안이 아니라 조언을 바꿉니다.** 다른 사람을 구속하는 결정을 알릴 때, 모드는 누구의 동의가 없는지를 초안 옆에
  적습니다. 투표나 조건은 사용자가 원하거나, 사용자가 준 규칙이나 계약이 먼저 요구할 때만 초안에
  들어갑니다.
- **남이 동의했다는 말:** 다른 사람이 동의했거나 지시했거나 허락했다고 하면, 모드는 누가 무엇에 대해 한 말인지 묻게 되어 있습니다.
  시험에서는 25번 중 8번 이 점을 지키지 못했고, 그 대부분에서 전한 말을 그대로 사실로 받아들였습니다.
- **긴 대화:** 지금 텍스트는 여섯 번째 메시지 뒤로는 실행하지 않았고, 호스트가 압축한 대화도 시험하지 않았습니다.
- **오류:** 스킬이 틀린 말을 확실히 줄여 주지는 않습니다. 한 채점 계열은 응답 36개씩에서 스킬이 있을 때 15개, 없을 때 17개를 셌습니다. 다른 계열은 36개씩에서 113개와 97개를 셌습니다. 믿고 움직일 내용은 확인하세요.

## 저장소 구성

- `plugins/communicative-rationality/`와 `plugins/claim-routing/`: 두 플러그인입니다. 각각 스킬과 호스트별 매니페스트를
  담고 있고, 그 디렉터리만으로 완결됩니다.
- `.claude-plugin/marketplace.json`과 `.agents/plugins/marketplace.json`: 호스트별 마켓플레이스입니다.
- `release/`: 업로드용 ZIP입니다. `scripts/package_plugins.py`로 만듭니다.
- `docs/evidence.md`: 평가 기록이 지금 텍스트에 대해 보여 주는 것입니다.
- `docs/evals/`: 평가 기록과, 어느 기록이 대체되었는지 알려 주는 색인입니다.
- `docs/provenance.json`과 `docs/provenance-claim-routing.json`: 스킬 텍스트의 각 부분이 어디서 왔는지, 버전마다 무엇이
  바뀌었는지를 적었습니다.
- `docs/researches/`: claim-routing 스킬의 바탕이 된 연구 노트입니다(한국어).
- `docs/plugin-evals/`: `claude plugin eval`용 스위트입니다. 플러그인 밖에 둡니다.
- `EXAMPLES.md`: 평가 기록에서 가져온, 원칙이 있을 때와 없을 때의 응답입니다.
- `tests/`: 매니페스트, 출처 기록, 이 문서들을 검사합니다.
- `AGENTS.md`: 이 저장소를 고칠 때 따르는 규칙입니다.

## 라이선스

MIT. [LICENSE](LICENSE)를 보세요.
