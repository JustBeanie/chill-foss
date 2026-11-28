# The Low-Cortisol Project Standard

> Software is supposed to be the fun part.

This is a short, adoptable standard for running a free software project that people actually want to contribute to: one that stays about the software, keeps the stress low, and doesn't slowly rot.

Take as much of it as you like. It's CC0, so copy it into your repo, change the words, and don't credit us. If you adopt it, you can add the badge at the bottom.

---

## The idea

Most projects don't die from a bad technical decision. They die from **friction**. Contributors bounce off hostile rules. Maintainers burn out on drama. Issues pile up with no answer. A once-fun repo slowly becomes a place nobody wants to be.

A low-cortisol project removes friction wherever it can. It sets a few calm rules, writes them down, follows them the same way for everyone, and gets back to building.

## The eight principles

### 1. Judge the work, not the workflow

Review a contribution on whether it's correct, tested, readable, and wanted. How someone wrote it (editor, language server, autocomplete, AI assistant) is their business. The contributor is responsible for every line, however it was produced.

**In practice:** AI-assisted contributions are welcome. Disclosure is optional. Low-effort spam gets closed for being low effort, not for the tool behind it.

### 2. Keep the repo about the software

The README, issue tracker, release notes, and website exist to help people use and build the project. Political, social, or cultural campaigns belong on the maintainers' personal channels, whatever the cause and whichever side it's on.

**In practice:** no banners, slogans, or causes in project spaces. No protestware, ever: code that acts on users based on who or where they are breaks the trust that free software depends on. Personal views stay personal, and nobody gets judged in the project for views they hold outside it.

### 3. Be open about the money

Who pays for development shapes priorities. Say who funds the project, and on what terms, in one obvious place.

**In practice:** a `FUNDING.md` or README section that names every grant, sponsor, and fiscal host, including government and state-backed funds, with any conditions attached. Funders never get a say over the roadmap, and you say so.

### 4. A short Code of Conduct, enforced the same way for everyone

The Code of Conduct covers behavior in project spaces: be civil, stay on topic, no harassment. It's not a statement of beliefs, and it doesn't police what people do elsewhere.

**In practice:** a standard Code of Conduct (Contributor Covenant works) with a real contact method. Apply it to the conduct, never to the person's identity or opinions, and apply it to maintainers too.

### 5. Answer people

Silence is the most stressful response a contributor can get. Even "not now" is better than nothing.

**In practice:** label new issues and PRs within a week, even if it's only `needs triage` or `help wanted`. Close what you won't do, with a one-line reason. Mark stale work stale instead of letting it sit forever.

### 6. Make the first contribution easy

**In practice:** a `CONTRIBUTING.md` that gets someone from clone to passing tests in five minutes. Issues labelled `good first issue` and `help wanted`. CI that tells contributors what's wrong in plain words. An `AGENTS.md` or `llms.txt` so contributors' tools understand the project too.

### 7. Don't let it rot

**In practice:**
- **Releases:** cut them on a predictable rhythm, even small ones, and keep a changelog.
- **Dependencies:** update them on a schedule, not only when something breaks.
- **Bus factor:** at least two people can merge, release, and reach the domain and the signing keys.
- **Exit plan:** if you're stepping back, say so in the README and hand the project over or archive it cleanly. Don't let it go quiet.

### 8. Write the rules down, then follow them

Unwritten rules cause the most stress, because nobody knows which ones apply until they break one. Every policy above should live in a file in the repo, and maintainers should follow the same rules as everyone else.

---

## Self-check

Score one point for each line that's true. **8 or more is low cortisol.**

- [ ] The contribution policy accepts AI-assisted work, with disclosure optional or lightly encouraged
- [ ] Contributions are reviewed on quality, with no tool-based gatekeeping
- [ ] The project's site, README, and release notes carry no political or cause messaging
- [ ] The project has never shipped protestware
- [ ] Funding sources are listed in one public place
- [ ] Funders have no control over the roadmap, and the docs say so
- [ ] The Code of Conduct covers behavior in project spaces only, and it lists a real contact
- [ ] New issues and PRs get a first response within a week
- [ ] `CONTRIBUTING.md` gets a newcomer to passing tests quickly
- [ ] There's a release in the last 6 months, or a stated reason why not
- [ ] At least two people can merge and release
- [ ] All of the above is written down in the repo

---

## Drop-in snippets

### `CONTRIBUTING.md` — AI policy

```markdown
## Using AI tools

You're welcome to use AI assistants, code completion, or any other tools to
help write your contribution. Disclosure is optional. You are responsible
for everything you submit: make sure you understand it, that it's tested,
and that you have the right to contribute it. Contributions are reviewed on
quality, not on how they were produced.
```

### `README.md` — project scope

```markdown
## Scope

This repository is about <project>. Project spaces (issues, discussions,
releases, and this README) stay on that topic. Personal views are welcome on
your own channels.
```

### `FUNDING.md`

```markdown
# Funding

| Funder | Type | Period | Amount | Conditions |
|---|---|---|---|---|
| <name> | <individual / company / foundation / government> | <dates> | <amount or "undisclosed"> | <any strings attached, or "none"> |

Funders have no say over the project's roadmap or decisions.
```

### Badge

If your project passes the self-check, add this to your README:

```markdown
[![low cortisol](https://img.shields.io/badge/cortisol-low-2e7d32)](https://git.beanie.zip/JustBeanie/chill-foss/src/branch/main/CHILL.md)
```

---

## Why this exists

[chill-foss](README.md) catalogs projects that welcome AI and stay low-stress. This standard is the other half: if you want your project on the chill list, or you just want a project people enjoy working on, this is the playbook. Stay chill.
