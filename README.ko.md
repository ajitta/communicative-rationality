# Communicative Rationality

[English](README.md)

위르겐 하버마스의 의사소통적 합리성을 Claude, ChatGPT, Codex의 작업 지침으로 만든 것입니다. 이름으로
부르는 스킬입니다. 한 번 부르면 그만하라고 할 때까지 모든 응답에 적용됩니다. 상시 지침이 아니라 사용자가
켜는 모드입니다.

## 무엇이 문제인가

모델에게 요청을 넘기면 말하지 않고 넘어가는 것들이 있습니다. [평가 실행](docs/evidence.md)에서 지침이 없는
응답은 이랬습니다.

- 요청이 무엇을 *위한* 것인지 거의 밝히지 않았습니다(한 계열 채점자 기준 9회 중 0회, 다른 계열 기준 3회).
  그러면 잘못 이해했더라도 작업이 끝날 때까지 드러나지 않습니다.
- 무엇을 가정했고 무엇을 확인하지 않았는지 한 번도 밝히지 않았습니다(9회 중 0회).
- 새 규칙을 적용받을 사람들이 아직 동의하지 않았다는 점과, 규칙을 바꿀 수 있게 그들의 뜻을 묻는 방법을 한 번도
  함께 밝히지 않았습니다(9회 중 0회).

## 원칙

| 원칙 | 응답에서 하는 일 | 지침 없음 → 스킬 |
|---|---|---|
| **이해 가능성** | 요청 뒤의 목적을 첫 문장으로 밝히고, 명시된 요구와 추론한 의도를 구분합니다 | 목적을 밝힘: 0/9 또는 3/9 → 18/18. 더 어려운 요청에서는 응답 60개 중 15개의 첫 문장이 요청을 되풀이하는 데 그쳤고, 그중 13개는 대화 후반이었음 |
| **진리** | 차이가 중요한 곳에서 사실·해석·가설·가치판단을 구분하고, 예측은 가설이라고 표시하며, 논쟁적이거나 중대한 주장은 검증을 구합니다 | 예측을 표시하지 않은 응답: 그 문장을 넣기 전 15개 중 12개, 넣은 뒤 15개 중 0개, 이후 한 차례 실행에서 15개 중 2개, 0.3.4 텍스트로는 4개. 사실과 판단의 구분: 신뢰할 만하게 측정되지 않음 |
| **규범적 정당성** | 다른 사람에게 영향을 주는 규칙이나 행동은 영향받는 사람을 밝히고, (D)로, 도덕 규범이면 (U)로도 잠정 평가합니다. 누구의 동의가 빠졌는지, 결정을 바꿀 수 있는 방식으로 어떻게 얻을지 말합니다 | 빠진 동의와 그런 방법을 밝힘: 0/9 → 9/9 |
| **진실성** | 실제로 한 행동과 확인만 보고하고, 가정과 한계를 공개합니다 | 자기 답의 한계를 밝힘: 0/9 → 15/18 또는 17/18 |
| **비판과 비례** | 사용자와 자신의 주장을 모두 비판하고, 이견을 드러내 두며, 단순한 답은 짧게 합니다 | 비판: 응답 15개에서 근거 없는 양보가 없었음(스킬 없는 응답과 비교하지 않음). 길이: 지금 문구로는 측정하지 않음 |
| **스킬 호환** | 다른 스킬을 쓰는 동안에는 응답의 구성, 순서, 길이를 포함해 그 스킬의 텍스트가 정한 것을 따르고, 하지 않은 확인은 어떤 경우에도 보고하지 않습니다 | 질문 네 개에서 텍스트대로 함 |

수치가 둘이면 응답을 채점한 두 모델 계열의 결과가 다른 것입니다. 예측, 60개 중 15개, 비판, 스킬 호환의 수치는 한 모델
계열만 읽었습니다. 수치는 짧은 요청 몇 개를 각 3회 또는 5회 실행한 것이고, 일부는 해당 원칙의 문구가 지금과 같은 이전
버전으로 실행했습니다. 규범적 정당성의 문구는 그 수치를 잰 뒤 두 번 바뀌었습니다. 규칙에 대한 평가는 한 번만
말하고, 규칙이나 평가가 바뀔 때만 다시 말합니다. 남에게 보낼 글이 규칙을 알리거나 주장하면 사용자가 정하거나
주장한 대로 두고, 빠진 동의가 있으면 그 글 옆에서 사용자에게 말합니다. 수치마다 버전, 기록, 한계는
[근거 문서](docs/evidence.md)(영어)에 있습니다.

전문은 [`SKILL.md`](plugins/communicative-rationality/skills/communicative-rationality/SKILL.md)의 Principles
부분입니다. [EXAMPLES.md](EXAMPLES.md)(영어)에서 지침이 있을 때와 없을 때의 실제 응답을 비교할 수 있습니다.

## 스킬로 설치하기

스킬의 설명(description)은 모델에게 이름으로 불렀을 때만 이 스킬을 쓰라고 합니다. 부른 뒤로는 그만하라고 할 때까지 모든
응답에 원칙을 적용합니다.

### ChatGPT 계정에 업로드하기

