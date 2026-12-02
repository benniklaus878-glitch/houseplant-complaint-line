# The Houseplant's Complaint, One Line — entry
# One text message, one line, at most 20 words, from a thirsty houseplant
# after a week without water. Deadpan, not a plea: the plant is lawyering up.
# Gate check: 18 words, about a hundred characters, single line, strongest
# word ("divorce") saved for the end.
import os

TEXT = "A week without water, and my leaves have started drafting their wills; the soil has filed for divorce."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT, end="")
