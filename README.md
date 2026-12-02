<div align="center">

<img src="assets/hero.svg" alt="Storyblox — from story idea to Roblox Shorts" width="100%"/>

<p>
  <img src="https://img.shields.io/badge/Skill-SKILL.md-7c5cff?style=for-the-badge" alt="SKILL.md"/>
  <img src="https://img.shields.io/badge/Stories-Indonesian-ff6b9a?style=for-the-badge" alt="Indonesian stories"/>
  <img src="https://img.shields.io/badge/Format-9%3A16%20Shorts-1fb6a6?style=for-the-badge&logo=youtubeshorts&logoColor=white" alt="9:16"/>
  <img src="https://img.shields.io/badge/Works%20with-Codex%20·%20Claude-f4a52b?style=for-the-badge" alt="Codex and Claude"/>
</p>

**An AI skill that writes Roblox Shorts stories — and hands them off ready to animate.**
<br/>Idea → voice-over → 9:16 timeline → production needs → titles → copy-paste animation prompt.

[Quick start](#-quick-start) · [Install](#-install) · [Example prompts](#-example-prompts) · [Animation prompts](#-animation-prompts) · [What's inside](#%EF%B8%8F-whats-inside)

</div>

---

Storyblox helps an AI write short animated Roblox stories in **Indonesian**: a casual first-person narrator, a hook in the first seconds, and a plot whose cause, effect and twist are checked to make sense.

You choose the pace. Pick an idea, check the VO, edit it, and only then ask for the animation material. **Nothing has to be made all at once.**

## 🔄 How it flows

<img src="assets/workflow.svg" alt="Ideas → VO → you edit → timeline & needs → titles → animate" width="100%"/>

| You need… | Storyblox gives you… |
|---|---|
| 💡 Ideas | A numbered list with premise, conflict and direction. |
| 🎙️ Voice-over (VO) | A ready-to-read script: one narrator, natural language, short dialogue. |
| 🎞️ Timeline | Visual order, acting, vertical camera and VO cues in a table. |
| 📦 Production needs | Characters, locations, props, faces, VFX, SFX and continuity. |
| 🏷️ YouTube titles | Three titles that match the story. |
| 🎬 Animator brief | A separate prompt for the way you produce the video. |

## 🚀 Quick start

After installing the skill, open a new chat and write:

```text
Use $storyblox. Give me 5 fantasy romance ideas with a unique ability and a plot twist that makes sense.
```

Then go one step at a time:

1. **Pick an idea:** "No 2, VO first."
2. **Review the script:** "Less dialogue, a bit more romance."
3. **Prepare the animation:** "I edited this VO. Make the timeline and production needs."
4. **Prepare the upload:** "Give me 3 titles."

Ask for **VO first** and you get only the VO. Say **"make the rest"** (*"buat lainya"*) after approving the VO and you get the timeline and production needs.

> Prompts can be in English or Indonesian; the stories themselves are written in Indonesian.

## ✍️ Writing style

- ⚡ **Straight into the action.** A hook in about three seconds, no long intro.
- 🗣️ **One narrator using "gw".** Short lines of dialogue, no speaker labels in the read-ready script.
- ✂️ **Tight.** Default target 1,000–1,499 characters including spaces; you can change it.
- 💞 **Romance through actions.** Small attention, habits, choices and responses that grow.
- 🧩 **The twist has clues.** Magic rules and cause and effect must support the reveal.
- 📝 **Your edits are the reference.** Your edited VO and cast choices are kept for every next step.
- 🏃 **Normal motion.** The timeline leaves room for action and reaction instead of forcing characters to dash to keep up with the VO.

Theme and tone always follow your request: light romance, mystery, narration-heavy stories, or a possessive character — without turning any of them into a rule for every story.

## 📦 Install

### Codex

1. Click **Code → Download ZIP** on this repo and extract it.
2. Copy the **`skills/storyblox`** folder into Codex's skills folder:

   ```text
   ~/.codex/skills/storyblox
   ```

   Default location on Windows:

   ```text
   C:\Users\<user-name>\.codex\skills\storyblox
   ```

3. Make sure the structure looks like this, without a doubled folder:

   ```text
   skills/
     storyblox/
       SKILL.md
       agents/
       references/
       scripts/
   ```

4. Start a new chat and call **`$storyblox`**.

If Codex uses a custom config location, use the skills folder from that config.

### Claude Code

Copy `skills/storyblox` to `~/.claude/skills/storyblox` (or `<project>/.claude/skills/storyblox`). Claude picks it up when your request matches; you can also say "use the storyblox skill".

### Other AI tools

If the app supports `SKILL.md`, copy `skills/storyblox` to the skills location documented by that app.

If it has no skill feature, give it this folder as context and say:

```text
Read SKILL.md and the relevant references in the Storyblox folder. Use the guide to help me write Roblox Shorts stories. Follow my latest request and edits.
```

## 💬 Example prompts

**VO first**

```text
Use $storyblox. Write a VO about a girl who can see where a curse comes from, but the MC's curse turns out to come from her own magic. Add a little romance. Max 1,499 characters, mostly narration, no speaker labels.
```

**Continue after editing the VO**

```text
This is the VO I edited. Keep it exactly. Make a 9:16 timeline and production needs as separate sections. Movement must be normal; timing can be provisional until the VO recording exists.
```

**Titles only**

```text
Give me 3 titles for the story we just approved. Highlight the premise or its consequence without promising anything that isn't in the story.
```

**Extra brief for the animator**

```text
This is the animator prompt I already use. Don't change the first part. Add directions for vertical camera, movement tempo and VFX at the end. I record the animation manually in Roblox Studio. Keep the extra prompt separate from the production needs.
```

## 🎬 Animation prompts

When the story is approved, paste one of these into your animation agent together with the **timeline**, **production needs**, **VO script** and your recorded `vo.mp3`:

| | Path | Prompt | Result |
|---|---|---|---|
| 🧱 | **Roblox Studio** (Shorts Cutscene plugin) | [`prompts/studio-prompt.md`](prompts/studio-prompt.md) | A cutscene in Studio you record with OBS, plus `RECORD.md` and `VO_EDIT_MAP.md` |
| 💻 | **From code** (Remotion render) | [`prompts/code-prompt.md`](prompts/code-prompt.md) | `out/<slug>.mp4` at 60 fps with per-frame QA |

The original Indonesian versions are in [`prompts/id/`](prompts/id). The plugin, the animation skills and a full tutorial for both paths live in **[roblox-shorts-cutscene](https://github.com/FadhilHumam/roblox-shorts-cutscene)**.

## 🗂️ What's inside

| File | Purpose |
|---|---|
| [SKILL.md](skills/storyblox/SKILL.md) | Main guide and how to pick the output for each request. |
| [Style guide](skills/storyblox/references/style-guide.md) | VO, timeline, needs and title style. |
| [Story logic](skills/storyblox/references/story-logic.md) | Magic rules, cause and effect, what characters know, continuity. |
| [Story ledger](skills/storyblox/references/story-ledger.md) | Summary of stories discussed before and ideas not yet developed. |
| [Animator handoff](skills/storyblox/references/studio-handoff.md) | Studio directions, manual recording and VO adjustments. |
| [VO counter](skills/storyblox/scripts/check_vo.py) | Checks script length without guessing audio duration. |
| [prompts/](prompts) | Copy-paste animation prompts (Studio and code). |

<details>
<summary><strong>Optional: count VO characters</strong></summary>

Save only the spoken text as `vo.txt`, then run from the repo folder:

```text
python skills/storyblox/scripts/check_vo.py vo.txt
```

With a different limit:

```text
python skills/storyblox/scripts/check_vo.py vo.txt --max-chars 1200
```

Spaces and line breaks count. The counter checks text length, not story quality or recording duration.

</details>

## 📝 Notes

Storyblox helps prepare writing material. Access to Studio, plugins, audio and accounts still depends on the tools and permissions of the AI app you use.

The story ledger is a snapshot from **2 December 2026**, not proof that every video was uploaded. Your project and latest edits are always the reference. This package contains no raw chats, credentials, account email, viewer usernames or private media.

The skill structure, the character counter and two usage samples were checked; the scope is in [VALIDATION.md](VALIDATION.md).

<div align="center">
<sub>Made by <a href="https://github.com/FadhilHumam">Fadhil Humam</a> · stories first, frames second. 🎬</sub>
</div>
