# SOONOS DJ Skills

**12 free AI skills for DJs, including 7 for Rekordbox.** Bring a playlist, two cue points or a rough note from last night’s set. Leave with a running order, a transition to rehearse or a focused practice session.

[Try the sample crate](https://github.com/jdadahan/soonos-dj-skills/blob/main/examples/crate.csv) · [Download all 12](https://github.com/jdadahan/soonos-dj-skills/archive/refs/heads/claude-directory.zip) · [Explore SOONOS](https://soonos.life/?utm_source=github&utm_medium=referral&utm_campaign=dj_skills&utm_content=readme_top)

[DJ essentials](#pick-a-skill) · [Rekordbox](#rekordbox)

## Rekordbox

Start with the [fictional Rekordbox crate](https://github.com/jdadahan/soonos-dj-skills/blob/main/examples/rekordbox.csv). Try this with [Build a set](skills/rekordbox-build-set/SKILL.md).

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



## Try one in a minute

Open [Build a timed set](skills/dj-set-planner/SKILL.md). Copy the instructions into your AI chat, paste the [fictional crate](https://github.com/jdadahan/soonos-dj-skills/blob/main/examples/crate.csv) and ask this question.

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

## Data and permissions

These 12 Markdown guides work with material you supply in Claude. No SOONOS account is needed. The bundle contains no server, scripts, hooks or telemetry. It does not retrieve account history. For personalized advice, supply a short redacted excerpt of your own listening notes or preferences. Do not paste credentials, private paths or personal identifiers.

For Rekordbox export, a local assistant can create a separate XML file only when requested. Keep the original collection private and verify the new file in a backup library. No guide can hear an audio recording from metadata or directly control your decks.

[Report a problem with fictional data](https://github.com/jdadahan/soonos-dj-skills/issues/new) · [Usage rights](LICENSE.md) · Made by SOONOS
