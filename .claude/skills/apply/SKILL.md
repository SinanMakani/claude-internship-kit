---
name: apply
description: Run a wave of internship applications. Pick 3–6 roles from the tracker, flag any that need an account login, tailor resumes and cover letters, pre-fill each application form in the browser and upload files, then stop for the student to review and submit, and update the tracker. Use for /apply, "start a wave", "apply to these", or "fill out this application".
---

# Apply in waves

A **wave** is a batch of 3–6 roles done together: pick them, tailor them, fill them, have the student submit, log them. Batching keeps the tailoring sharp and the tracker accurate.

Read `my-info/profile.md`, `my-info/facts.md` and `applications/tracker.xlsx` first.

## 1. Pick the wave

- Suggest roles from the tracker: **closing soon** first, then **Strong** fits, then a couple of **Good**/**Stretch** ones. Skip anything already Applied and anything marked Ineligible.
- Re-open each posting and confirm it's still live and the student is eligible (term, degree level, work authorization, clearance).
- **Flag login-gated roles up front.** Workday (`myworkdayjobs.com`), Taleo, iCIMS, SuccessFactors and similar need an account *per company*. Tell the student which roles these are **before filling anything**, so they can create or log into those accounts while you work on the rest. You never create accounts or type passwords.
- Confirm the list with the student, then create `applications/Wave <N> - <Mon DD YYYY>/`.

## 2. Make the files

For each role, run `/tailor-resume`, and `/cover-letter` if the form asks for one or the profile says "always". Put the files in the wave folder. Show the student a one-line summary per role of what was emphasized. Give the full text only if they ask, or for cover letters.

## 3. Fill the forms

Do the **non-login forms first**, then the login-gated ones once the student says they're signed in.

For each form:
1. Open the apply page in the browser.
2. Fill fields from `profile.md`. If a field needs an answer the profile doesn't have, **stop and ask**. Don't guess on anything factual. Save the answer to the profile so it's never asked again.
3. Upload the PDF resume (and cover letter) from the wave folder with the browser's file-upload tool. Do uploads one action at a time, not inside a batch of actions.
4. Short-answer questions ("Why this company?", "Describe a project…"): draft them from the facts, show them to the student, and only enter them once they're happy.
5. **Stop before Submit.** Tell the student the form is ready, and list anything you weren't sure about. They review and click Submit themselves.

Always ask the student first about:
- any legal agreement, attestation or signature,
- "consider me for other roles" / talent-community opt-ins,
- anything that costs money or shares data with a third party.

Defaults: text/SMS consent **No**. Self-ID questions use the profile's answers, or "decline to answer" if it has none.

### Form gotchas worth knowing

- **Conditional fields.** Answering one question can reveal a new required field. "Currently a student? Yes" often reveals an expected-graduation date, for example. Scroll back through the page after each answer. Some sites let you click Submit with a revealed field empty, then reject it on the server with a vague "An error has occurred". If you see that, look for an empty revealed field.
- **Disclosure boxes.** EEO or agreement checkboxes often stay disabled until the disclosure text has been scrolled to the bottom. Scroll inside the box itself, not the page.
- **Resume parsers** (Workday, Greenhouse "autofill from resume") often scramble dates, titles and bullets into the wrong fields. Check every parsed field against the profile and facts.
- **Dropdown search fields** (school, major, country) often need typing and then picking from the list. Typed text alone doesn't count as selected.
- **Date formats** vary (MM/YYYY vs a calendar picker vs separate month and year). Match the field.
- **Multi-page forms** sometimes lose data on Back. Go forward only, and re-check before the final review page.

### Workday and other account logins

- Each company has its own Workday tenant and its own account, even if the student has used Workday elsewhere.
- Verification and reset emails come from an address like `<company>@otp.workday.com` (or `myworkday.com`). Tell the student to check spam and use reset links quickly, since they expire.
- Repeated failed logins can lock the account for a while. Suggest waiting 30+ minutes, resetting again, typing the password by hand rather than pasting, or using a different email (e.g. their school email) for a fresh account.
- **If the login still fails, don't let it block the wave.** Park the role:
  - move its tailored files to `applications/Login Pending/<Company>/`,
  - add the role, URL, files and the exact error to `applications/Login Pending/README.txt`, with next steps to try,
  - put **"LOGIN PENDING – <system>"** in the tracker's Notes and leave My status as **Not started**,
  - carry on with the rest of the wave.

## 4. Log it

After the student confirms each submission:
- set **My status = Applied** and **Date applied = today** in the tracker. Use real dates, never formulas.
- add anything useful to Notes: a confirmation number, the portal URL, the recruiter's name, "referral from X".
- If the student submitted nothing for a role, leave it as Not started, with a note why.

## 5. Wrap up the wave

Report: the roles submitted, the roles parked (and why), the roles that still need the student's action, and the next suggested wave. Suggest a follow-up check in about 2 weeks (portal status, or a short note to a recruiter if they have a contact).
