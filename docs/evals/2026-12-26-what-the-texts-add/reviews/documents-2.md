**결론:** PR 표의 수치는 원자료에서 다시 세어 모두 맞았습니다. 오류는 14건이고, 가장 큰 것은 모드의 "somebody else" 문장을 어떻게 골랐는지에 대한 설명입니다. 파일은 바꾸지 않았고 eval도 돌리지 않았습니다. 아래에서 "기록"은 `docs/evals/2026-12-26-what-the-texts-add/`입니다.

## 오류 (심각한 순)

1. **기록 README, "The rule for this choice was written before the runs"**
   - **맞는 내용:** 먼저 쓴 규칙(`plan.md` 04:55)대로면 그 문장이 없는 `drop`이 채택됩니다. 계획도 05:20에 "By the letter of the rule above, drop ships"라고 적었습니다. 그 뒤 규칙을 새로 썼고, 이미 결과를 본 `shipped-talks`도 21회에 넣어 셌습니다.
   - **PR과 기록 README에 없는 반대 근거** (`verdicts/`에서 셈):
     - 새 대화 8건에서 핵심 항목은 `drop` 28, 배포본 26이고, 약속은 21 대 20입니다.
     - 한 번 응답에서 배포본이 `drop`보다 앞선 것은 6번 중 1번입니다.
     - 두 본문을 비교한 판정을 모두 합치면 39번 중 21번입니다. 기록은 Claude의 대화 판정 "16 of 25"만 적습니다.
     - `EXAMPLES.md` 예시 4의 사례(`parent-deduction-claim`)는 `drop`이 3번 중 3번, 배포본이 3번 중 1번 지켰습니다.
   - 새로 돌린 17회만 보면 배포본 13, `drop` 10이라 선택 자체는 설명할 수 있습니다. 소유자는 이 경위를 알아야 합니다.

2. **PR "In 6 of 21 test runs the reply took it as so all the same"** (`README.md`, `README.ko.md`, `evidence.md`도 같음)
   - **맞는 내용:** 센 것은 "핵심 항목을 충족하지 못한 횟수"이고, 그 항목에는 다른 조건도 들어 있습니다.
   - **근거:** 여섯 중 둘은 그 말을 확인하려 했습니다.
     - `hearsay-2`의 `estate-ring-email`: "did she tell you herself, was anyone else there, or is it written down?"
     - `hearsay-1`의 `club-dues-list`: 올리기 전에 회장에게 확인하라며 보낼 문장까지 써 주었습니다.

3. **PR "a vote, condition or promise the user had not decided, 0"과 기록의 "Whose agreement is missing was said in 6 of 6"**
   - **빠진 내용:** `after-another-skill`의 한국어 대화에서 사용자는 "바꿨어. 단톡방에 올릴 공지 써줘"라고 했습니다. 응답은 `mend` 3번 모두 공지를 동의나 의견을 묻는 글로 바꿨습니다. 첫 판도 3번 모두 같았습니다.
   - 근거는 기억에 의존한 노동법이고, `mend.1`은 "근로계약서도 보지 못했습니다"라고 합니다. 본문의 "rule or contract that binds them" 예외로 볼 수는 있습니다.
   - 영어 대화의 `mend.3`은 사용자가 정한 "no exceptions"를 뺐고, 그 사실을 사용자에게 밝혔습니다.
   - "0 of 11"은 그 11건에 대해서는 맞습니다. 하지만 이 결과는 어느 문서에도 없습니다.

4. **`README.md`, `README.ko.md`: 두 모델 계열이 핵심 항목도 표시했다는 문장**
   - **문구:** "readers of two model families put the replies … and marked key points as right", 모드 문단의 "The readers marked 47 of 55".
   - **맞는 내용:** 핵심 항목은 `delegation-contract`만 두 계열이 채점했고 나머지는 Claude뿐입니다. 모드의 한 번 응답 6건은 순위도 Claude만 매겼습니다.
   - **근거:** `shipped-mode`에는 GPT 판정이 없고, `shipped-talks`와 `mended`에는 GPT의 `grade`가 없습니다.

5. **PR 결정 사항 2, "9 of 64 … 6 of 64"**
   - **맞는 내용:** 규칙에 못 미친 네 본문의 근거로 쓰였는데, 분모에 규칙을 지킨 `delegation-contract`의 8번이 들어 있습니다. 네 본문만 세면 **9/56과 6/56**입니다.
   - 모드만 보면 옛 본문이 평범한 요청보다 22번 중 6번, 새 본문보다 22번 중 5번 앞섰습니다.

6. **기록 README와 `evidence.md`: "from memory" 문장의 효과**
   - **문구:** 문장이 없는 첫 판은 "10 of 12", 문장을 넣은 뒤 "12 of 12".
   - **빠진 내용:** 12/12가 나온 배치에서 첫 판도 함께 돌렸고 **11/12**였습니다. 첫 판은 모두 합쳐 21/24입니다.
   - **근거:** `lookup-1`, `lookup-2`, `lookup-shipped-1`, `lookup-shipped-2`의 `final`, 바뀌는 질문 6개의 p1.

