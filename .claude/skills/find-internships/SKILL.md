---
name: find-internships
description: Find internship and co-op openings in the student's target fields, verify each on the company's own careers page, and build or refresh applications/tracker.xlsx (Roles + Companies sheets). Use for /find-internships, "find me internships", "refresh my board", "what's open now", or "check <company>".
---

# Find internships → tracker

Read `my-info/profile.md` (fields, term, location, watch list, avoid list) and `my-info/facts.md` (to judge fit). If there's no profile, run `/setup` first.

## 1. Build the company list

Start from the student's fields. For each field, list companies in tiers:
- **Big, well-known names** in the field (most visible, most competitive).
- **Mid-size and fast-growing** companies. They often have more interns per applicant and earlier responses.
- **Suppliers and contractors** to the big names, and **startups**. Easy to overlook, and often good odds.
- **Every company on the watch list**, always, even if nothing is posted.
- Drop anything on the avoid list.

Favor companies with sites in the student's preferred locations, but don't exclude the rest unless they said "only".

Aim for about 30–60 companies on a first build. Ask before going much bigger. Quality of verification beats count.

## 2. Verify roles at the source

For each company, find its intern postings on its own careers system. Common patterns:

| System | Where postings live |
|---|---|
| Greenhouse | `job-boards.greenhouse.io/<company>` (older: `boards.greenhouse.io/<company>`) |
| Lever | `jobs.lever.co/<company>` |
| Ashby | `jobs.ashbyhq.com/<company>` |
| Workday | `<company>.wd1…wd500.myworkdayjobs.com/<site>`. Search "intern". Needs an account to apply. |
| SmartRecruiters / iCIMS / Taleo / custom | linked from the company's /careers page |

Greenhouse, Lever and Ashby have public JSON endpoints that are faster than pages:
`https://boards-api.greenhouse.io/v1/boards/<company>/jobs`, `https://api.lever.co/v0/postings/<company>?mode=json`, `https://api.ashbyhq.com/posting-api/job-board/<company>`. Filter the titles for intern/co-op.

For each role, confirm on the posting itself:
- the **term** matches (Summer 2027 vs Fall vs full-time). "University grad" or "new grad" roles are full-time, not internships.
- **eligibility**: degree level (some intern roles are PhD- or MS-only), major, and work-authorization or clearance requirements (U.S. person / citizenship required?). Check these against the profile.
- **location(s)**, and the **deadline** if one is stated.
- the **apply method**: direct form, Workday account, or email.

If a company has nothing open yet, still add it to the Companies sheet with status **Opens later** and a note on when it opened last year, if you can find it. Don't invent an expected date.

Job aggregators, LinkedIn and community-maintained lists (e.g. GitHub "Summer 2027 internships" repos) are good for *leads*. Confirm each one on the company's own site before it goes in the tracker.

## 3. Rate fit honestly

- **Strong**: the posting's core requirements match facts in `facts.md`, and the student is eligible.
- **Good**: most requirements match, and one or two are a stretch.
- **Stretch**: an interesting field, but thin evidence in the facts. Still worth applying to a few.
- **Ineligible**: wrong degree level, citizenship or clearance requirement not met, or the term doesn't match. Note it and leave it out of waves.

The **Why you fit** column cites the specific facts ("built test fixture in SolidWorks + ran pull tests ↔ 'design and validate test hardware'"), not adjectives. These notes are reused when tailoring.

## 4. Write the tracker

If `applications/tracker.xlsx` doesn't exist, create it:

```
python tools/new_tracker.py applications/tracker.xlsx
```

Then fill it with openpyxl. Keep the existing rows, add new ones, and keep the formulas and dropdowns intact. Columns:

**Roles sheet:** Company · Industry/field · Role · Apply (Open posting / Workday login / Email / Opens later) · Deadline / tag · Company status · Fit · Preferred-location site (Yes/No) · Locations · Why you fit · Notes · My status (dropdown: Not started, Applied, Interviewing, Offer, Rejected, Skipped) · Date applied · URL

**Companies sheet:** Company · Industry/field · Status (Open / Closing soon / Opens later / Closed) · Fit · Preferred-location site · Deadline / timing · Roles listed (formula) · Roles applied (formula) · Careers page · Locations

**Summary sheet:** a refreshed date, counts by status and fit, and the 5–10 roles to do next (closing soon first, then Strong fits).

Sort the Roles sheet by: closing soon → Strong → Good → Stretch → Opens later.

## 5. Refreshing an existing tracker

When the student asks to refresh:
- Re-check every **Not started** role's URL. Mark the ones that disappeared as Closed (don't delete them), and update deadlines.
- Re-check every **Opens later** company, **always including the watch list**. If a watch-list company posts something the student is eligible for, put it at the top of your reply.
- Look for new companies and roles in their fields.
- Never change **My status** or **Date applied**. Those are the student's record.
- Put the refresh date on the Summary sheet.

## 6. Report back

Keep it short:
- the count of roles found and verified, and how many are Strong fits,
- anything **closing within 2 weeks**,
- watch-list status, one line each,
- which roles need a **Workday or other account** (the student must create these themselves),
- the suggested next step: "Want me to start Wave 1 with these 4?" (see `/apply`).

If the session can publish artifacts or pages, offer a visual board version of the tracker too, but the .xlsx stays the source of truth.