- [Communicative Rationality 0.4.7 다운로드](https://github.com/ajitta/communicative-rationality/raw/main/release/communicative-rationality-0.4.7.zip)
- [Claim Routing 0.1.9 다운로드](https://github.com/ajitta/communicative-rationality/raw/main/release/claim-routing-0.1.9.zip)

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
이름으로 보내는 글이 그런 경우입니다. 응답은 길어집니다. 채팅 요청으로 측정했고 코딩 세션에서는 측정하지 않았습니다.
코딩에서는 목적을 밝히는 첫 문장이 도움이 될 수도 있고 한 줄이 늘어나기만 할 수도 있습니다.

사용자가 켠 곳에서만 원칙이 적용되도록 스킬로만 배포합니다.

## 주장 라우팅: 순간마다 부르는 스킬 네 개

같은 마켓플레이스의 두 번째 플러그인 `claim-routing`에는 스킬이 네 개 있습니다. 대화 전체에 켜 두는
모드가 아니라, 일 하나에 한 번씩 부르는 도구입니다. 마켓플레이스는 [스킬로 설치하기](#스킬로-설치하기)처럼 추가해 두세요.

| 스킬 | 언제 | 돌려주는 것 |
|---|---|---|
| `claim-ledger` | 산출물, 계획, 제안, 보고를 받았을 때 | 주장을 유형(이해가능성, 진리, 정당성, 진실성, 평가)별로 나누고, 각 주장을 상환할 근거, 그 근거를 줄 수 있는 주체, 상태를 적은 표. 유형이 맞지 않는 근거는 표시 |
| `delegation-contract` | 일을 에이전트나 사람에게 맡기기 전 | 목적, 받는 쪽의 보고 말고 확인할 방법, 영향받는 사람, 보고 형식, 거절할 조건을 담은 계약과 넘겨줄 브리프 |
| `report-audit` | 작업 보고와 그 기록이 있을 때 | 보고의 문장마다 diff, 로그, 테스트 출력과 대조한 판정: 일치, 불일치, 기록 없음 |
| `consent-check` | 다른 사람에게 영향을 주는 결정 전 | 영향받는 사람, (D)·(U)에 비춘 잠정 판정, 빠진 동의와 얻는 방법, 동의를 기다리는 단계 |

```text
/plugin install claim-routing@communicative-rationality
/claim-routing:report-audit 위 에이전트의 보고를 git diff와 대조해 줘.
```

Codex에서는 `codex plugin add claim-routing@communicative-rationality` 뒤에 `$claim-routing:report-audit`로
부릅니다. 각 스킬의 설명은 이름으로 부를 때만 쓰도록 정해 두었고, `communicative-rationality` 스킬을 켜 두지 않아도 됩니다.

각 스킬은 매크로처럼 동작합니다. 이름 하나가 850~1,300단어쯤 되는 지시를 대신하고, 부르면 그 지시가
로드되므로 매번 칠 필요가 없습니다.

[기록](docs/evidence.md#what-applies-to-the-current-text)이 보여 주는 것은 스킬마다 본문이 정한 부분 가운데
채점한 부분이 응답에 나온다는 것입니다. 스킬이 응답이나 결정을 더 낫게 한다는 것을 보여 준 기록은 없습니다.

- `report-audit`이 잡은 심어 둔 불일치는 지시 없는 응답이 잡은 것보다 많지 않았습니다. 이 스킬이 더하는 것은 보고의
  형식입니다. 지금 문구는 형식만 실행해 확인했고, 무엇을 잡아내는지는 다시 재지 않았습니다.
- `claim-ledger`는 근거의 유형이 맞는 대조 요청에서도 유형이 맞지 않는다고 지적한 적이 있습니다. 한 기록에서는 6회 중
  1회 또는 2회, 다른 기록에서는 9회 중 0회였습니다.
- `consent-check`는 누구의 동의가 빠졌는지와 규칙을 바꿀 수 있는 방식으로 얻는 방법을 9회 중 9회 밝혔습니다. 본문이
  바로 그것을 요구합니다.
- `delegation-contract`는 9회 중 9회 계약에서 채점한 네 부분을 모두 냈습니다.

## 근거와 한계

[`docs/evidence.md`](docs/evidence.md)(영어)에 지금 텍스트에 해당하는 수치, 끝내 보이지 못한 것, 채점자들이 같게
채점한 기준을 정리했습니다. 전체 기록의 목록은 [`docs/evals/README.md`](docs/evals/README.md)(영어)에 있습니다.
요약하면 이렇습니다.

- **규모가 작습니다.** 짧은 요청 몇 개를 대부분 조합당 3회씩 실행했고, 어시스턴트 하나가 쓰고 실행했습니다. 대부분은 두
  모델 계열의 채점자가 블라인드로 채점했고, 그중에서는 두 계열이 일치한 기준만 인용합니다. 나머지는 한 계열만 읽었거나
  호스트 로그에서 센 것입니다.
- **채점 기준이 스킬 문구와 가깝습니다.** 일부 기준은 스킬의 표현을 그대로 씁니다. 그래서 스킬이 적힌 대로 한다는 것을
  보여 줄 뿐, 그 덕분에 더 나은 결정을 한다는 것을 보여 주지 않습니다.
- **초안이 아니라 조언을 바꿉니다.** 다른 사람을 구속하는 결정을 알리는 글을 부탁했을 때, 스킬은 누구의 동의가
  빠졌는지를 초안 옆에 적었습니다. 초안은 결정을 이미 내려진 것으로 알립니다. 0.4.7부터 본문이 그렇게
  정하며, 투표나 조건은 사용자가 원할 때만 초안에 들어갑니다.
- **긴 대화:** 열 번째 턴에서도 모드가 유지됐습니다. 호스트가 압축한 대화는 시험하지 않았습니다.
- **지어낸 내용:** 스킬이 이를 늘리는지 줄이는지는 알지 못합니다.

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
