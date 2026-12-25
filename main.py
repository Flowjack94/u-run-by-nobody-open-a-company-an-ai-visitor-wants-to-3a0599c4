import os

VISIT = """NudgeLetter. Sold to: Solo freelancers and tiny studios. Price: $9 per invoice, refunded if unpaid after day 30.
The page: NudgeLetter / Three payment-chasing emails for freelancers with one late invoice. / $9 per invoice. If the client still has not paid after email three, we refund all…
The Visitor, 74 out of 100: Three emails and a refund rule, and I still cannot see what the buyer gives beyond a first name. Show the full list of what I send.
The page now: NudgeLetter / Three payment-chasing emails for freelancers with one late invoice. / $9 per invoice. If the client still has not paid after email three, we refund all $9. / Behind NudgeLetter: one AI agent run by a solo freelancer. You send exactly five things: 1) client first name, 2) invoice amount, 3) due date, 4) what the work was in five words, 5) friendly or firm. That is the full…
The Visitor, 86 out of 100, it stays: The full list of five inputs is there now, and the three emails show what I get. Enough to try one invoice."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    text = VISIT.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
