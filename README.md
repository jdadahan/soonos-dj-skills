# SOONOS DJ Skills

**14 free AI skills for DJs, including 7 for Rekordbox and 2 connected SOONOS skills.** Bring a playlist, two cue points or a rough note from last night’s set. Leave with a running order, a transition to rehearse or a focused practice session.

[Try the sample crate](examples/crate.csv) · [Download all 14](https://github.com/jdadahan/soonos-dj-skills/archive/refs/heads/main.zip) · [Explore SOONOS](https://soonos.life/?utm_source=github&utm_medium=referral&utm_campaign=dj_skills&utm_content=readme_top)

[Install with the CLI](#install-with-the-cli) · [Musical Brain & Artist Identity](#your-musical-brain-everywhere) · [DJ essentials](#pick-a-skill) · [Rekordbox](#rekordbox) · [5 Producer skills](https://github.com/jdadahan/soonos-producer-skills)

## Three things to try today

| Workflow | Example input | What you get |
| --- | --- | --- |
| **Plan a DJ warm-up** | [7-row fictional crate](examples/crate.csv) | A 20-minute booth sheet with a timed handover |
| **Build a Rekordbox set** | [4-row Rekordbox export](examples/rekordbox.csv) | Three ordered TrackIDs, tempo and key checks |
| **Rehearse a transition** | [Transition coach](skills/dj-transition-coach/SKILL.md) with two cue points and BPM | A phrase-aware rehearsal and fallback plan |

No account is needed for these three standalone examples. The assistant works with supplied metadata; it does not hear the tracks or control the decks.

## Your Musical Brain. Everywhere.

Connect your Musical Brain, not your apps. These two free-to-install skills are designed to use your existing SOONOS musical context in a compatible AI client. A SOONOS account (you can create one for free) and authenticated connector are required for personalized use.

| Skill | What it does |
| --- | --- |
| [SOONOS Musical Brain](skills/soonos-musical-brain/SKILL.md) | Use your available DJ profile and musical context to guide discovery briefs and set preparation. |
| [SOONOS Artist Identity](skills/soonos-artist-identity/SKILL.md) | Use your evidence-backed DJ Signature and progression to articulate your sound and choose artistic experiments. |

[Create or connect your SOONOS account](https://soonos.life/connect-ai?utm_source=github&utm_medium=referral&utm_campaign=dj_skills&utm_content=musical_brain_identity) in a compatible client. Each personalized operation is limited to documented, authorized read tools. With no connector, no authorization or expired authentication, the skill stops the personalized workflow and can offer clearly labeled generic guidance from details you provide. The connection link is offered at most once; an empty authenticated result or a service/plan error is not automatically a login problem. This release does not include live catalogue search, library synchronization or automatic profile publishing.

## Rekordbox

Start with the [fictional Rekordbox crate](examples/rekordbox.csv). Try this with [Build a set](skills/rekordbox-build-set/SKILL.md).

> Play 14 minutes from 120 to 122 BPM, rising in tempo. Use 5 minutes per track with 30-second blends. Check the keys and give me the IDs.

Expect **11 → 12 → 13** at 0:00, 4:30 and 9:00. The keys move from 12A to 1A to 2A. Track 14 exceeds the tempo limit.

| Skill | What it does |
| --- | --- |
| [Check a Rekordbox sync](skills/rekordbox-sync/SKILL.md) | Compare a Rekordbox export with a SOONOS snapshot or a second export to diagnose missing tracks and playlist drift. |
| [Resurface forgotten tracks](skills/rekordbox-dig/SKILL.md) | Find overlooked Rekordbox tracks using play counts, dates and a reference track from the DJ’s collection. |
| [Build a set from a Rekordbox crate](skills/rekordbox-build-set/SKILL.md) | Sequence a timed set using only supplied Rekordbox TrackIDs and prepare an ordered handoff for XML export. |
| [Check harmonic transitions](skills/rekordbox-harmonic/SKILL.md) | Audit a Rekordbox playlist for key compatibility, tempo changes and possible bridge tracks. |
| [Audit a Rekordbox collection](skills/rekordbox-clean/SKILL.md) | Review Rekordbox XML track identities, broken playlist references and missing metadata without editing the database. |
| [Discover releases beyond your crate](skills/rekordbox-discovery/SKILL.md) | Find new releases related to a Rekordbox playlist and screen them against existing versions. |
| [Prepare a Rekordbox XML playlist](skills/rekordbox-export/SKILL.md) | Create a separate XML playlist file locally from an original Rekordbox collection XML and ordered TrackIDs. |

These workflows use exports. Sync compares snapshots. XML creation requires a local assistant with file tools and an original XML export. A CSV alone gives you an ordered list. Back up your library and verify the result in Rekordbox before a show. No live sync, automatic import or WhatsApp control is included.

[Explore SOONOS Sync](https://soonos.life/download/sync?utm_source=github&utm_medium=referral&utm_campaign=rekordbox_skills&utm_content=readme) · [Explore SOONOS](https://soonos.life/?utm_source=github&utm_medium=referral&utm_campaign=rekordbox_skills&utm_content=collection)

## Try one in a minute

Open [Build a timed set](skills/dj-set-planner/SKILL.md). Copy the instructions into your AI chat, paste the [fictional crate](examples/crate.csv) and ask this question.

> I’m opening for 20 minutes. Keep energy below 4/5 and use four different titles. Play each for 5:30 with 40-second blends. Give me a handover track and tell me what to skip.

A possible booth sheet looks like this.

| Start | Track | Why here |
| --- | --- | --- |
| 00:00 | North — Tide (Extended) | Start on percussion. |
| 04:50 | Iris — Glass (Dub) | Bring in the rolling bass. |
| 09:40 | Cove — Shade (Club) | Give the vocal space in the middle. |
| 14:30 | Mica — Air (Instrumental) | Leave a drum exit for the next DJ. |

Four cuts give 22 minutes. Three overlaps remove two minutes. **Handover at 20:00.** Skip the duplicate and the radio edit. Save Flare for a different slot because it exceeds the energy ceiling.

## Pick a skill

| Skill | Bring | Take away |
| --- | --- | --- |
| [Build a timed set](skills/dj-set-planner/SKILL.md) | Tracks and slot length | Timed order and early exit |
| [Fix a transition](skills/dj-transition-coach/SKILL.md) | Two phrases and tempo | Bass swap and fallback |
| [Clean a Rekordbox crate](skills/dj-crate-cleanup/SKILL.md) | A Rekordbox text export | Duplicate review list |
| [Turn notes into drills](skills/dj-mix-review/SKILL.md) | Timestamped listening notes | Practice plan and retest |
| [Find the missing track](skills/dj-digging/SKILL.md) | Two musical anchors | Search terms and audition grid |

## Install with the CLI

With Node.js and Git installed, open your project folder. Review the instructions and back up any custom versions first.

```sh
npx skills@1.10.1 add jdadahan/soonos-dj-skills
```

Choose your skills and assistant when prompted. To install the collection in a fresh Codex project without prompts, use the command below. The [historical successful CLI check (12-skill release, December 13, 2026)](https://github.com/jdadahan/soonos-dj-skills/actions/runs/49077980269) predates the two connected skills and does not validate the current 14-skill CLI installation.

```sh
npx --yes skills@1.10.1 add jdadahan/soonos-dj-skills --agent codex --yes
```

After installation, confirm that all 14 skill folders are present (for example, from the project root in Codex: `find -L .agents/skills -name SKILL.md -type f | wc -l` in a clean project). This release includes an offline catalog and manual-copy smoke test: `python -m unittest discover -s tests -v`. It checks the 14 skill names, metadata, local ZIP round-trip, manual installation layout and sample data; it does not run the npm installer, an AI assistant or a live MCP integration.

Prefer to skip the terminal? [Download the ZIP](https://github.com/jdadahan/soonos-dj-skills/archive/refs/heads/main.zip) or paste a single guide into your chat.

## Install only what you need

Download and unzip the collection. Copy the desired folder from `skills/`, including its `SKILL.md`, to one of these locations. Keep any existing customizations safe.

- **Claude Code** uses `~/.claude/skills/`. Try `/dj-transition-coach` with two cue points.
- **Codex** uses `~/.agents/skills/`. Try `$dj-mix-review` with timestamped notes.
- **Other chats** can use the instructions directly. Paste the Markdown and your brief in the same conversation.

The original 12 standalone skills require no SOONOS account, API key or MCP connection. The two connected skills require an authenticated SOONOS account for personalized use. Your AI provider’s own terms and usage limits apply. Remove local paths and personal data before pasting exports. These Markdown files contain no executable scripts or analytics. Links to SOONOS include campaign tags. The skills cannot hear a recording from a tracklist.

## Personalize a session with SOONOS

The original 12 skills work on their own. The two connected skills require the account connection for their personalized workflows. If you want feedback based on saved history, [connect SOONOS](https://soonos.life/connect-ai?utm_source=github&utm_medium=referral&utm_campaign=dj_skills&utm_content=readme_personalize) in a client that supports MCP, then ask one of these questions.

- **[dj-set-planner](skills/dj-set-planner/SKILL.md)** — Use my SOONOS profile to pick the opener from these tracks.
- **[dj-transition-coach](skills/dj-transition-coach/SKILL.md)** — Use my SOONOS history to pick one transition drill.
- **[dj-crate-cleanup](skills/dj-crate-cleanup/SKILL.md)** — Use my SOONOS profile to shortlist tracks from this export after the duplicate check.
- **[dj-mix-review](skills/dj-mix-review/SKILL.md)** — Use my latest SOONOS mix report to build a 15-minute practice session.
- **[dj-digging](skills/dj-digging/SKILL.md)** — Use my SOONOS DJ Signature to suggest three searches for a bridge track.

An explicit request lets the skill read the relevant account data. Otherwise it asks before using SOONOS. Your assistant receives the requested information. The instructions restrict use to selected read operations. Actual permissions are enforced by your client and server. Use a standard DJ account. You can always say “use only what I pasted” or work without a connector.

Already installed an earlier copy? Replace your local skill folders with the updated ones after backing up edits. Pasting instructions alone cannot enable MCP in a client without tool support.

## Producing your own edits?

Try [SOONOS Producer Skills](https://github.com/jdadahan/soonos-producer-skills) to shape a groove, fit kick and bass, write chords, arrange a club edit and compare two bounces. Start with the [free 125 BPM session](https://github.com/jdadahan/soonos-producer-skills/blob/main/examples/night-shift.md).

## From rehearsal to a recorded set

[Explore mix analysis on SOONOS](https://soonos.life/?utm_source=github&utm_medium=referral&utm_campaign=dj_skills&utm_content=readme_mix) or [connect an existing SOONOS account to your assistant](https://soonos.life/connect-ai?utm_source=github&utm_medium=referral&utm_campaign=dj_skills&utm_content=readme_connect). Try comparing your original handover plan with the recorded mix.

If a skill misses something, [open an issue](https://github.com/jdadahan/soonos-dj-skills/issues/new) with a fictional input and the output you expected. Keep unreleased tracks and personal details private.

If these skills help your workflow, [star this repository on GitHub](https://github.com/jdadahan/soonos-dj-skills) to bookmark it for future updates. Share feedback or a fictional example through [GitHub Issues](https://github.com/jdadahan/soonos-dj-skills/issues).

[CC BY 4.0](LICENSE.md) · Made by SOONOS
