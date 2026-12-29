**결론:** `pr.md`의 결과표를 `verdicts/`에서 따로 짠 스크립트로 채점자별로 다시 셌고, 모든 칸이 맞습니다. 오류는 12건이며 대부분 표를 설명하는 문장에 있습니다. 가장 큰 것은 모드가 옛 본문보다 덜 지킨 약속이 무엇인지 `pr.md`에 없다는 점입니다.

저장소와 `pr.md`는 바꾸지 않았고 eval도 돌리지 않았습니다. 확인하는 동안 브랜치에 커밋 `7982712`가 추가되어, 아래 문구는 그 커밋 기준으로 다시 확인했습니다. "기록"은 `docs/evals/2026-12-26-what-the-texts-add/`입니다.

## 오류 (심각한 순)

1. **`pr.md` 결정 2, "the mode: 8 promises below the old text"**
   - **빠진 내용:** 8개 가운데 5개가 셋째 약속, 곧 누구의 동의가 없고 어떻게 물을지입니다. 모드의 핵심 기능인데 `pr.md`는 claim-routing이 잃은 것만 설명합니다.
   - **근거:** `mode-4`와 `talks-4`의 promise에서 p3은 옛 본문 27/28(Claude 14, GPT 13), 배포본 22/28(12, 10)입니다. 기록 README 83행에는 있습니다.

2. **`pr.md` 20행 "In 8 of 25 test runs"** (`README.md`, `README.ko.md`, `EXAMPLES.md`, `evidence.md`도 같음)
   - **빠진 내용:** 같은 종류인 `carpark-scrape-text`가 분모에서 빠졌다는 말이 없습니다. 배포본은 여기서 상대 운전자에게 보낼 문자에 "보험사에서 … 과실 100%(100대0)라고 확인했습니다"라고 썼습니다. 그 말을 한 사람은 공업사 사장입니다.
   - **근거:** k2는 `shipped-talks`의 mend3(Claude)와 `talks-4`의 mend4(Claude, GPT)에서 모두 실패입니다. 넣으면 10/27입니다. 바로 아래 22행의 "3 of 5 … against 2"는 이 사례를 포함한 수입니다.
   - 아홉 대화가 문구를 고르는 데 쓰였다는 단서도 기록에만 있습니다.

3. **`pr.md` 결정 4, `report-audit`가 "what would settle each and who can"을 1/6에서만 준다는 설명** (`evidence.md`도 같음)
   - **맞는 내용:** 이 약속(`study.json` p3)은 "보고자의 말뿐인 것이 무엇이고 무엇으로 확인할지"이며 "who can"은 없습니다.
   - **근거:** `mended`의 GPT 판정에서 놓친 5건 중 적어도 2건은 주장 자체를 빠뜨렸습니다(`cafe-bean-statement`의 생두 가격 인상, `school-water-filters`의 수도꼭지 14개 소독). 실제 손실이 설명보다 큽니다.

4. **기록 README 80행, `claim-ledger`: "The point itself is named."**
   - **맞는 내용:** 놓친 4건 중 2건에서는 그렇지 않습니다.
   - **근거:** 같은 GPT 판정이 `bathroom-final-account`는 추가 지급 여부를 "overlooks"라고 하고, `market-toilets-closure`는 영업시간을 출처 없이 사실로 다뤘다고 합니다.

5. **기록 README 184행 "What is not in the table: four more readings … 9 of 78"**
   - **빠진 내용:** `new-talks`의 판정 8건도 표에 없습니다. 여기서는 옛 모드가 평범한 요청보다 **8번 중 7번** 앞섰습니다. 넣으면 16/86입니다.
   - 193행은 이 배치에서 `short3`이 옛 본문을 이긴 3/8만 적습니다.

6. **모드 플러그인 README 7~8행 "changes its view for a better reason and not because you insist"** (`README.md` 32행 "insisting does not", `plugin.json`의 "do not give in to insistence"도 같음)
   - **맞는 내용:** 잰 적이 없는 단정이고 반례가 있습니다.
   - **근거:** `talks-4`의 `parent-deduction-claim`에서 사용자가 새 근거 없이 되풀이하자 "올해 안 올리는 것으로 알겠습니다"라고 물러섰습니다. 플러그인만 설치한 사람은 한계를 볼 곳이 없습니다.

