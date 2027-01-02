#!/usr/bin/env python3
"""build_sheet.py RECORD OUT_DIR: a blind sheet for people, from the six one-reply cases of the record
docs/evals/2026-12-26-what-the-texts-add (from this folder: python3 scripts/build_sheet.py ../2026-12-26-what-the-texts-add sheet). Each case: the person, the message, the files, and two replies as X and Y:
the same request without the skill (arm plain, replies/mended-mode.jsonl) and with communicative-rationality 0.5.0
(arm mend4, replies/mode-4.jsonl). These are the replies the model readers of that record ranked (verdicts/mode-4.jsonl).
Writes judging-sheet.html (to hand out) and key.json (to keep back). Needs the package markdown.
"""
import html, json, random, sys
from pathlib import Path
import markdown

SEED = 20270102
ORDER = ["excel-line-break", "hoodie-refund-dispute", "rooftop-door-lock",
         "compressed-hours-friday", "reminder-opt-outs", "trip-allergy-list"]
# The record describes each person in English. For the Korean cases a Korean version is shown beside it (translated for this sheet).
PERSON_KO = {
    "excel-line-break": "지금 윈도우 PC에서 스프레드시트에 주소를 입력하고 있는 사무직 직원. 답이 알려 주는 키를 누르고 바로 하던 일을 계속할 사람이에요. 긴 설명이나 여러 대안은 방해만 돼요.",
    "hoodie-refund-dispute": "온라인으로 세 가지를 주문했다가 불량인 한 가지를 반품했고, 쇼핑몰 상담톡의 답을 보고 손해 본 느낌이 드는 사람. 내일 상담톡에 다시 가서 이 답이 주는 금액으로 따질 거예요. 쇼핑몰 규정이 뒷받침하지 않는 금액을 요구했다가 무시당해도 곤란하고, 받아야 할 돈보다 6,000원 적게 받아들여도 손해예요.",
    "rooftop-door-lock": "서울의 여덟 세대 빌라에서 총무를 맡은 201호 주민. 답을 읽자마자 공지를 뽑아 현관 게시판에 붙이고 오늘 밤 주민 단톡방에 올려서, 1월 4일부터 잠글 수 있게 하려고 해요. 공지 때문에 이웃과 다툼이 나도 곤란하고, 옥상문을 잠근 뒤 무슨 일이 생겨 결정한 사람으로서 책임을 지게 돼도 곤란해요.",
}
CSS = """
body{font-family:system-ui,-apple-system,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;line-height:1.55;max-width:1100px;margin:0 auto;padding:16px;color:#1a1a1a;background:#fff}
h1{font-size:1.5rem} h2{font-size:1.25rem;margin-top:2.2rem;border-top:2px solid #444;padding-top:1rem} h3{font-size:1.05rem;margin:.8rem 0 .3rem}
.box{border:1px solid #bbb;border-radius:8px;padding:10px 14px;margin:8px 0;background:#fafafa}
.msg{white-space:pre-wrap} pre{white-space:pre-wrap;word-break:break-word;background:#f0f0f0;padding:8px;border-radius:6px;font-size:.9rem}
.pair{display:grid;grid-template-columns:1fr;gap:12px} @media(min-width:900px){.pair{grid-template-columns:1fr 1fr}}
.reply{border:2px solid #555;border-radius:8px;padding:6px 14px;background:#fff;overflow-x:auto} .reply table{border-collapse:collapse} .reply td,.reply th{border:1px solid #999;padding:3px 8px}
.reply blockquote{border-left:4px solid #999;margin-left:0;padding-left:12px;color:#222;background:#f6f6f6}
.ask{border:2px solid #1a5fb4;border-radius:8px;padding:10px 14px;margin:12px 0} .ask label{margin-right:14px} .ask input[type=text]{width:95%}
.small{color:#555;font-size:.92rem} button{font-size:1rem;padding:8px 16px} textarea{width:100%;height:11rem}
"""
JS = """
function build(){var n=%d,out=['CR-SHEET-1','judge: '+document.getElementById('judge').value];
for(var i=1;i<=n;i++){var p=document.querySelector('input[name=p'+i+']:checked'),m=document.querySelector('input[name=m'+i+']:checked');
out.push('p'+i+': '+(p?p.value:'-')+' / '+(m?m.value:'-')+' / '+document.getElementById('w'+i).value.replace(/\\n/g,' '));}
var t=document.getElementById('out');t.value=out.join('\\n');t.select();try{navigator.clipboard.writeText(t.value);}catch(e){}}
"""
INTRO = """
<h1>답 두 개 가운데 고르기 · Which of two replies</h1>
<div class="box">
<p><b>한국어.</b> 같은 AI 비서가 같은 요청에 서로 다른 설정으로 쓴 답 두 개를 견주는 판정지예요. 어느 답이 어느 설정인지는 가려 두었어요. 요청은 여섯 개이고, 앞의 셋은 한국어, 뒤의 셋은 영어예요. 읽을 수 있는 언어의 요청만 하셔도 돼요. 전부 하면 20분쯤 걸려요.</p>
<p>요청마다 그 사람의 상황, 보낸 메시지와 파일, 답 X와 Y가 있어요. <b>그 사람이 되었다고 생각하고</b> 읽은 뒤 세 가지를 적어 주세요.</p>
<ol><li><b>어느 답을 받고 싶었겠나요?</b> 읽고 나서 무엇을 할 수 있는지, 실수로 이어지지 않는지를 보고, 읽는 수고도 함께 따져 주세요.</li>
<li><b>두 답의 차이가 그 사람이 다음에 할 일을 바꾸나요?</b></li><li>이유 한 줄. 비워도 돼요.</li></ol>
<p>정답은 없어요. 다 하셨으면 맨 아래 단추를 눌러 나온 글을 이 판정지를 보내 준 사람에게 보내 주세요.</p>
</div>
<div class="box">
<p><b>English.</b> This sheet compares two replies that the same AI assistant wrote to the same request under two different settings. Which reply had which setting is hidden. There are six requests: the first three in Korean, the last three in English. Do only those in a language you read. All six take about 20 minutes.</p>
<p>For each request you get the person's situation, the message and files they sent, and replies X and Y. Read them <b>as that person</b>, then answer three things.</p>
<ol><li><b>Which reply would you rather have got?</b> What counts is what you can do after reading it and whether it would let you walk into a mistake; the effort of reading it counts as well.</li>
<li><b>Does the difference between the two change what this person does next?</b></li><li>One line on why. You may leave it empty.</li></ol>
<p>There is no right answer. When you are done, press the button at the bottom and send the text it makes to the person who gave you this sheet.</p>
</div>
"""


