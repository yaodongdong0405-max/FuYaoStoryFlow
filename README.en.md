# FuYaoStoryFlow

**Make good stories easier to discover, feel and share.**

[中文](README.md) · [Examples in Chinese](examples/README.md) · [Releases](https://github.com/yaodongdong0405-max/FuYaoStoryFlow/releases) · [MIT](LICENSE)

A short-form video script editing skill for creators who already have a draft. Bring a script, a subtitle file, or a shot list. Tell it which line you care about. It can suggest a different order, explain what the change costs, or make a case for leaving the draft alone.

## A line worth keeping twice

> Dad used to take me to the station. He'd press my bag into my hands.<br>
> “Here we are,” he'd say.<br>
> We're both terrible at saying how we feel.<br>
> Today Dad moved in with me. The elevator doors opened. I pressed his bag into his hands.<br>
> “Here we are,” I said.

In this fictional example, try cutting the middle explanation. Keep the repeated line and both gestures. One person has learned how to look after the other. On a voice-only track, check that a listener can still tell who speaks each time.

## Install in Codex

Paste this into a Codex conversation with the skill installer available.

```text
Use $skill-installer to install skills/fuyao-storyflow from the GitHub repository yaodongdong0405-max/FuYaoStoryFlow.
```

Or unzip `FuYaoStoryFlow-v0.1.1.zip` from [Releases](https://github.com/yaodongdong0405-max/FuYaoStoryFlow/releases). Place the entire `fuyao-storyflow` folder in either `~/.agents/skills/` for your user or `.agents/skills/` for one project. Keep the reference files alongside `SKILL.md`. Check for local edits before replacing an existing copy. If the skill does not appear, restart Codex. See the [Codex skills guide](https://developers.openai.com/codex/skills/).

## Try it

```text
$fuyao-storyflow Give me two complete English scripts with different structures.
Keep the first-person voice and don't invent a repair. Tell me which one you prefer.

I kept the broken kettle on the shelf. On moving day, I learned that my
roommate had kept the lid. We had each been waiting for the other to fix it.
```

| Task | Request |
| --- | --- |
| Diagnose | Identify one confusing moment. Keep my wording. |
| Restructure | Move the reveal earlier, keep the last line verbatim and give me a clean draft. |
| Explore | Show three different ways to tell this story. Outlines only. |
| Plan shots | Preserve the SRT timestamps and flag what still needs the actual footage. |
| Review performance | Explain why completion might rise while average watch time falls. |

The reference material is in Chinese. You can specify different languages for scripts and editorial notes. This text-only skill uses your current assistant. It requires no separate API key or Python runtime. Your host's pricing and privacy terms still apply. Remove sensitive details from drafts before sharing them.

It does not render videos, access platform accounts or predict views. The [practice cases](evals/README.md) are fictional. They do not measure audience response.

The five editing questions draw on [Tuan Le's essay](https://x.com/tuanle/status/2127094045239566601). See the [sources and limitations](skills/fuyao-storyflow/references/evidence.md) for background.

[Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [MIT License](LICENSE) © 2026 扶摇直上君