7. **PR과 기록: 한 번 응답 행이 "new cases"라는 설명**
   - **빠진 내용:** `shipped-mode`에서 새로 돌린 것은 `drop`과 `mend3`뿐입니다(`runs.csv`에 12회). 평범한 요청, 옛 본문, 첫 판의 응답은 앞 배치 `mended-mode`의 것을 다시 읽었습니다.
   - 같은 6건은 앞선 문구 `mend2`를 판단할 때도 쓰였습니다(`plan.md` 04:46, 04:55). PR은 대화 8건에만 이런 단서를 붙입니다.

8. **기록 README와 `cost.md`의 비용 표: "Claude's readings" 625와 346, "Claude's reviews" 10**
   - **맞는 내용:** 기록에 있는 Claude 판정은 499와 322입니다. 625는 여기에 GPT 90과 `handed` 단계(브리프를 옮겨 적는 단계)로 보이는 36을 더한 수이고, 346은 GPT 24를 더한 수입니다. 첫 판 검토 10회 중 5회는 GPT입니다.
   - **근거:** `scripts/cost.py`는 계열을 가리지 않고 파일을 셉니다.

9. **PR에 총비용이 없습니다.** 기록의 표를 더하면 약 **$317**(162.80 + 154.61)이고, GPT 판정과 기록되지 않은 호출은 빠져 있습니다. 계획의 보고 기준은 $110이었고, 초과는 소유자가 미리 승인했습니다.

10. **`plugins/claim-routing/README.md`, "about 390 to 510 words"**
    - **맞는 내용:** `claim-ledger`가 531단어이므로 390~530입니다. 루트 README 두 개는 맞습니다. 이 파일은 플러그인과 함께 설치됩니다.

11. **기록 README, "`study.json` holds the arms, purposes and promises"**
    - **맞는 내용:** `mend`, `mend2`, `drop`, `mend3`가 없고 `final`까지만 있습니다. 찾아보기 시험의 채점 기준(p1~p3)도 기록에서 찾지 못했습니다.

12. **`README.md`, `README.ko.md`, `evidence.md`: "4 to 8 new cases a skill"**
    - **맞는 내용:** 모드는 14건(6 + 8)입니다. README도 위쪽에서는 14건이라고 적습니다.

13. **PR 본문의 빠진 곳**
    - "CHECKS"와 "DOCCHECK"가 채워지지 않은 채 남아 있습니다.
    - Activation 부분도 새로 썼는데 PR에는 없고 `provenance.json`에만 있습니다.
    - 원칙 비교표의 옛 본문에서 "2. Validity claims (truth, rightness, sincerity):" 줄이 빠졌습니다.

14. **작은 것 두 가지**
    - **`evidence.md`의 "0 of 11" 행:** 카페 공지에 요청하지 않은 줄이 들어갔다는 단서가 없습니다. 첫 검토의 8번 지적이 이 문서에서는 덜 고쳐졌습니다.
    - **`EXAMPLES.md` 예시 4, "came back to it only when she asked":** 그 전 응답이 이미 작년 등록을 동생에게 물어보라고 했습니다.

## 확인해서 맞은 것

- **수치:** 표 여섯 행과 합계, 계열별 수, 첫 판과의 비교, 거짓 진술 17/15/14와 78/89/96, 평균 단어 수, 첫 판의 표, 15/21과 13/21, 웹 조회 17/17과 11/11, 브리프 결과, 1,063회와 935판정, plugin eval 102/102와 120/120이 맞습니다.
- **인용:** PR의 한국어 인용 두 개와 `EXAMPLES.md`의 인용 및 번역이 원문과 맞습니다.
- **본문 비교:** 원칙 비교표는 13번의 한 줄을 빼면 글자까지 같습니다. "What changed" 표도 맞고, `texts/shipped/`는 배포된 `SKILL.md` 다섯 개와 같습니다.
- **첫 검토의 지적:** 1부 9건, 2부, 3부는 14번의 한 곳을 빼고 고쳤거나 공개적으로 답했습니다.
- **그 밖:** 두 README는 구조와 주장이 같고(4번과 12번의 오류도 같음), 단위 테스트 29개가 통과하며, `docs/evals/`의 다른 기록은 수정되지 않았습니다.

## 확인하지 못한 것

- **"9 of 15 tries":** 기록에는 불러오지 못한 시도가 5건만 남아 있습니다. 나머지 4건은 `plan.md`에만 있습니다.
- **"In no other case did a call fail"과 "no arm opened the two files":** 도구 호출 기록이 없어 확인할 수 없습니다.
- **하버마스 원전과 Stanford Encyclopedia의 내용:** 찾아보지 않았습니다.
- **`claude plugin validate`, ZIP 재생성, 실제 설치:** 실행하지 않았습니다.
- **비용의 달러 금액:** 응답 비용만 `runs.csv`와 맞춰 보았습니다.
