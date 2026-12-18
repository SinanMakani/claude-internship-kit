---
name: tailor-resume
description: Tailor the student's resume to one job posting by rewording, reordering and selecting facts from my-info/facts.md, never inventing anything. Outputs a one-page .docx and .pdf in the current wave folder. Use for /tailor-resume, "tailor my resume for <posting>", or as part of /apply.
---

# Tailor a resume to one posting

**The rule that matters most:** a tailored resume is a *selection and rewording* of true facts. Every bullet must trace back to `my-info/facts.md` or the base resume. No new numbers, tools, titles, responsibilities or outcomes, however small. If the posting wants something the student lacks, tell them. Don't add it.

## Inputs

- The posting. Fetch the URL or use the pasted text. Save the job description text next to the output as `<file stem>.jd.txt` so it can be re-read at interview time. Postings disappear.
- `my-info/facts.md`, `my-info/profile.md`, and the base resume. Use `my-info/base-resume.docx` if `/setup` made one, otherwise the student's original.
- The tracker row's **Why you fit** note, if there is one.

## Steps

1. **Pull the requirements out of the posting.** List the must-haves, nice-to-haves, and the posting's own key nouns (tools, processes, domain words). Note which ones the facts support, and how strongly.

2. **Plan the page.** For each section, decide:
   - **Order of sections.** Put the most relevant experience directly under Education. A strong project can go above a weaker job.
   - **Order of bullets within each entry.** The bullet that best matches the posting goes first. Recruiters skim the first one or two.
   - **What to cut.** Drop bullets and entries irrelevant to this role to stay on one page. Cutting is honest. Inflating isn't.
   - **The skills section.** Regroup and reorder skills so the posting's tools come first, using only skills in the facts. Group them by category, e.g. "CAD:", "Analysis & Software:", "Fabrication & Test:". Categories beat one long comma list.

3. **Reword, within the truth.**
   - Use the posting's vocabulary when it describes the *same thing* the student did. If they "checked parts against the rulebook" and the posting says "design verification", writing "design verification against competition rules" is fine.
   - Bullet shape: **strong verb + what + scale or number + result or why it mattered**. Keep every number exactly as it appears in the facts.
   - Don't raise the level of ownership. "Helped", "supported" and "contributed to" don't become "led" or "owned" unless the facts say so.
   - Keep tense consistent: present for current roles, past for finished ones.
   - Most bullets fit on one line. Two lines at most.

4. **Build the file.** Start from the base .docx (copy it) so fonts, margins and layout carry over, then edit the paragraphs with python-docx. Keep it **one page**. Check the page count after converting to PDF, and if it spills over, trim the weakest bullets rather than shrinking the font below about 10pt.

5. **Save** to the current wave folder (see `/apply`), or `applications/Tailored/` if this isn't part of a wave:
   `First_Last_Resume_<Company>_<RoleShort>.docx` + `.pdf`

6. **Report** in a few lines:
   - what you moved to the top and why (tied to the posting),
   - posting requirements the facts **don't** support. Be honest. The student may have a true fact to add.
   - anything to double-check.

## Self-check before saving

Go through the final resume line by line and find each line's source in `facts.md`. If a line has no source, rewrite or remove it. Then:
- [ ] One page, no orphaned headings, dates aligned
- [ ] Name and contact info exactly as in the profile
- [ ] The posting's top 3 requirements are visible in the top third of the page, where the facts support them
- [ ] No placeholder text, no leftover company name from another tailoring
- [ ] The PDF opens and looks the same as the .docx
