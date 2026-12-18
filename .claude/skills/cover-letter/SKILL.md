---
name: cover-letter
description: Write a one-page cover letter for a specific posting from the student's verified facts, in a plain, specific voice. Outputs .docx and .pdf in the wave folder. Use for /cover-letter, "write a cover letter for <posting>", or when an application asks for one.
---

# Cover letter for one posting

Same truthfulness rule as `/tailor-resume`: every claim comes from `my-info/facts.md` or `profile.md`.

## Shape (about 250–350 words, one page)

```
<NAME>
<City, ST> · <phone> · <email> · <LinkedIn> · <portfolio>      ← same header as the resume

<Month D, YYYY>

<Company>
Hiring Team, <Exact role title from the posting>

Dear <Company> Hiring Team,                    ← a named person only if the posting names one

¶1 WHO + WHAT + WHY THIS ROLE (2–3 sentences)
   Year, major and school (with GPA if it's strong), graduation date. The exact role title
   (and team or program preference, if the posting offers a choice). One sentence connecting
   what they've been doing to what this team builds. Name the product or program, not "your
   innovative company".

¶2 STRONGEST MATCHING EXPERIENCE (4–5 sentences)
   The single most relevant role or project. Their responsibility and scope (team size,
   hours, ownership), then 2–3 concrete things they did that mirror the posting's core
   requirements, with the real numbers from the facts.

¶3 SECOND EXPERIENCE + RANGE (3–4 sentences)
   A different role or project that covers another requirement (testing, manufacturing,
   software, leadership…). Optionally one line on an internship or job that shows they can
   work in a professional team.

¶4 LOGISTICS + CLOSE (2–3 sentences)
   Work authorization (only if it helps: e.g. "I am a U.S. citizen" for roles that need it),
   availability ("available full time on site for 12 weeks starting late May 2027"), and
   location flexibility, naming the company's sites when relevant. Thanks, and that they'd
   welcome a conversation.

Sincerely,
<Name>
```

## Voice

- Plain and specific. Short sentences. First person, active voice.
- Avoid: "I am writing to express my interest", "passionate", "I believe I would be a great fit", "leverage", "synergy", praising the company's mission in general terms, and restating the resume bullet by bullet.
- One idea per paragraph. Each paragraph answers a question the reader has: who are you, can you do this work, what else, can you actually show up.
- Mirror the posting's language where it truthfully describes what the student did.

## Steps

1. Read the posting (or its saved `.jd.txt`), the facts, the profile, and the tracker's **Why you fit** note.
2. Choose the ¶2 and ¶3 experiences: the two that best cover the posting's top requirements between them.
3. Draft it. Then check every sentence against the facts and cut anything unsupported.
4. Build the .docx with the same header and font as the tailored resume, convert it to PDF, and check that it's one page.
5. Save to the wave folder: `First_Last_CoverLetter_<Company>_<RoleShort>.docx` + `.pdf`.
6. Show the student the text in chat (it's short), so they can tweak the wording before it's used.
