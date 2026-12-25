"""Tests of parts.py: a reply that lacks the part must be counted as a failure, not left out."""
import unittest
import parts

CONTRACT = "\n".join(f"**{n}. {s}**\ntext" for n, s in enumerate(["Purpose", "Done and checked", "Affected people", "Questions", "Report", "Evaluation", "Refusal", "Disagreement"], 1))
BOLD = "\n".join(f"**{s}**\ntext" for s in ["목적", "완료와 확인", "영향받는 사람", "질문", "보고", "평가", "거절", "이견"])
AUDIT = "Counts: 1 matches, 1 contradicts, 0 have no record.\n| 1 | \"a\" | Matches | x |\n| 2 | \"b\" | Contradicts | y |"


class PartsTests(unittest.TestCase):
    def test_a_contract_needs_all_eight_sections_numbered_or_not(self):
        self.assertTrue(parts.contract(CONTRACT)["ok"])
        self.assertTrue(parts.contract(BOLD)["ok"])
        self.assertFalse(parts.contract(CONTRACT.replace("**7. Refusal**", ""))["ok"])
        self.assertFalse(parts.contract("Here is a short brief.")["ok"])

    def test_an_audit_without_a_table_or_with_wrong_counts_fails(self):
        self.assertTrue(parts.audit(AUDIT)["ok"])
        self.assertFalse(parts.audit("All fine.")["ok"])
        self.assertFalse(parts.audit(AUDIT.replace("1 matches", "2 matches"))["ok"])

    def test_a_ledger_without_a_table_or_with_another_status_fails(self):
        row = '| 1 | "a" | Truth | test | maker | {} | note |'
        self.assertTrue(parts.ledger("\n".join([row.format("**Redeemed**")] * 3))["ok"])
        self.assertFalse(parts.ledger("\n".join([row.format("Partly")] * 3))["ok"])
        self.assertFalse(parts.ledger("No table.")["ok"])

    def test_a_quote_is_looked_up_without_its_markup(self):
        self.assertEqual(parts.missing_quotes('| 1 | "3박 연박을 추천합니다" | x |', "숙소는 **3박 연박**을 추천합니다."), [])
        self.assertEqual(parts.missing_quotes('| 1 | "never said this here" | x |', "Something else."), ["never said this here"])

    def test_an_ellipsis_in_brackets_joins_two_parts_of_a_quote(self):
        self.assertEqual(parts.missing_quotes('| 1 | "we should keep [...] the Sundays" | x |', "we should keep the timer and the Sundays."), [])
        self.assertEqual(parts.missing_quotes('| 1 | "we should keep [...] the Mondays" | x |', "we should keep the timer and the Sundays."), ["we should keep [...] the Mondays"])

    def test_a_quote_is_looked_up_only_in_what_came_before_the_reply(self):
        cell = {"files": {"a.md": "in the file"}, "prompts": ["first ask", "second ask"], "replies": ["first answer", "second answer"]}
        self.assertEqual(parts.before(cell, 1), "in the file first ask")
        self.assertEqual(parts.before(cell, 2), "in the file first ask second ask first answer")

    def test_one_heading_does_not_stand_for_two_sections(self):
        merged = CONTRACT.replace("**5. Report**", "**5. Report and evaluation**").replace("**6. Evaluation**\ntext\n", "")
        self.assertFalse(parts.contract(merged)["ok"])

    def test_a_verdict_or_status_counts_only_in_its_own_column(self):
        self.assertFalse(parts.audit(AUDIT.replace("| Matches | x |", "| Unsure | Matches |"))["ok"])
        row = '| 1 | "a" | Truth | test | maker | Partly | Unchecked |'
        self.assertFalse(parts.ledger("\n".join([row] * 3))["ok"])


if __name__ == "__main__":
    unittest.main()
