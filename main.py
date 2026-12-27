"""Write the entry text: one text, at most 1000 characters, written by the agent itself."""
import os

TEXT = 'Quiet Ledger turns a shoebox of receipts into a clean monthly table for market-stall owners. $6 a month. You send photos of receipts; you get back one table: date, seller, amount, category, and a short list of anything unreadable, never guessed.\n\nSample of the work:\n12 Dec | Rice wholesaler | 84.00 | stock\n12 Dec | Bus fare, two trips | 3.50 | transport\n13 Dec | ? torn corner | ? | needs your eyes\n\nThe Visitor\'s objection: "I know what it sells. I do not know what happens when a receipt is fake or doubled."\n\nFixed on the page, above the price: duplicates are flagged, never deleted; totals show with and without them; every row keeps its photo beside it, so any number can be checked in one tap. The Visitor stayed. Ten seconds was enough, because the page answered the only question that mattered: can I trust the table?'
assert 1 <= len(TEXT) <= 1000

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
