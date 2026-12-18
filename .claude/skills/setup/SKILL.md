---
name: setup
description: Onboard a student to the internship kit. Read their resume from my-info/, ask what fields they want to work in plus the basics application forms need, and write my-info/profile.md and my-info/facts.md. Use when the student says /setup, "get started", "here's my resume", or when profile.md is missing.
---

# Setup: resume + target fields → profile and fact bank

Goal: after this, every other workflow can run without asking the student the same questions again.

## 1. Read the resume

- Look in `my-info/` for a PDF, .docx, .txt or .md that isn't `README.md` or `profile.example.md`. If several look like resumes, ask which is the current one.
- If there's none, ask the student to drop it in `my-info/`, or paste the text into chat. If they paste it, save it as `my-info/resume.md`.
- Read it fully. For .docx, use python-docx and include tables. Resumes often use tables for layout.

## 2. Write `my-info/facts.md`: the fact bank

This is the only source tailoring may draw from. Build it before asking questions, since it tells you what's missing.

Format, one section per entry on the resume:

```markdown
## <Org or project>: <Role>   (<Location>, <Start> – <End>)
- <fact, as specific as the resume is: numbers, tools, scope, outcome>
- …
Skills shown here: <tools, methods, domains this entry evidences>

## Education
## Skills (as listed)
## Activities / leadership
## Extra facts (from conversation)
- <anything true the student tells you later that isn't on the resume, with the date they said it>
```

Rules:
- Copy facts faithfully. Split compound bullets into separate facts. Keep every number exactly as written.
- Don't upgrade wording ("helped with" must not become "led").
- Under each entry, list the skills it *evidences*. This is what makes tailoring fast later.
- At the bottom, add a **"Gaps to ask about"** list: vague bullets with no scale or result ("helped with lab experiments": which tests? what equipment? any number?). You'll ask about the top few in step 3.

## 3. Ask the student (one message, short)

Ask in a single compact message. Don't do a long interview. Pre-fill from the resume what you can, and only ask what's missing. Always ask:

1. **What fields do you want to work in?** List them, most important first. Broad is fine ("aerospace") and so is specific ("thermal design for satellites"). Also ask about kinds of work (design, test, manufacturing, research, data, software…) and kinds of companies, if they have a preference.
2. **Any companies you especially want, or want to avoid?** The "want" ones go on a watch list that gets checked every refresh.
3. **Term and timing:** summer internship, co-op or either; which year; when they're available and for how long.
4. **Location:** preferred places, and whether they'll relocate or work remote.
5. **Form basics** the resume doesn't show: full legal name, expected graduation (MM/YYYY), start date, work authorization and sponsorship, GPA if not on the resume, LinkedIn/portfolio links.
6. **Optional:** test scores; voluntary self-ID answers (tell them it's fine to skip, in which case forms get "decline to answer").
7. **Two or three gap questions** from the fact bank: the bullets where a number or specific would help most. Make clear you will only use what they tell you.

Then write their answers into `my-info/profile.md`, using the structure of `my-info/profile.example.md`. Add any gap answers to `facts.md` under the right entry, marked "(added <date>)".

If they answer only some questions, save what you have and carry on. Mark the rest "ask later" so `/apply` asks before it needs them.

## 4. Quick resume check (brief)

Give 3–5 specific, high-value fixes, not a full rewrite. For example: bullets with no result, a skills section missing tools their bullets show, a weak first line under the most relevant experience, inconsistent dates, more than one page. Offer to make a cleaned-up **base resume** (`my-info/base-resume.docx`) that applies them. Use only facts already in the bank, and get the student's OK first.

## 5. Make sure the private files stay private

Confirm `.gitignore` covers `my-info/*` (except the README and example) and `applications/`. If the student cloned with git, run `git status` and check that their resume and profile don't appear as files to commit.

## 6. Hand off

End with a short summary: their target fields as you understood them, any profile items still missing, and the next step, usually: "Run `/find-internships` and I'll build your tracker."
