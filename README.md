> **Note:** The scout is a skill: a folder with a `SKILL.md` that an AI agent reads. The format is the [Agent Skills](https://agentskills.io) standard.

# Hackathon scout

I have an AI agent whose only job is finding hackathons. It reads the listings, scores each hackathon from 1 to 5 for how well it fits me, and writes one page with its top picks.

This repo is its instructions, written as a skill your own agent can use, and a page it wrote. The skill doesn't run by itself: you ask, it answers. [What you need for a weekly scout](#a-weekly-scout-needs-more-than-this) is further down.

Start here:

- [The scout's instructions](skills/hackathon-scout/SKILL.md)
- [A page it wrote, 3 December 2026](examples/2026-12-03.md)
- [Try it with one hackathon](#try-it-with-one-hackathon)
- [My hackathon guide](https://github.com/richard7ao/hackathon-guide): what I do once I've picked one
- [What are skills?](https://support.claude.com/en/articles/12512176-what-are-skills), from Anthropic

# About this repository

I'm Richard, a founding engineer in London. I build with a team of AI agents, and the scout is one of them.

**What it does.** It finds hackathons and open competitions worth entering for one person. It never registers, pays or agrees to terms for me. When I pick one, it hands it to the agent that builds, with the rules, the judging criteria, the sponsor tracks, the required tech and the deadlines.

**Where it looks.** Devpost, London Hackathons and HackathonHub in its first scan. Three quant and finance sites were added the same day. Six more are planned and not covered yet. The [full list](skills/hackathon-scout/SKILL.md#sources) says which is which.

**How it scores.** Each hackathon gets a fit from 1 to 5 and a one-line reason. It is a judgement, not a formula. These move a score up:

- I can enter alone
- cash prizes, especially for several places
- few likely entrants
- the theme matches something I already build
- the work can be reused for another entry
- sponsor credits

Needing a team, too little time, an unfamiliar platform and prizes that are mostly passes move it down. Rules I can't meet take it off the list: students only, partners only, residency. [The whole rubric](skills/hackathon-scout/SKILL.md#ranking-fit-1-to-5) is in the instructions.

**When mine runs.** My scout is set to scan every Monday at 08:00 London time, and to send nothing when nothing is new. The system my agents live in wakes it up and keeps its list; neither is in this repo. By 23 December 2026 it had written one page, on 3 December, and was paused until I asked for scans again.

**What it isn't.** Copying the skill doesn't start a scout. It's a page of instructions that an AI agent follows when you ask. There is no schedule in it and no memory between chats. One small script comes with it.

The layout follows [anthropics/skills](https://github.com/anthropics/skills) (211,020 stars on 23 December 2026): one folder for the skill, with a `SKILL.md` inside, and this README in the same order as theirs.

## Disclaimer

**The example page is dated.** Deadlines pass and prizes change. By 23 December 2026, six of the online ones had closed, three London ones had happened, and six entries didn't match what the hackathon's page said. Check every fact on the hackathon's own page before you register.

The scores are the scout's judgement for my profile, not yours. Put your own profile in and test it before you rely on it.

# What's in here

- [./skills/hackathon-scout](./skills/hackathon-scout): the scout. Its `SKILL.md`, and one helper in `scripts/`
- [./examples](./examples): the page it wrote on 3 December 2026
- [./LICENSE](./LICENSE): MIT, so you can copy it and change it

# Try it with one hackathon

This works today, with nothing scheduled and nothing saved. Give the agent the skill, then a link to one hackathon:

```
Is this one worth
entering for me?
One score, one line why.
[link]
```

If it can't open the page, give it these instead of the link:

```
Name, date, place:
Deadline:
Who can enter, team size:
Prizes:
What to submit:
```

You get a score from 1 to 5, one line saying why, and what's still not known.

One of my agents tried this in Claude Code on 23 December 2026, with the link to Twilio's $30,000 hackathon. Devpost refused to show it the page, so it used Devpost's listing and a second site, and said which fact came from where. The answer:

> **Fit: 4/5.** The Twilio Voice AI Hackathon is online, allows solo entry, suits your AI skills and pays $30,000 across 10 cash prizes, with about a month left; the catch is the crowd, with 7,295 already registered.

On 3 December the scout gave the same one a 5. It's a judgement, and this time it minded the crowd.

One of my agents also ran a whole scan with the skill on 23 December, as a test. It listed 102 events, skipped 53 of them and scored the other 49 from 2 to 5. Devpost refused its hackathon pages again, so for those it used Devpost's listing and other sites, and said which.

# Try it in Claude Code, Claude.ai and the API

## Claude Code

Get the repo and copy the skill into your personal skills folder. This is for the terminal on a Mac or Linux:

```
git clone https://\
github.com/richard7ao/\
hackathon-scout
cd hackathon-scout
mkdir -p ~/.claude/skills
cp -r \
  skills/hackathon-scout \
  ~/.claude/skills/
```

Now open the copy, `~/.claude/skills/hackathon-scout/SKILL.md`, and replace my profile with yours. Do it before you use it, or it scores for me.

Then start Claude Code and type `/hackathon-scout`, or ask for what you want: "Is this one worth entering for me?" Claude Code's own page on [skills](https://code.claude.com/docs/en/skills) covers the folder and the command.

## Claude.ai

First replace my profile with yours in `skills/hackathon-scout/SKILL.md`. Then zip that `hackathon-scout` folder and upload the ZIP as a custom skill. Anthropic's steps are in [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

## Claude API

The API takes custom skills as an upload. [Anthropic's guide](https://platform.claude.com/docs/en/build-with-claude/skills-guide) says they run in a container with no network access, and a fresh one each time unless you reuse it. So the London script can't work there and nothing is remembered. Send the hackathon's details in your message.

## Any other agent

`SKILL.md` is plain Markdown. Put your profile in and paste it in as the agent's instructions. To score one hackathon it needs nothing else. To scan, it needs to read web pages and write files.

## The helper

It lists everything on the London Hackathons home page, one line each: date, name, link. It doesn't filter. Meetups and writing sessions are in there with the hackathons, so open an event's page to see what it is, and when it starts, before you score it.

```
cd skills/hackathon-scout
python3 scripts/london.py
```

It needs Python 3 and an internet connection. On 23 December 2026 it printed 47 events, from 29 December to 22 March. The first was a writing session in New Cross.

# A weekly scout needs more than this

Three things, and none of them is in the skill:

1. **Something to wake it.** A scheduler that asks for the scan every week.
2. **Somewhere to keep the list.** The skill ends each scan by giving you `hackathons.csv`. Save it, and give it back at the start of the next scan. Without it, every scan starts from nothing.
3. **A daily check for deadlines.** A weekly scan can miss a registration that closes on a Thursday. The reminder in the skill only works if something runs it every day.

I haven't set this up outside my own system, so there are no steps for it here.

# Make it yours

A skill is a folder with a `SKILL.md`: a few lines of front matter, then the instructions. This is the shape, cut down:

```markdown
---
name: my-scout
description: Finds X
  worth entering for me.
---

# My scout

[job, profile, sources,
 ranking, what to skip]

## Examples
- Scan this week
- Is this one worth it?

## Guidelines
- Never register for me
- Check the event's page
```

The front matter needs two fields:

- `name`: lowercase, with hyphens for spaces
- `description`: what the skill does and when to use it

Four things to change in mine:

1. **The owner profile.** Where you are, whether you enter alone, what you build, what you're not eligible for.
2. **The sources.** Keep Devpost. Swap London Hackathons for your own city's list.
3. **The ranking.** The lists of what moves a score up and down are mine. Yours may put a team above a prize.
4. **The time zone.** Mine gives every date in London time.

Anthropic's guide to [creating custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills) has the rest.

# More

- [hackathon-guide](https://github.com/richard7ao/hackathon-guide): what I do at a hackathon, in order, for someone who has never been to one.
