# Contributing

Thanks for helping. This list is useful only if every line of it holds up, so the rules are mostly about evidence.

## Why the rules exist

Every rule here is for keeping cortisol low: for the people reading the list, for the projects on it, and for whoever reviews your PR. A list that gets one thing wrong turns into a fight. A fight is the opposite of chill. So:

| Rule | Why it keeps cortisol low |
|---|---|
| **Primary sources only** | A link to the project's own policy ends the argument before it starts. Screenshots, rumours and "everyone knows" start arguments. |
| **Every claim is archived** | Pages change and posts get deleted. An archived copy means nobody has to argue later about what a page used to say. |
| **Project flags can cite maintainer conduct** | Document actions that affect contributors. Use a maintainer's public name or handle only when needed to verify the conduct or their role. |
| **Any cause, any side** for politics | A rule that only catches one side is just more politics. Applying it evenly is what makes it credible. |
| **Community spaces count for less than the repo** | A project's README is a deliberate statement. Its forum is a crowd. What a project allows there still says something, so it counts, but for less. |
| **Personal social media counts for half** (hostile maintainers only) | Personal posts can corroborate a documented pattern of conduct. |
| **Independent reports for patterns of hostile conduct** | Require two incidents from two people for ordinary reports. A serious final court judgment can qualify through a [separate vote](#when-one-court-judgment-is-enough). |
| **Moderation discretion needs context** | Good-faith contributions can get caught in spam cleanup. A flag for arbitrary moderation requires strong primary evidence of a repeated pattern. |
| **Vague rules get flagged, strict ones don't** | A clear ban is something you can plan around. A rule you can't see coming ("other indications of AI") is the most stressful kind. |
| **Funding labels are information, not judgment** | Open donations, limits on who can donate, or nothing found: it's useful to know who can pay for a project and who can't. Only state funding counts as a flag. |
| **Documented funder influence is a flag** | Funding on its own is context. Proof that a funder changed what a project did is a stress flag, because the people using the software didn't get a say. |
| **State funding can shape priorities** | Public grants usually fund specific work. The catalog names each funder and links to the funding record. |
| **Alternatives must be unflagged list entries** | Suggesting a replacement that has its own problems just moves the stress somewhere else. |
| **Computed sections (Chill, High cortisol)** | Nobody hand-picks the winners and losers. The data decides, so the labels can't drift from the evidence. |
| **Flags come off when the source changes** | Projects can change. Holding old evidence against them forever isn't chill. |
| **One project per PR, nothing you can't explain** | Review takes time, and we sometimes use AI agents that cost money to run. Keep PRs small and explain your changes. Bulk submissions may be closed. |
| **AI-assisted contributions welcome** | We judge the work, not the tools. We'd be a strange list otherwise. |

If a rule ever feels like it's raising cortisol instead of lowering it, open an issue. That's a bug in the rules.

## AI-assisted contributions are welcome

Use whatever tools you like to research, draft, or write your pull request. You don't need to disclose it. You are still responsible for what you submit: check every link yourself and make sure every claim says what the source says.

Keep it chill for the reviewer: one project per PR, no bulk dumps of dozens of entries, and no changes you can't explain. Oversized or unexplained PRs may be closed without a full review.

## Where to contribute

Everything public happens on [GitHub](https://github.com/JustBeanie/chill-foss). Pick the form that fits:

- **[Catalog correction](https://github.com/JustBeanie/chill-foss/issues/new?template=correction.yml):** something listed is wrong or out of date.
- **[Suggest a project or a flag](https://github.com/JustBeanie/chill-foss/issues/new?template=suggestion.yml):** a project to add, a label or flag for one that's listed, or an alternative. No git needed.
- **[Project removal request](https://github.com/JustBeanie/chill-foss/issues/new?template=project-removal.yml):** you maintain a listed project with zero flags.
- **Code of Conduct problems:** use the [private conduct report form](CODE_OF_CONDUCT.md#if-somethings-off), never a public issue.

Pull requests are welcome too. The GitHub repo is a mirror of the canonical repository, so a maintainer reviews your PR on GitHub, lands it in the canonical repository with your authorship kept, and closes the PR with a link to the commit.

**Maintainers:** never merge on GitHub. The mirror force-pushes `main`, so a GitHub merge would be overwritten at the next sync. Land the change in the canonical repository, then close the GitHub PR or issue with a link.

## How to add or change an entry

1. Edit `data/projects.yaml`. The format is documented at the top of the file.
2. Run `python tools/build_readme.py` (it needs PyYAML: `pip install pyyaml`). It validates your entry and regenerates the tables in `README.md`. Commit both files.
3. Open a pull request with one project per PR, and give it a title like this:
   - `Add <project>` for a new entry
   - `Flag <project>: bans AI` or `Flag <project>: state funded` for a new flag
   - `Update <project>` for changed tags, evidence, or links
   - `Remove <project>` for removals (say why in the description)

GitHub runs catalog PR validation on a GitHub-hosted runner. Forgejo runs the same checks on changes maintainers bring into the private canonical repository. Both checks reject stale README tables and missing required evidence links.

For an entry without tags, link to the project's free or open source license in the pull request.

## Corrections policy

### Report an error

Anyone can report an inaccurate or outdated entry using the [catalog correction form](https://github.com/JustBeanie/chill-foss/issues/new?template=correction.yml). A pull request is welcome if you already have a fix.

- Name the project and point to the exact claim, badge, link, or alternative.
- Explain what is wrong and suggest a correction if you know one.
- Include a primary source and any relevant date or version when available. You can report a broken link or a suspected error without finding a replacement source.

If the report includes private information, contact a maintainer directly and keep those details out of public issues and pull requests.

### Review and publish a correction

Maintainers review disputed entries and may also recheck listings or previously removed projects on their own initiative. Check the cited evidence and current primary sources against the [evidence rules](#evidence-rules). Use current sources for current policies and date historical claims. When sources conflict, keep only the claim the evidence can support. Correct or remove unsupported claims promptly, including flags that no longer apply.

Update `data/projects.yaml`, refresh the `checked:` date for evidence you verify, and regenerate the README. Review entries that link to the corrected project as an alternative when the correction affects its eligibility or suitability.

For a material correction, explain what changed and why in the pull request. If there is a report thread, reply with the outcome and link to the merged change or the evidence supporting the existing entry. Reopen the report when new primary evidence changes the conclusion.

## Discretionary decisions

When this policy leaves a decision to chill-foss maintainers' discretion, the maintainers decide by anonymous vote. A proposal passes with a majority of votes cast. Publish the count for each option and the outcome in the related issue or pull request. Keep individual ballots and voter identities private.

## Evidence rules

Every tag on an entry needs at least one evidence link, and every link must be a **primary source**:

| Tag | Acceptable evidence |
|---|---|
| `ai-policy-permissive` | The project's own contribution policy, `CONTRIBUTING` file, governance decision, or docs page |
| `ai-features` | The project's docs, release notes, or source showing the feature |
| `ai-tooling` | A config file in the repo (an AI review bot config, `AGENTS.md`, etc.), a statement by a maintainer on the project's own channels, or AI-credited commits that show the maintainers use AI (see below) |
| `llm-friendly-docs` | A direct link to the file (`llms.txt`, `AGENTS.md`, `CLAUDE.md`, ...) |
| `bans-ai` | The written policy itself: the policy file, a governance or council decision, or an official mailing-list announcement |
| `vague-ai-policy` | The policy text containing the undefined criterion. Quote the catch-all in the note |
| `funding-open` | The project's `FUNDING.yml`, donate page, or sponsor page showing that anyone can give |
| `funding-limited` | The project's own text restricting who may fund or sponsor it |
| `state-funded` | The project's own sponsor or funding page, or the funder's published grant listing that names the project |
| `political-statement` | The project's own site or repo (README, homepage banner, release notes), or its community spaces at lower weight. See [Evidence weight](#evidence-weight) |
| `hostile-maintainers` | The project's own spaces, maintainers' personal posts at lower weight, or qualifying public findings of illegal conduct by a maintainer. See [Evidence weight](#evidence-weight) and [Relevance of off-project conduct](#relevance-of-off-project-conduct). |
| `readded` | The catalog's record of the approved GitHub removal request. The generator assigns this flag. |

### Evidence weight

Each evidence item can say where it comes from with `source:`:

| `source` | What it is |
|---|---|
| `project` (default) | The project's repo, website, docs, release notes, or official announcements |
| `community` | Spaces the project runs: forum or Discourse, official chat, mailing list, official social accounts |
| `social` | A maintainer's personal social media |
| `public-record` | A public final court judgment or enforcement finding that establishes illegal conduct by a listed project's maintainer. Off-project conduct can qualify under the [relevance standard](#relevance-of-off-project-conduct). |

The validator counts each URL once per tag. Most tags need one qualifying link in the default `project` category. These three tags also accept other source categories.

- **`ai-tooling`** needs one qualifying project or community link. A repository config or a maintainer's statement in the project's official forum can meet this requirement.
  AI-credited commits (`Co-authored-by` or `Assisted-by` an AI tool) count only when they show the *maintainers* use AI: either a commit **authored by one of the project's core contributors** (its top 10 by commits), or a pattern of **at least 3** in the last 100 commits. A single AI-assisted commit from an outside contributor doesn't qualify, and neither does a maintainer just merging one.
- **`political-statement`** needs one qualifying project link or two qualifying community links. For example, a statement in the project's README counts in full, and a qualifying pinned forum post counts for half.
- **`hostile-maintainers`** ordinarily needs at least two points of evidence and two separate incidents reported by at least two different people. Project links, community links, and qualifying public records count one point each. Personal posts by a maintainer count half a point each. A serious final court judgment can qualify through a [separate vote](#when-one-court-judgment-is-enough).

These weights apply to evidence for a single tag. The High cortisol label requires at least two distinct flags.

The README marks community links with 💬, social links with 📱, and official public records with ⚖️.

### Archive your proof

Add `archive:` with a [Wayback Machine](https://web.archive.org/save) or archive.ph snapshot URL taken when you checked the page. It's **required** for `political-statement`, `hostile-maintainers`, and `funding-influenced`, and recommended for everything else. CI rejects a flag that's missing one.

Not acceptable as evidence:

- Screenshots or chat logs (link the original and archive it instead)
- Social-media posts, except where the weight table allows them
- "The code looks AI-generated" or any other inference
- News articles, unless they link to and accurately quote a primary source (link the primary source instead)
- Off-project personal details or allegations. See the evidence rule for [off-project illegal conduct](#what-hostile-maintainers-means).

Each evidence item has a `checked:` date. Set it to the day you opened the link and confirmed it.

## What `bans-ai` means

Use the flag when a written policy **broadly rejects contributions that contain generative AI output**. State what the policy covers and note narrow exceptions, such as translating human-written comments or sharing minimized test cases. A disclosure requirement, a limit on where AI can be used, general opposition to AI, or a rule against low-effort reports is insufficient.

## What `vague-ai-policy` means

Use the flag when a project's written AI policy lets it reject a contribution on grounds the policy doesn't define, so a contributor can't know in advance whether their work passes. Typical signs:

- Catch-alls such as "or other indications of AI-generated output"
- Rejecting work that is merely "suspected" of AI use, with no stated test

Projects use discretion to handle spam and routine moderation. To assess vagueness, look at the written AI-specific rejection criteria. Reports of arbitrary moderation follow the [`hostile-maintainers` evidence rules](#what-hostile-maintainers-means).

A strict policy is fine when its criteria are concrete. "No unnecessary code", "no APIs that don't exist", "no leftover prompt comments" and even an outright ban are all clear rules. A project can carry both `bans-ai` and `vague-ai-policy` when its ban is enforced on suspicion.

Quote the vague clause in the evidence note. The flag comes off when the policy replaces the catch-all with concrete criteria.

### How we interpret "slop"

People use “slop” to describe poor quality, hard-to-review work, or perceived low effort. Those are separate judgments. A contribution can take substantial effort and still have bugs or be hard to review.

Treat “AI slop” as a vague AI rule when the written policy uses it as a reason to reject contributions and leaves it undefined. Apply the same test to “low-effort AI submissions.” If the policy provides checkable criteria, such as calls to nonexistent APIs or missing required reproduction steps, assess those criteria. When “slop” appears in a title or commentary, look for the rule that actually governs submissions.

## Funding labels

Funding gets up to three labels, and they can be combined:

- **`funding-open`:** anyone can donate. Evidence is the project's `FUNDING.yml`, donate page, or sponsor listing.
- **`funding-limited`:** the project restricts who may fund it, for example by refusing sponsors from certain industries. Quote the restriction in the note.
- **`state-funded`:** see below.

If none of the three applies, the README shows **funding: none found**. That's computed, never written in the data, and "none found" isn't proof of none.

The catalog records private-sector and individual funding for context. The `funding-open` and `funding-limited` labels describe who can contribute. `state-funded` is the only funding flag.

## What `state-funded` means

Use the flag when a government or a state-backed body (a national agency, a state-funded foundation, an EU program) has funded the project. Name the body in `funder:`. The flag records who pays. Do not add claims about a funder's motives. A `note:` is allowed only to state a concrete, sourced fact, such as a grant condition or a documented funder-driven change, and its source must be among the evidence links.

## What `funding-influenced` means

Use the flag when there's documented proof that someone who funded the project changed what the project did or does. That includes:

- A feature added, removed, or delayed at a funder's request
- A policy, license, or default changed as a condition of funding
- A project saying its sponsor or funder sets its priorities or roadmap

These don't count on their own:

- Being funded by anyone, including governments (that's `state-funded` or a funding label)
- Grant-funded work the project proposed itself
- Sponsors being thanked, listed, or given a logo spot

Evidence has to show the cause, not just the timing. Acceptable sources are the project's own announcements, changelogs, or meeting minutes, published grant or contract terms, and official public records, which count fully. The project's community spaces count for half. Every item needs an `archive:` snapshot. Quote the part that shows the funder's role in the note.

The flag comes off when the project reverses the change or shows the funder no longer has that say.

## What `political-statement` means

Use the flag when a political message unrelated to the software appears on the project's **own** website, README, repo banner, or release notes, or in the community spaces it runs: an official forum or chat, the mailing list, or its official social accounts. The repo and site count fully. Community spaces count for half, so it takes two separate posts there. A project that allows this in its own spaces is telling you what it's willing to host. The cause doesn't matter: social movements, party politics, a war, or protestware all count, from any side. These don't count:

- A standard Code of Conduct, a non-discrimination line, or a license choice
- What an individual maintainer posts on personal accounts
- A single member's post in a community space that moderators didn't endorse or pin (community evidence should be official posts, pinned or featured content, or something the project's own accounts shared)
- Funding or sponsorship policies (these may belong under `state-funded` instead)

The statement has to be there now. When it comes down, the flag comes off.

## What `hostile-maintainers` means

Use the flag for a documented **pattern** of maintainer conduct that harms contributors or disrupts participation. Qualifying public findings of illegal conduct can also count toward that pattern. A serious final court judgment can also support the flag [on its own](#when-one-court-judgment-is-enough).

- **Hostility:** insults, public shaming or "denouncing" of contributors, abusive replies to good-faith issues and PRs.
- **Arbitrary action:** closing, rejecting, banning, or deleting good-faith contributions with no reason given, or for reasons the project's own rules don't contain.
- **Disruptive conduct:** spamming project spaces or breaking written project rules in ways that affect contributors.
- **Illegal conduct.** Cite a public final court judgment or enforcement finding that establishes the conduct. Verify that the finding concerns a maintainer of the listed project. **Allegations and pending cases are insufficient evidence.** Apply the [relevance standard](#relevance-of-off-project-conduct) to off-project conduct.

A curt "no", a rejected PR with a reason, a strict policy, or discretion used against spam is not hostility. Look for a pattern when reviewing reports about project interactions.

Good-faith contributions can get caught in spam cleanup. Check the written rules, the surrounding discussion, and any explanation or correction the project provided. Require strong primary evidence of repeated arbitrary treatment before applying the flag.

For the ordinary evidence route, apply the following requirements.

- **At least 2 separate incidents, reported by at least 2 different people.** Each evidence item names a `reporter:`, the forge handle of the person affected or the witness who submitted it. The validator counts distinct reporters, and the README shows only the count, never the handles. One person's grievance, however real, isn't a pattern.
- Proof must also weigh **at least 2** (the validator enforces this). Sources from the project's own spaces and qualifying official public records count 1 each. A maintainer's personal social media counts ½ and can corroborate the pattern.

Every proof needs an `archive:` snapshot. Focus notes on the documented conduct and verify the person's role in the project. Use a maintainer's public name or project handle only when needed to verify the evidence. Keep private information out of entries and linked evidence. Use a redacted public finding or official summary when the underlying record contains private details.

PRs adding this flag get extra review and may be held until a second person has checked the proof.

### When one court judgment is enough

A final public court judgment can support the flag on its own if it establishes serious illegal conduct by a verified maintainer of the listed project. Explain how the documented conduct could reasonably affect someone's safety, trust in the project, or decision to use or participate in it. Use the [relevance standard](#relevance-of-off-project-conduct) for conduct that happened elsewhere. Other public findings can count toward the ordinary evidence threshold.

Chill-foss maintainers approve standalone use by [anonymous vote](#discretionary-decisions). Submit the judgment as `source: public-record` with its source URL, archive, checked date, and evidence note. Set `court_judgment_vote:` to the chill-foss GitHub issue or pull request where the approving tally is recorded. The approved judgment satisfies the incident, reporter, and evidence weight requirements. The [public finding retention policy](#retention-based-on-a-public-finding) applies.

### Relevance of off-project conduct

A report can raise a legitimate concern about a project even when the conduct happened elsewhere. Explain what the public finding establishes and how the conduct could reasonably affect someone's trust in the project, safety, or willingness to use the software or participate. Reviewers assess relevance from the documented conduct and its practical effect on those choices.

When a qualifying off-project public finding supports the flag, the flag has no scheduled expiry by default. [Public finding retention policy](#retention-based-on-a-public-finding)

Close reports about minor personal matters with little bearing on those choices. Bringing up irrelevant conduct to target a maintainer, repeatedly submitting the same finding to pressure reviewers, or organizing a pile-on can be treated as brigading under the [Code of Conduct](CODE_OF_CONDUCT.md).

As of November 27, 2026, chill-foss has yet to review a case under this rule. We may revise this guidance after the first case.

### When the flag expires

The standard term is one year from the date the flag was added to the catalog. A report submitted while the flag is active starts a new one-year term from the report's submission date once another distinct incident is verified under the evidence rules above. Duplicate reports about the same incident do not extend the flag.

Record the date the flag was added, the dates of the incidents, and the submission date of each report that extends the flag in the evidence notes.

Under the standard term, remove the active catalog flag when the window ends. Remove it sooner if evidence shows the pattern has ended or the conduct's connection to the project has ended, for example when the maintainer steps down. Record the reason for removal in the correction or pull request.

### Retention based on a public finding

A `hostile-maintainers` flag supported by a qualifying public finding of illegal conduct stays active by default with no scheduled expiry. This is the only exception to the expiry rules above. Discretionary removal follows the [anonymous vote policy](#discretionary-decisions).

If a public finding cited in the catalog is retracted, overturned, or otherwise withdrawn, please file a correction. Identify the finding and link to the official record of the change when available. [Catalog correction form](https://github.com/JustBeanie/chill-foss/issues/new?template=correction.yml)

Correct any unsupported claim under the [corrections policy](#corrections-policy). If no qualifying public finding remains after the correction, apply the standard flag and expiry rules to the remaining evidence.

Maintainers may recheck a flag on their own initiative. Check whether the finding still stands, the person's role in the project, and whether the conduct still matters to users or contributors.

## Alternatives

Any flagged entry can list `alternatives:`, which are names of other entries in this list that do the same job and carry no flags. The generator rejects an alternative that isn't in the list or is flagged itself. To suggest a new alternative, add it as an entry first, with its own evidence.

## High cortisol

The generator adds `high-cortisol` when the catalog records at least two distinct flags, so the badge reflects multiple concerns. Record the evidence for each flag in the data and let the generator assign the badge.

## Removing a flag

Use the [corrections policy](#corrections-policy) to report a flag that no longer applies. Include the new policy or other primary source when available.

## Removing a project

We remove a listing only when a maintainer of the listed project requests removal and the project meets the [Chill criteria](FAQ.md#what-are-chill-projects-and-high-cortisol). The listing must have zero flags. A neutral stance on AI qualifies. [Project removal request form](https://github.com/JustBeanie/chill-foss/issues/new?template=project-removal.yml)

If the request identifies an inaccurate flag, apply the corrections policy before checking whether the project meets the removal threshold.

An approved removal relies on the project meeting the Chill threshold. A removed project is eligible to return only when current evidence supports a flag and it meets the usual listing criteria. Removal is available once. A returning project gets a permanent `readded` flag that counts toward High cortisol. [Listing criteria](FAQ.md#what-gets-listed)

When approving a removal, delete the entry and append its `name`, `url`, optional `repo`, and GitHub issue URL as `request` to `removals:` in `data/projects.yaml`. Keep earlier removal records in place. When relisting a project, the generator matches its previous name or source. If both changed, use `removal_request:` on the relisted entry to link the original request.

Run `python tools/build_readme.py --base origin/main` to validate the change and regenerate the README before opening the PR.

## Tone

State what the source says and nothing else. No mockery, no adjectives, no calls to pile on. Please don't use this list to harass projects or their maintainers. Doing so breaks the [Code of Conduct](CODE_OF_CONDUCT.md) and undermines the list.

**Brigading a listed project, or sending it bad-faith contributions, gets you banned from chill-foss.** That includes pile-ons organized on social media and "drive-by" issues or PRs meant to make a point. A flag is information for people choosing software, never a target.
