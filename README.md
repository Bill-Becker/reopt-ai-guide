# REopt web tool guide for AI assistants

Files that help Gemini, Claude, ChatGPT and similar assistants guide people through the [REopt web tool](https://reopt.nlr.gov/tool): choosing a scenario, finding input data, filling in the form, and understanding the results.

The assistant does not run REopt. You run the web tool, and the assistant helps before and after.

## Add it to Gemini

### Option 1: install as a skill (recommended)

You do this once, on a computer. Gemini can then use it in any chat.

1. Download [`dist/reopt-web-tool-guide.zip`](dist/reopt-web-tool-guide.zip).
2. Go to [gemini.google.com](https://gemini.google.com), then **Customize > Skills > Create > Upload**.
3. Choose the zip file, review it, and click **Create**.
4. In a chat, type `/` and pick **reopt-web-tool-guide**, or just ask about REopt.

To update, download the new zip, open the skill, and choose **More > Replace skill**.

### Use it beside the web tool, with Gemini in Chrome

Gemini in Chrome opens next to the page you are on and can read it, so there is no need to download or paste results. It has its own skills list, so upload the skill there too, even if you did Option 1.

1. In desktop Chrome, go to `chrome://skills`.
2. Click **Create > Upload file** and choose the same `reopt-web-tool-guide.zip`.
3. Open the REopt form or a results page, then open Gemini in Chrome.
4. **On a results page, click Results Comparison, Inputs and Defaults, and leave all three open.** Gemini can't read collapsed sections. On the form, open the section you need help with.
5. Check that the current tab is shared, type `/`, and pick **reopt-web-tool-guide**.

Google is rolling this out gradually, starting with Chrome 157. On a work or school account, an administrator must turn on Gemini in Chrome.

### Option 2: import this repository into one chat

Nothing to install, but it applies only to that chat. Computer only.

1. In a new chat, click **Add file > More uploads > Import code**.
2. Paste this repository's URL and click **Import**.
3. Start with: *"Follow skills/reopt-web-tool-guide/SKILL.md to help me use the REopt web tool."*

Gemini takes a snapshot when you import. It does not follow later changes. Pasting the URL into the message box does not work; use the import step.

### Option 3: create a Gem (work and school accounts)

Gems have been replaced by skills on personal accounts, and are due to be on work and school accounts during 2027. If you still use one, paste the body of `SKILL.md` as the instructions and add the six files in `references/` as knowledge.

## Add it to another assistant

- **Tools that accept skills** (a folder with a `SKILL.md`): upload the same zip.
- **Anything else**: attach [`dist/reopt-web-tool-guide-single-file.md`](dist/reopt-web-tool-guide-single-file.md) to a chat or project and say "Follow this guide."

## Try it

- "I run a 60,000 ft² school in Phoenix and want to know if solar and a battery make sense. What do I enter in REopt?"
- "Which rate on this utility bill do I pick in REopt?" (attach the bill)
- "Look at my REopt results. Is this a good project?" (with the results page open and shared, or the PDF attached)
- "My REopt run came back infeasible. What do I check?"

**For results,** open the results page in Chrome, expand Results Comparison, Inputs and Defaults, and use Gemini in Chrome. In other tools, try pasting the results link. If the assistant can't read it, use the page's Download PDF button and attach the file, or paste the text of the tabs you need.

**Check before you share.** Bills, load data and results can be sensitive, and anyone with a results link can open it. Follow your organization's rules on what may go into an AI tool.

## What is in here

| Path | Purpose |
|---|---|
| `skills/reopt-web-tool-guide/SKILL.md` | Core instructions, and which reference to read when |
| `skills/reopt-web-tool-guide/references/` | Six topic files, loaded only when needed |
| `dist/` | Ready-to-upload zip and a single-file version, both generated |
| `evals/test-prompts.md` | Questions with expected answers, for checking changes |
| `scripts/build.py` | Checks the skill and rebuilds `dist/`. Runs automatically on GitHub |
| `MAINTAINING.md` | How to keep it current |

## Limits

AI assistants make mistakes. Check important values against the web tool and its Help Manual. REopt results are for screening. Do not make investment decisions from them alone.

Default values were read from the live tool on 2026-12-21. When the tool shows something different, trust the tool.

## Questions

For REopt itself, use the [user forum](https://github.com/NatLabRockies/REopt-Analysis-Scripts/discussions). For these files, open an issue here.

## License

Apache License 2.0. See [`LICENSE`](LICENSE).
