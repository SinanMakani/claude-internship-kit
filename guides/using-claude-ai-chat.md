# Using the kit in claude.ai chat (no Claude Code)

Claude Code gets the full experience: it reads files on your computer, writes Word and Excel files, and fills out forms in a browser. If you only use claude.ai (web, desktop or mobile chat), you can still use most of the kit through a **Project**.

## Set it up once

1. Download this repo (green **Code** button → **Download ZIP**) and unzip it.
2. In claude.ai, open **Projects** → **Create project**. Call it something like "Internship search".
3. **Project knowledge:** upload these files:
   - `CLAUDE.md`
   - `guides/playbook.md`
   - each `SKILL.md` from `.claude/skills/` (setup, find-internships, tailor-resume, cover-letter, apply, interview-prep). On Mac/Linux the `.claude` folder is hidden. Press Cmd+Shift+. in Finder to show it.
   - **your resume** (PDF or Word)
4. **Project instructions:** paste this:

   > Follow CLAUDE.md and the SKILL.md workflows in project knowledge. Treat the "/name" commands as names for those workflows. I don't have the my-info/ or applications/ folders here, so keep my profile and fact bank as documents I can save into project knowledge, and give me the tracker as a downloadable spreadsheet. Never invent facts about me.

5. Start a chat in the project and say: **"Run setup."** Answer its questions, including **the fields you want to work in**.
6. Claude gives you `profile.md` and `facts.md`. Download them and **add them to the project knowledge**, so every future chat in the project knows them.

## Day to day

- "Find internships" → Claude searches (turn on web search) and gives you a tracker spreadsheet to download. Re-upload the latest version to the project when it changes.
- "Tailor my resume for this posting: <paste the job description>" → you get a Word file or the text.
- "Write a cover letter for it."
- "Help me fill out this application." Claude gives you the answers to paste. You fill the form and submit it yourself.
- "I have an interview with <company> on <date>" → prep guide and mock interview.

## Optional: upload the commands as Skills

If your plan has **Skills** (Settings → Capabilities → Skills), you can upload each folder under `.claude/skills/` as its own skill: zip the folder (e.g. `tailor-resume/` with its `SKILL.md` inside) and upload the zip. Claude will then use those workflows in any chat, not just the project.

## What's different from Claude Code

| | Claude Code | claude.ai chat |
|---|---|---|
| Reads your resume file | ✓ | ✓ (uploaded) |
| Saves profile and facts automatically | ✓ | you re-upload them to the project |
| Tracker spreadsheet | updated in place | downloaded each time |
| Tailored .docx + .pdf | ✓ | ✓ (download) |
| Fills application forms | ✓ in a browser | gives you answers to paste |
