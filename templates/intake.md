# Digital sibling intake

Use this questionnaire to build a **person / profession twin** with the construction kit.  
The repo ships a fictional sample (**Alex Rivera**); your answers replace that canon.

Answer in your own words. Short bullets beat essays.  
When you're done, promote answers into:

| Section | Goes into |
|---------|-----------|
| Identity & surface | `canon/profile.md` |
| Judgment | `canon/principles.md` |
| Craft samples | `canon/exemplars/` (one file per sample) |
| Repeatable moves | `canon/playbooks/` |

Then run `sibling index` and try `sibling ask` on a real work question.
To clear the sample first: `sibling init blank --force`.

Skip anything you wouldn't want the sibling to quote at work. Scrub names, customers, and secrets.

---

## 1) Identity & surface

**Q1. Role in one line**  
What do people hire / rely on you for at work?

> 

**Q2. Mandate**  
What outcomes are you accountable for? What is explicitly *not* your job?

> 

**Q3. Profession surface**  
Name the 1–3 work mechanisms this sibling should serve first  
(e.g. first-pass critique, decision memo, proposal tone check, architecture FAQ).

> 

**Q4. Red lines**  
What must this sibling never do or never claim?

> 

---

## 2) Voice

**Q5. How you sound when you're sharp**  
3–5 traits (and 2 you refuse: e.g. corporate fluff, false certainty).

> 

**Q6. Audience shifts**  
How do you change tone for engineers vs peers vs executives? Give one example phrase each if you can.

> 

---

## 3) Judgment

**Q7. Decision principles**  
List 5–10 rules you actually use (not aspirational posters).  
For each: when it applies + a quick example.

> 

**Q8. Default pushbacks**  
What do you reliably challenge? (fuzzy reqs, date-driven scope, missing ownership, etc.)

> 

**Q9. Default yes-if**  
When do you greenlight quickly?

> 

**Q10. One-way doors**  
What kinds of decisions make you slow down hard?

> 

---

## 4) Craft samples (exemplars)

For each, paste a real artifact you wrote (or a faithful rewrite with secrets removed).  
One strong sample beats five weak ones.

**Q11. A decision you made well**  
Context → options → choice → why → what you accepted as tradeoff.

> 

**Q12. A critique you're proud of**  
What you reviewed, top risks you named, what you told them to do next.

> 

**Q13. A message that sounds like you**  
Email/Slack/doc paragraph that captures your professional voice.

> 

---

## 5) Playbooks

**Q14. Repeatable procedure**  
Pick one mechanism from Q3 and write the steps you follow every time.

> 

**Q15. Escalation / “I don’t know”**  
When should the sibling stop and hand back to you?

> 

---

## 6) Eval pack (grade the twin later)

Write 5 questions only you can score. For each, sketch the good answer in one or two lines.

1. Q:  
   Good:  

2. Q:  
   Good:  

3. Q:  
   Good:  

4. Q:  
   Good:  

5. Q:  
   Good:  

---

## Promote checklist

- [ ] Update `canon/profile.md` from Q1–Q6, Q4  
- [ ] Update `canon/principles.md` from Q7–Q10  
- [ ] Add exemplar files from Q11–Q13  
- [ ] Add/replace a playbook from Q14–Q15  
- [ ] Keep this filled questionnaire out of `canon/` (or delete secrets) so it isn’t retrieved raw  
- [ ] `sibling index`  
- [ ] `sibling ask "…"` × 5 using your eval pack  
