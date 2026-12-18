# Your info goes here

1. **Drop your resume in this folder.** PDF or Word, any filename.
2. **Run `/setup` in Claude Code.** Claude reads the resume and asks you:
   - **what fields you want to work in** (the big one, e.g. "EV battery engineering, aerospace structures, robotics", or "product management at fintech startups"),
   - where you'd work, when you're available, your graduation date,
   - work authorization and a few other questions application forms always ask.

   It writes your answers to `profile.md` and makes `facts.md`, a list of every true fact from your resume. Claude tailors only from that list.

Prefer to type it yourself? Copy `profile.example.md` to `profile.md`, fill it in, then run `/setup` anyway. Claude will only ask about what's missing.

**Privacy:** everything in this folder except this README and the example is in `.gitignore`. Your resume and answers stay on your computer.

**Updating:** got a new project, job or grade? Tell Claude ("add to my facts: …") or run `/setup` again. Update `facts.md` before tailoring, so new applications use it.
