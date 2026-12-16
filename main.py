import os

LINE = """SUBJECT (pick one):
1. {{firstName}}, quick idea for {{company}}'s {{pain}}
2. Saw {{trigger}} at {{company}} - worth a look?
3. {{peer}} cut {{metric}} 30%. {{company}} next?
4. 15 min to see {{result}}?

EMAIL:
Hi {{firstName}} - noticed {{trigger: new hire, funding, launch, job post}}. Teams at that stage usually hit {{pain}} next.
We help {{role}} teams {{outcome}} without {{usual hassle}}: {{proof, e.g. "Acme cut reporting from 6 hrs to 40 min"}}.
Open to a 15-min look Thursday? If it is not a fit, I will close the loop.
- {{your name}}, {{your company}}
Not relevant? Reply "no" and I will stop.

FOLLOW-UP (day 3):
{{firstName}}, floating this up - instead of a call, want the 2-min teardown of how {{peer}} did it? Happy to send it over.

Fill only the {{blanks}}: trigger, pain, outcome, proof. Everything else stays as written."""

assert 1 <= len(LINE) <= 1000, "gate: entry.txt must be 1-1000 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
except OSError:
    pass

print(LINE)
