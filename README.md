# Claude Internship Kit

A set of instructions that turns your own Claude into an internship-search assistant. It finds openings in the fields you care about, keeps a tracker, tailors your resume and cover letter for each role, helps fill out applications (you always click Submit yourself), and builds interview prep.

Everything here came out of a real internship search. Nobody's personal information is included. You add your own.

---

## What you need

- **Claude Code** (best). Use the **Code** tab in the Claude desktop app or the `claude` command in a terminal. It can read your resume file, write Word and Excel files, and use a browser to fill out applications.
- **claude.ai chat** also works, with fewer features. See [guides/using-claude-ai-chat.md](guides/using-claude-ai-chat.md).

## Quick start (3 steps)

1. **Get the kit.** Click the green **Code** button on this page, then **Download ZIP**, and unzip it. (Or run `git clone`.)
2. **Add your resume.** Put your resume (PDF or Word) in the [`my-info/`](my-info/) folder.
3. **Open the folder in Claude Code and type `/setup`.** Claude reads your resume and asks what fields you want to work in, plus a few other basics. It saves your answers to `my-info/profile.md`, so you only answer once.

That's it. Then just ask for what you want, or use a command:

| Command | What it does |
|---|---|
| `/setup` | Reads your resume, asks your target fields and basics, and builds your profile and fact bank |
| `/find-internships` | Searches company career pages in your fields and builds or refreshes your tracker spreadsheet |
| `/tailor-resume` | Makes a version of your resume for a specific posting, using only facts you've already given |
| `/cover-letter` | Writes a one-page cover letter for a posting |
| `/apply` | Prepares a batch ("wave") of applications and pre-fills the forms. You review and submit. |
| `/interview-prep` | Builds a study guide for an interview: company facts, likely questions, and your stories |

You can also just say it in plain words, like *"find me robotics or medical device internships near Boston"* or *"tailor my resume for this posting: &lt;link&gt;"*.

## Rules Claude follows here

These are in [CLAUDE.md](CLAUDE.md). The important ones:

- **It never makes things up.** Tailoring only rewords and reorders facts from your own resume and answers. If a posting wants something you don't have, Claude tells you rather than adding it.
- **You submit.** Claude fills out forms and can upload your files, but it won't click Submit, sign, or accept agreements without asking you each time. It never types your passwords or creates accounts for you.
- **Your info stays on your computer.** `my-info/` and `applications/` are listed in `.gitignore`, so your resume and tracker won't get uploaded if you fork this repo.

## What's in here

```
CLAUDE.md                 Rules and workflow Claude follows in this folder
my-info/                  YOUR resume and profile go here (private, not uploaded)
  profile.example.md      What the profile looks like, if you'd rather fill it in yourself
.claude/skills/           The commands above (one folder each, with a SKILL.md)
guides/
  playbook.md             The strategy behind it all, for you to read
  using-claude-ai-chat.md How to use this without Claude Code
tools/new_tracker.py      Makes the tracker spreadsheet (Claude runs it for you)
applications/             Created on first use: tailored resumes, letters, tracker
```

## Tips

- Start with `/setup`, then `/find-internships`. The tracker it builds drives everything else.
- Apply in **waves** of 3 to 6 roles. Claude tailors the files for the whole wave, then walks the forms with you.
- Read [guides/playbook.md](guides/playbook.md) once. It's short and explains *why* the kit works the way it does.
- Claude can be wrong about deadlines and openings. Always open the posting before you apply.
