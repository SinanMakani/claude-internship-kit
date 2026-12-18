# The playbook

This is the thinking behind the kit: what worked in a real internship search run with Claude. It's a 5-minute read.

## 1. One fact bank, many resumes

Write down every true fact about your experience once (`my-info/facts.md`): numbers, tools, team sizes, results. Every tailored resume is then just a *selection* of those facts, reordered and reworded for one posting.

Why it matters:
- **Tailoring gets fast.** Claude matches the posting to the facts instead of rewriting from scratch.
- **You can't get caught out.** Nothing appears on any resume that you can't explain in an interview, because nothing gets invented.
- **Adding a fact upgrades every future application.** Got a better number for a project? Add it to the bank once.

The best thing you can do for your applications is give Claude *specifics*: "designed a bracket" is weak, while "designed a bracket in SolidWorks, ran FEA across 6 load cases, cut mass 18%" is strong. Claude will ask about your vaguest bullets during `/setup`. Answer with real details.

## 2. Search wide, verify at the source

- Go beyond the famous names. Suppliers, mid-size companies and startups in the same field hire lots of interns and get fewer applicants.
- Keep a **watch list** of dream companies that haven't posted yet. Claude checks them on every refresh, so you hear the day something opens.
- Postings move, close and get re-posted constantly. Every role in the tracker gets checked on the company's own careers page, not just an aggregator. Some "internships" turn out to be full-time, PhD-only, or citizenship-restricted. Catch that before tailoring.
- Many big companies open summer internships in **August–October** of the year before. Others post in rolling waves through spring. Refresh every week or two.

## 3. Apply in waves

Do 3–6 roles at a time: pick them, tailor them, fill the forms, submit, log them. Smaller batches keep each application specific. Waves also make it obvious what's done and what's next.

Order within a wave: **closing soon** → **strong fit** → a couple of **stretches**. Stretches are worth it. Just don't let them crowd out the strong fits.

## 4. Claude fills, you submit

Claude can pre-fill forms, upload your files and draft short answers. You check everything and click Submit yourself. The kit is built this way on purpose:
- forms often parse resumes badly or reveal hidden required fields, and a human glance catches it,
- legal agreements and consent boxes should be your decision,
- passwords and accounts are yours. Claude never types them.

## 5. Login walls don't block the wave

Workday and similar systems need a separate account for every company. Logins fail, verification emails go missing, and accounts get locked. When that happens, the role gets **parked**: its files go into `applications/Login Pending/`, and a note records exactly what went wrong and what to try next. Then you move on, and come back to it later with fresh eyes (and a reset link used within a few minutes).

## 6. The tracker is the memory

`applications/tracker.xlsx` is how a fresh Claude session knows what you've done. Keep **My status** and **Date applied** accurate. Claude updates them when you confirm a submission, and never overwrites them on a refresh. The **Why you fit** column becomes your interview prep later.

## 7. Prep from what you actually sent

When an interview lands, prep starts from the exact resume and cover letter you submitted, plus the saved job description. Know every number on that page cold. Build 5–7 true stories in STAR form, and practice them out loud with Claude as the interviewer.

## Timeline that works

| When | What |
|---|---|
| Week 1 | `/setup`, fix the base resume, `/find-internships` |
| Every week | Refresh the tracker, then one or two waves |
| ~2 weeks after applying | Check the portal. If you have a contact, a short polite follow-up |
| Interview booked | `/interview-prep` right away, then practice twice before the day |
| After each interview | Thank-you note the same day, and write down what they asked |
