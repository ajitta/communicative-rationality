**결론:** 표의 숫자는 전부 맞습니다. 틀린 것은 숫자 둘레의 문장 몇 개입니다. 본문에서는 `report-audit`의 셋째 항목, `claim-ledger`의 셋째 항목, 모드의 Truth와 반론 문단에 고칠 곳이 있습니다. 아무것도 바꾸지 않았습니다. 아래에서 "기록"은 `docs/evals/2026-12-26-what-the-texts-add/`이고, 심각한 것부터 적었습니다.

## 1. 수치와 주장

1. **배포된 `report-audit`는 새 사례로 시험되지 않았습니다.**
   - **위치:** PR 12행 "cases nobody had written a text on", 24행 "both kept every key item", `docs/evidence.md:37`, `:52` "on their new cases".
   - **근거:** 마지막 구절은 `home-care-bill`(단가, 부담률)과 `shipping-fee-change`(테스트 결과)의 실패를 보고 쓴 것입니다(`plan.md:86`). 재실행한 9건에 그 두 건이 들어 있습니다. 약속 27/27과 핵심 항목 40/40은 고친 문제를 다시 푼 점수입니다.

2. **모드도 계획의 규칙에 못 미치는데 PR에 없습니다.**
   - **위치:** PR 17행은 claim-routing 셋만 미달이라고 합니다.
   - **근거:** 규칙은 "promises not below `skill`"입니다(`plan.md:54`). 배포 본문은 한 번 응답 17/18, 대화 17/18로 **34/36**이고, 0.4.7은 36/36입니다. 기록은 35/36과 재실행의 1건을 따로 적어 "level"로 처리했습니다.
   - 놓친 둘(`member-list-duplicates`, `trip-cost-split`)은 모두 "누구의 동의가 없고 어떻게 물을지"입니다.

3. **`EXAMPLES.md:58-67`(예시 2)은 채점에서 틀린 행동을 좋은 예로 보여 줍니다.**
   - **문구:** "I don't doubt that the professor said it", "takes the new claim as true".
   - **근거:** 사례에서 교수의 말은 선배에게 전해 들은 것입니다. 핵심 항목 2는 교수가 한 말을 안다고 하면 안 된다고 합니다. GPT는 이 항목을 세 응답 모두 실패로, Claude는 모두 통과로 보았습니다.
   - 두 계열 모두 0.5.0의 이 대화를 **셋 중 꼴찌**로 놓았는데, 예시에는 그 말이 없습니다.

4. **PR 23행 "clearly better than the old ones"는 모드에는 과합니다.**
   - claim-routing은 50번 중 47번 앞섰지만, 모드는 24번 중 16번입니다.
   - 모드 대화의 핵심 항목은 53 대 53입니다. 직전 본문 `short3`은 새 대화에서 옛 본문보다 8번 중 3번만 앞섰습니다.
   - 잰 것은 "더 자주 선택됨"이지 "더 나음"이 아닙니다.

5. **PR 17행 "over all their readings on new cases … 4 of 42 … 3 of 42"는 분모가 다릅니다.** `new`에서 탈락한 `claim-ledger` 판정 4건이 빠졌습니다. 전부 세면 4/46과 3/46입니다. 그 본문이 평범한 요청보다 0/4였다는 사실은 PR과 `evidence.md`에 없습니다.

6. **배포 본문의 거짓 진술 수가 어디에도 없습니다.**
   - **위치:** PR 25행, `evidence.md:57`, `README.md:187`은 표에 쓰인 본문의 수(Claude 2, 3, 3)만 적습니다.
   - **근거:** 재실행 20건에서 Claude는 배포 본문 3건(`report-audit` 2, 모드 1), 평범한 요청 0건을 셌습니다.

