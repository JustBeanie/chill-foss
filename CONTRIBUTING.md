# Contributing

Thanks for helping. This list is useful only if every line of it holds up, so the rules are mostly about evidence.

## AI-assisted contributions are welcome

Use whatever tools you like to research, draft, or write your pull request. You don't need to disclose it. You are still responsible for what you submit: check every link yourself and make sure every claim says what the source says.

## Where to contribute

The canonical repository is on Forgejo at `git.beanie.zip/JustBeanie/chill-foss`. The GitHub copy is a read-only mirror, so issues and pull requests go to Forgejo.

## How to add or change an entry

1. Edit `data/projects.yaml`. The format is documented at the top of the file.
2. Run `python tools/build_readme.py` (it needs PyYAML: `pip install pyyaml`). It validates your entry and regenerates the tables in `README.md`. Commit both files.
3. Open a pull request with one project per PR, and give it a title like this:
   - `Add <project>` for a new entry
   - `Flag <project>: bans AI` or `Flag <project>: state funded` for a new flag
   - `Update <project>` for changed tags, evidence, or links
   - `Remove <project>` for removals (say why in the description)

CI runs the same validation. A PR with a stale README or a missing evidence link will fail.

## Evidence rules

Every tag on an entry needs at least one evidence link, and every link must be a **primary source**:

| Tag | Acceptable evidence |
|---|---|
| `ai-policy-permissive` | The project's own contribution policy, `CONTRIBUTING` file, governance decision, or docs page |
| `ai-features` | The project's docs, release notes, or source showing the feature |
| `ai-tooling` | A config file in the repo (an AI review bot config, `AGENTS.md`, etc.) or a statement by a maintainer on the project's own channels |
| `llm-friendly-docs` | A direct link to the file (`llms.txt`, `AGENTS.md`, `CLAUDE.md`, ...) |
| `bans-ai` | The written policy itself: the policy file, a governance or council decision, or an official mailing-list announcement |
| `state-funded` | The project's own sponsor or funding page, or the funder's published grant listing that names the project |
| `political-statement` | The page on the project's own site or repo where the statement appears (README, homepage banner, release notes) |

Not acceptable as evidence:

- Social-media posts, screenshots, or chat logs
- "The code looks AI-generated" or any other inference
- News articles, unless they link to and accurately quote a primary source (link the primary source instead)
- Anything about an individual contributor rather than the project

Each evidence item has a `checked:` date. Set it to the day you opened the link and confirmed it.

## What `bans-ai` means

Use the flag only when a written policy **rejects AI-assisted contributions outright**. Requiring disclosure, limiting AI use to some areas, or banning low-effort AI bug reports is not a ban. Those projects may well belong in the main list instead.

## What `state-funded` means

Use the flag when a government or a state-backed body (a national agency, a state-funded foundation, an EU programme) has funded the project. Name the body in `funder:`. The flag records who pays. Do not add claims about a funder's motives. A `note:` is allowed only to state a concrete, sourced fact, such as a grant condition or a documented funder-driven change, and its source must be among the evidence links.

## What `political-statement` means

Use the flag when the project's **own** website, README, repo banner, or release notes carry a political message unrelated to the software. The cause doesn't matter: social movements, party politics, a war, or protestware all count, from any side. These don't count:

- A standard Code of Conduct, a non-discrimination line, or a license choice
- What an individual maintainer posts on personal accounts
- Funding or sponsorship policies (these may belong under `state-funded` instead)

The statement has to be there now. When it comes down, the flag comes off.

## Alternatives

Any flagged entry can list `alternatives:`, which are names of other entries in this list that do the same job and carry no flags. The generator rejects an alternative that isn't in the list or is flagged itself. To suggest a new alternative, add it as an entry first, with its own evidence.

## High cortisol

The generator adds the `high-cortisol` badge to any project with two or more different flags. Don't add it to the data yourself.

## Removing a flag

When a project changes its policy, open a `Remove` or `Update` PR linking to the new policy. A flag comes off as soon as the source no longer supports it. Old evidence is not a reason to keep a flag.

## Tone

State what the source says and nothing else. No mockery, no adjectives, no calls to pile on. Please don't use this list to harass projects or their maintainers. Doing so breaks the [Code of Conduct](CODE_OF_CONDUCT.md) and undermines the list.