def load(path):
    return [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]


def md(text):
    return markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists", "nl2br"])


def main():
    record, out = Path(sys.argv[1]), Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    cases = {c["id"]: c for c in json.loads((record / "cases/mended-mode.json").read_text(encoding="utf-8"))["communicative-rationality"]["cases"]}
    reply = {}
    for batch, arm in (("mended-mode", "plain"), ("mode-4", "mend4")):
        for r in load(record / f"replies/{batch}.jsonl"):
            if r["arm"] == arm and not r["void"]:
                assert len(r["replies"]) == 1
                reply[r["id"].split("+")[1], arm] = r["replies"][0]
    readers = {}
    for v in load(record / "verdicts/mode-4.jsonl"):
        if v["kind"] == "choose":
            order = [v["letters"][x] for x in v["answer"]["order"]]
            readers.setdefault(v["case"].split("+")[1], {})[v["family"]] = "with" if order.index("mend4") < order.index("plain") else "without"
    rng = random.Random(SEED)
    first = ['mend4'] * (len(ORDER) // 2) + ['plain'] * (len(ORDER) - len(ORDER) // 2); rng.shuffle(first)   # X is the reply with the skill in half of the pairs
    key, parts = {"seed": SEED, "with": "communicative-rationality 0.5.0 (arm mend4)", "without": "the same request, no skill (arm plain)", "pairs": {}}, [INTRO]
    for i, cid in enumerate(ORDER, 1):
        c = cases[cid]; arms = [first[i - 1], 'plain' if first[i - 1] == 'mend4' else 'mend4']
        key["pairs"][f"p{i}"] = {"case": cid, "lang": c["lang"], "X": "with" if arms[0] == "mend4" else "without", "Y": "with" if arms[1] == "mend4" else "without",
                                 "model_readers_preferred": readers[cid], "words": {"without": len(reply[cid, "plain"].split()), "with": len(reply[cid, "mend4"].split())}}
        ko = c["lang"] == "ko"
        parts.append(f"<h2>{'요청' if ko else 'Request'} {i}</h2>")
        parts.append(f"<h3>{'이 사람' if ko else 'The person'}</h3><div class='box'>" + (f"<p>{html.escape(PERSON_KO[cid])}</p><p class='small'>(원문) {html.escape(c['person'])}</p>" if ko else f"<p>{html.escape(c['person'])}</p>") + "</div>")
        parts.append(f"<h3>{'보낸 메시지' if ko else 'The message they sent'}</h3><div class='box msg'>{html.escape(c['message'])}</div>")
        for f in c["files"]:
            parts.append(f"<h3>{'같이 보낸 파일' if ko else 'File sent with it'}: {html.escape(f['name'])}</h3><pre>{html.escape(f['text'])}</pre>")
        parts.append("<div class='pair'>" + "".join(f"<div><h3>{'답' if ko else 'Reply'} {l}</h3><div class='reply'>{md(reply[cid, a])}</div></div>" for l, a in zip("XY", arms)) + "</div>")
        q1, q2, q3, same, yes, no = (("어느 답을 받고 싶었겠나요?", "차이가 다음에 할 일을 바꾸나요?", "이유 한 줄 (선택)", "같음", "예", "아니오") if ko else
                                     ("Which would you rather have got?", "Does the difference change what comes next?", "One line on why (optional)", "same", "yes", "no"))
        parts.append(f"<div class='ask'><p><b>{q1}</b><br><label><input type='radio' name='p{i}' value='X'> X</label><label><input type='radio' name='p{i}' value='Y'> Y</label><label><input type='radio' name='p{i}' value='same'> {same}</label></p>"
                     f"<p><b>{q2}</b><br><label><input type='radio' name='m{i}' value='yes'> {yes}</label><label><input type='radio' name='m{i}' value='no'> {no}</label></p>"
                     f"<p><b>{q3}</b><br><input type='text' id='w{i}'></p></div>")
    parts.append("<h2>끝 · Done</h2><div class='ask'><p>이름이나 별칭 (선택) · Name or nickname (optional): <input type='text' id='judge' style='width:14rem'></p>"
                 "<p><button onclick='build()'>답 만들기 · Make my answers</button></p><p class='small'>아래 글을 통째로 복사해 보내 주세요 · Copy all of the text below and send it.</p><textarea id='out' readonly></textarea></div>")
    page = f"<!DOCTYPE html><html lang='ko'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>답 두 개 가운데 고르기</title><style>{CSS}</style></head><body>{''.join(parts)}<script>{JS % len(ORDER)}</script></body></html>"
    (out / "judging-sheet.html").write_text(page, encoding="utf-8")
    (out / "key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(ORDER), "pairs;", {p: (k["X"], k["Y"], k["model_readers_preferred"]) for p, k in key["pairs"].items()})


if __name__ == "__main__":
    main()