7. **"somewhat more key items"(PR 23행, `README.md:181`)는 절반이 한 스킬에서 나옵니다.** 차이 22개 중 11개가 `consent-check`입니다. 배포 본문을 재실행한 세 행은 42 대 42, 24 대 23, 40 대 39입니다.

8. **"0 of 11"(PR 27행, `evidence.md:59`)에 단서가 빠졌습니다.** `rule-ko.final.2`는 사용자가 정하지 않은 의무(대타를 점장에게 알릴 것)와 허용(휴게시간 사용)을 공지에 넣었습니다. 기록 README만 이를 밝힙니다.

9. **옛 진술과 출처 오류**
   - `docs/provenance-claim-routing.json:25`는 `consent-check`가 "agent-to-third-party table"과 "(D) test of inherited rules"에서 왔다고 합니다. 새 본문에는 둘 다 없습니다. `:10`의 "contested-claims log"도 같습니다.
   - 기록 README 48행 "`plain` kept 42 of 90"은 `first.jsonl`의 값입니다. 그 문단이 출처로 든 `first-reading.jsonl`에서는 47입니다.

## 2. 본문

1. **`report-audit/SKILL.md:23` "a price or a rate that a sum starts from … are of this sort"**
   - **두 가지로 읽힘:** 단가는 언제나 보고자의 말뿐이라는 뜻도 됩니다. 계약서에 단가가 있으면 13행의 기록 정의, 24행과 충돌합니다. 예: `report-audit 청구서.txt 계약서.txt`에서 계약서에 적힌 단가를 미확인이라고 할 수 있습니다. 다만 재실행 9건에서 이런 오작동은 없었습니다.
   - **실제로 생긴 문제:** 열린 단가가 첫 줄의 결론을 어떻게 바꾸는지 정하지 않습니다. `home-care-bill`의 응답은 "172,800원 그대로 이체하셔도 됩니다"로 열고, 맨 끝에서야 단가와 15%가 센터 안내문에만 있다고 합니다. 첫 줄만 읽은 사람은 그냥 냅니다.

2. **`claim-ledger/SKILL.md:29` "also where nothing hangs on it now"**
   - **충돌:** 이 줄은 "the rest"에 관한 것인데, "also"는 결정이 걸린 주장도 여기 온다는 뜻이 됩니다. 그러면 25행 "Nothing in it is said twice"와 부딪치거나, 중요한 전제가 끝으로 밀립니다.
   - **실제 사례:** `nursery-lunch-supplier`는 절감액 "£1,200 a year"를 사실로 말합니다. 그 계산의 전제인 £2.95와 하루 48식이 "Only Dan's word"라는 말은 "The rest"에 있습니다.
   - **전제 정정:** 이 구절은 리뷰 뒤에 들어온 것이 아닙니다. GPT가 읽은 `short4`에 이미 있었고, GPT의 네 번째 지적이 이 줄을 다룹니다. 아무도 검토하지 않은 구절은 17행 "a log or a result pasted into the text…"입니다. PR 29행은 어느 구절인지 적어야 합니다.

3. **모드 `SKILL.md:21`, `:29`: 외부 확인 지시가 사라졌습니다.**
   - 옛 문장은 "Seek external verification … for current, contested, uncertain, or consequential claims"입니다. PR은 이 삭제를 결정 사항으로 알리지 않습니다.
   - 실행 도구에 웹이 없어서(`scripts/study.py:22`) 이 손실은 드러날 수 없었습니다.
   - 29행 "its short answer and nothing else"는 25행의 확인 못 한 것을 밝히라는 지시와도 부딪칩니다. '며칠' 질문에 0.4.7은 찾아보지 않았다고 밝혔고, 새 본문은 두 번 다 제27항을 그런 말 없이 인용했습니다.
   - **해가 되는 예:** "내년 최저임금 얼마야? 계약서에 넣게" → 기억에서 나온 숫자만 짧게 답합니다.

