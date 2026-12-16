<picture>
  <source media="(max-width: 600px)" srcset="docs/images/cover-en-mobile.png">
  <img width="100%" src="docs/images/cover-en.png" alt="FuYaoStoryFlow · Short video script editor. Make good stories easier to discover, feel and share.">
</picture>

**FuYaoStoryFlow is a Codex skill for editing short video scripts.** Paste a draft, subtitles, or a shot list. Tell it which line you love. It can point out where a first-time viewer might get lost, suggest a cut, or make the case for leaving the script alone. Ask for a rewrite to get a **side-by-side comparison, the trade-offs, and a clean script to read aloud**.

It turns [Tuan Le’s five storytelling prompts](#where-the-questions-come-from) into questions you can ask about a draft. **Stop → Stay → Feel → Finish → Send.**

[Install](#install) · [Compare two openings](#would-you-cut-the-first-line) · [Five ways to use it](#five-ways-to-use-it) · [Original essay and diagrams](#where-the-questions-come-from) · [中文](README.md)

## What makes someone keep watching?

Here’s a fictional voice-over. When do you start to worry?

> Last night, Dad texted me two words. My full name. Mei Lin.<br>
> The last time he called me that, I’d scored 38 out of 100 on a math test.<br>
> I called him right back. “Dad, what’s wrong?”<br>
> “Nothing. I learned to type today. Thought I’d try your name first.”

<picture>
  <source media="(max-width: 600px)" srcset="docs/images/viewer-en-mobile.png">
  <img width="100%" src="docs/images/viewer-en.png" alt="One possible reaction. Stop at the full name, stay to find out what happened, remember your own bad grade, finish with a sense of relief and send the story to your sister.">
</picture>

**Keep the 38.** Without that line, we know Mei called her dad. With it, we know why she called so fast.

## Would you cut the first line?

Suppose the original draft opened with one more sentence. “Dad’s learning to type.”

<picture>
  <source media="(max-width: 600px)" srcset="docs/images/editor-en-mobile.png">
  <img width="100%" src="docs/images/editor-en.png" alt="Keep Dad’s last line intact. Work backward from the moment of relief, read forward to spot the early reveal, then compare two openings and choose the tone you want.">
</picture>

| Try each opening | What a viewer might wonder |
| --- | --- |
| **Original**　Dad’s learning to type. Last night, Dad texted me two words. My full name. Mei Lin. | How did his first attempt go? We’re in on the joke. |
| **One cut**　Last night, Dad texted me two words. My full name. Mei Lin. | Is everything okay? We get to breathe out with Mei at the end. |

If the story is about Dad learning a new skill, keep the original. If you want us to hear the panic in Mei’s voice, try the cut. Dad’s reply stays exactly as written either way.

Try each version on a different listener. Stop at “Mei Lin” and ask what they think happens next.

## Where the questions come from

In [*A Masterclass On The Psychology Behind Addictive Storytelling*](https://x.com/tuanle/status/2127094045239566601), Tuan Le describes a restaurant shoot. Someone walks up to a chef and asks for a special meal. You recognize the situation right away. What will come out of that kitchen is still a mystery.

One line from his section on feeling is especially handy when reading a draft aloud.

> “Use words people can picture.” — [Tuan Le, section 3](https://threadnavigator.com/thread/2127094045239566601/)

The math test gives you something to picture before you even hear Mei’s voice.

**[See Le’s overview](https://pbs.twimg.com/media/HYT0wasa4AA7qNp.jpg)** · [Original on X](https://x.com/tuanle/status/2127094045239566601) · [Illustrated mirror](https://threadnavigator.com/thread/2127094045239566601/)

| Le’s original diagrams | Try this on your draft |
| --- | --- |
| [Stop](https://pbs.twimg.com/media/HYT0t7GaQAA_VsU.jpg) | What feels familiar in the first frame? What’s unexpected? |
| [Stay](https://pbs.twimg.com/media/HYT0u3JbQAAq3mT.jpg) | What do we already know? What do we want to find out? |
| [Feel](https://pbs.twimg.com/media/HYT0vKXboAAO6Kt.jpg) | Which detail tells us why this matters to someone? |
| [Finish](https://pbs.twimg.com/media/HYT0vpZa8AAv9Va.jpg) | Which line, shot or demonstration delivers on the opening? |
| [Send](https://pbs.twimg.com/media/HYT0wHUbgAAdrWt.jpg) | Who comes to mind? What would you write when you send it? |

**FuYaoStoryFlow adds two editing passes.** Work backward from what you want the viewer to take away. For relief to land, we need to understand Mei’s worry first. Now read forward using only what the audience knows at each point. Which line explains too much? Which missing detail would make the scene hard to follow?

The questions can overlap. A tutorial can show the result first. A story can leave a problem unresolved. Some pieces are personal enough to keep to yourself. The [research notes](skills/fuyao-storyflow/references/evidence.md) explain the limits of the evidence.

## Install

Paste this into Codex with the skill installer available.

```text
Use $skill-installer
to install from GitHub.
Owner
yaodongdong0405-max
Repository
FuYaoStoryFlow
Skill directory
skills/fuyao-storyflow
```

<details>
<summary>Install manually from a ZIP</summary>

Download [FuYaoStoryFlow-v0.1.1.zip](https://github.com/yaodongdong0405-max/FuYaoStoryFlow/releases/download/v0.1.1/FuYaoStoryFlow-v0.1.1.zip) from the [release page](https://github.com/yaodongdong0405-max/FuYaoStoryFlow/releases/tag/v0.1.1). Unzip and put the entire `fuyao-storyflow` folder in one location.

- Use `~/.agents/skills/` for your user.
- Use `.agents/skills/` in the project for that project alone.

Check for local changes before replacing an existing copy. Keep `SKILL.md`, `references/`, and `agents/` together. If the skill doesn’t appear, restart Codex. [Official guide](https://developers.openai.com/codex/skills/)

</details>

### Try it

Start with a read-through. The example is fictional.

```text
$fuyao-storyflow
Don't rewrite yet.
Which detail matters?
Where do I give away
the ending? Quote it.

Dad’s learning to type.
Last night, Dad texted me
two words. My full name.
Mei Lin.
The last time he called
me that, I’d scored 38
out of 100 on a math test.
I called him right back.
“Dad, what’s wrong?”
“Nothing. I learned to
type today. Thought I’d
try your name first.”
```

Then try this in the same conversation.

```text
Edit the opening only.
Let us worry with Mei.
Keep the score and Dad’s
reply word for word.
Compare the two openings.
What do I gain or lose?
Then give a clean draft.
```

## Five ways to use it

| Request | What you get |
| --- | --- |
| **Diagnose.** Read just the first ten seconds. Keep my words. | A line to protect, a possible misunderstanding and a way to check. |
| **Restructure.** Start with the result. Only move whole paragraphs. | A map of the changes and a clean draft. |
| **Explore.** Try the father’s perspective and the daughter’s. Outlines only. | Two distinct ways to reveal information and a reason to choose each. |
| **Plan shots.** Use this SRT. The recording is locked. | Shot and sound cues with source timestamps and open questions. |
| **Review performance.** Where did we lose the most viewers? Where was the drop fastest? | A comparison using the data you supply, with limits on what it can tell you. |

The reference files and [extra examples](examples/README.md) are in Chinese. You can ask for English scripts and feedback. This text-only skill uses your current assistant. You don’t need Python or a separate model key. Your assistant’s pricing and data policies still apply. Remove private information before sharing drafts.

The skill doesn’t render videos, access accounts, fetch analytics or predict views. The [29 fictional practice cases](evals/README.md) check editing behavior. Audience response takes real viewers.

If it saved a line you almost cut, consider starring the project. If it cut the wrong one, [share a fictional example](https://github.com/yaodongdong0405-max/FuYaoStoryFlow/issues).

[Read the skill](skills/fuyao-storyflow/SKILL.md) · [Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT](LICENSE) © 2026 扶摇直上君