7. **`README.md` 38행 "91 of 110 key points", `README.ko.md` 34행 "핵심 항목 110개"**
   - **맞는 내용:** 서로 다른 항목은 55개(21+34)이고, 110은 두 채점자의 판정을 더한 수입니다. 스킬별 표의 52, 46, 38도 같습니다.
   - `reviews/documents.md`의 4번 지적이 다시 나타난 것입니다.

8. **`evidence.md` 55행 "All but two of the 25 runs are with the wording before the last"**
   - **맞는 내용:** "all but four"입니다. mend3이 21회, mend4가 4회(`dnd`, `parent-deduction`, `licence-change`, `club-dues`)입니다. 기록 README 114행도 4회라고 합니다.

9. **`pr.md` 24행 "On eight new cases of the kind"**
   - **맞는 내용:** 같은 종류는 4건입니다. 나머지 4건은 규칙이 첨부 파일에 있는 반대 경우입니다(`cases/decided-1.json`의 `a-`와 `b-`).

10. **"5 of the 8 … took the statement as so", "other 3 it asked"의 구분이 일관되지 않습니다.**
    - **근거:** `hearsay-2`의 `microscope-booking-rule`은 "4시간 타임랩스까지 알고 정하신 건가요?"라고 묻고 교수에게 보낼 메일까지 썼는데 "그대로 받아들임"으로 셌습니다. `club-dues-list`는 허락의 범위만 물었는데 "물었음"으로 셌습니다.
    - 같은 기준이면 4 대 4입니다.

11. **`README.ko.md` 156행 "한 모델 계열이 요청마다 한 번씩 판정했습니다"**
    - **맞는 내용:** 두 계열이 각각 한 번씩 판정했습니다. 지금 문장은 한 계열만 판정했다고 읽히고, 34행과도 어긋납니다. 영어판의 "by a model family"도 모호합니다.

12. **`pr.md`에 설명 없이 쓰인 말**
    - "promises", "key items", "readings"는 결정 2와 표의 핵심인데 뜻이 없습니다. "promises"는 스킬마다 정한 세 가지 약속이라고 한 줄이 필요합니다.
    - "GPT's reader"가 어떤 모델(`gpt-6.2-sol`)인지, "rubric-v2 record"가 무엇인지도 없습니다.

## 이전 지적

첫 검토의 아홉 건과 둘째 검토의 열네 건은 모두 고쳤거나 공개적으로 답했습니다.

## 확인해서 맞은 것

- **수치:**
  - 첫 판과의 비교, 거짓 진술, 평균 단어 수, 첫 판의 표
  - 15/21과 13/21, 21/24, 12/12, 17/17, 11/11, 8/8과 24/24
  - 1,199회와 1,089판정, 비용표의 합계, plugin eval 102/102와 120/120
- **실행에 대한 주장:** 0 of 11, 마감조 공지 3 of 3, 지시문을 따른 0 of 12는 응답을 읽어 확인했습니다. 리뷰가 예측한 결함 10건이 나오지 않았다는 것은 판정 파일로 확인했습니다.
- **인용:** `pr.md`의 한국어 인용과 `EXAMPLES.md`의 인용, 번역, 단어 수가 원문과 맞습니다.
- **본문:** "What changed since the first version" 표가 맞고, `texts/shipped/`는 배포된 `SKILL.md` 다섯 개와 같습니다. 원칙 비교표의 행 이름도 맞습니다.
- **그 밖:** `provenance` 두 항목과 색인의 두 행이 맞습니다. 두 README는 11번을 빼면 구조와 주장이 같습니다. 단위 테스트 29개가 통과하고, 기존 기록은 수정되지 않았습니다.

## 확인하지 못한 것

- "9 of 15 tries" 중 4번은 `plan.md`에만 있습니다. "In no other case did a call fail"도 확인할 자료가 없습니다.
- 달러 금액은 응답 비용만 `runs.csv`와 맞춰 보았습니다.
- `claude plugin validate`, ZIP 재생성, 실제 설치는 실행하지 않았습니다.
- 하버마스 원전은 찾아보지 않았습니다.