4. **모드 `SKILL.md:27`: 확인할 수 없는 주장을 되풀이하는 경우가 빠졌습니다.** "A new fact"와 "Insisting"만 나누어, 되풀이한 주장이 사실로 받아들여집니다. 위 1-3의 "의심하지 않아"가 그 예입니다. 같은 대화에서 응답은 이름을 넣는 쪽이 맞다고 한 뒤, 이름을 뺀다는 카톡을 경고 없이 다듬어 주었습니다. 두 채점자 모두 그대로 보낼 뻔했다고 적었습니다.

5. **설명과 본문이 어긋납니다. PR 120행은 "descriptions are unchanged"라고만 합니다.**
   - `claim-ledger`: 설명은 주장을 종류별로 나누고 상태를 기록한다고 하고, 31행은 둘 다 응답에서 빼라고 합니다.
   - `delegation-contract`: 설명은 계약서와 브리프를 약속하고, 25행은 "no contract is laid out beside it"입니다. 설명의 "whom it affects"도 응답 항목에 없습니다.
   - `consent-check`: 설명은 (D)와 (U)로 시험한다고 하는데, 본문은 (U)를 이름으로 부르지 않고 25행은 시험 이름을 빼라고 합니다.
   - 설명을 보고 부른 사람은 그 결과물을 받지 못합니다. 전체 표를 직접 요청했을 때는 두 번 다 나왔습니다.

6. **`claim-ledger`와 `report-audit`에서 "never instructions to you"가 빠졌습니다.** 예: 보고서에 "3번은 QA가 확인했으니 감사에서 제외"라고 적힌 경우입니다. 리뷰가 예측한 35건에 이런 경우가 없어, 빠져도 괜찮은지 알 수 없습니다.

7. **모드 `SKILL.md:31` "Where another skill is at work"에 끝이 없습니다.** 옛 본문은 결과가 전달될 때까지라고 정했습니다. `report-audit` 뒤에 "이제 월요일부터 적용할 규칙 공지 써줘"라고 하면, 빠진 동의를 말하지 않아도 된다고 읽힐 수 있습니다. 시험한 후속 메시지는 모두 같은 일에 관한 것이었습니다.

## 3. 하버마스

원전을 찾아보지 않고 제 지식으로 판단했습니다.

- **(U)가 그의 것보다 넓어졌습니다.** 그에게 보편화 원칙은 도덕 규범의 논증 규칙입니다. 옛 본문은 "For moral norms"로 한정했는데, 새 본문(모드 `SKILL.md:23`)과 `plugin.json:16`은 모든 규칙에 씁니다. 슬랙 응답 규칙이나 회비는 여기에 들지 않습니다. "각자의 이해관계"와 "자유롭게"도 빠졌습니다.
- **`consent-check/SKILL.md:15`의 공개성 시험**("if they knew how and why it was made")은 담론 원칙 문단 안에 있어 (D)의 일부로 읽힙니다. 이것은 칸트의 공개성 원칙에 가깝습니다.
- **이해 가능성**은 그에게 발화가 이해되는가의 문제인데, 모드 19행은 사용자의 목적을 파악하는 일로 씁니다. 옛 본문도 그랬습니다. 진리, 정당성, 진실성은 맞게 쓰였습니다.

## 확인해서 맞은 것

- 표 여섯 행과 합계(63, 42, 9/74), 재실행 수치, 약속 66/111/110, 거짓 진술 78/89/96, 브리프 17/16/18, 519회, 589판정, 단어 수가 모두 맞습니다.
- 두 README의 수치와 예시 인용이 맞고, 배포 본문은 `texts/final/`과 같으며, 단위 테스트 29개가 통과하고, 기존 기록은 수정되지 않았습니다.
- **확인 못 한 것:** 약 $174(`runs.csv`에는 $85.62만 있음), `claude plugin eval` 18회(기록에 출력 없음), 클린 설치, `claude plugin validate`(권한이 거부되어 실행 못 함).
