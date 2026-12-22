# Maintaining this guide

## When REopt changes

1. Read the [release announcements](https://github.com/NatLabRockies/REopt-Analysis-Scripts/discussions/categories/announcements).
2. Open the live form with no site entered, select the affected technologies, and compare each default with `references/inputs-and-data.md`. Default values belong in that file. A few appear elsewhere because the explanation needs them, so search the folder for the old number.
3. Update the "read from the tool on" date in `SKILL.md`, `inputs-and-data.md`, `README.md` and `evals/test-prompts.md`.
4. Run `python scripts/build.py`, so you can test the new zip.
5. Try the prompts in `evals/test-prompts.md`.
6. Commit the sources and `dist/` together. If you forget to rebuild, GitHub Actions does it after you push to `main` and adds a "Rebuild dist" commit. Pull before your next change.

Use the live tool as the source for defaults. The manual can lag behind it.

## Editing rules

- **Keep `SKILL.md` short.** It loads every time. Put detail in `references/`.
- **One home for each fact.** Link to it instead of repeating it.
- **Write what a model gets wrong without help**: forced sizes, 0-year payback, blended rates, marginal emissions. General energy knowledge is already in the model.
- **Label rules of thumb** as rules of thumb.
- **No real site data.** Use only the web tool's public sample site in examples and tests.
- Use web form labels, not API field names.
- At most 100 files and 100 MB per skill. The `description` is limited to 1,024 characters.

## Offering one shared copy that updates

Gemini skills cannot follow a GitHub repository. To give users a copy that you update centrally, one person or team account can upload the skill and share it with **View** access from **Customize > Skills > More > Share skill**. Uploaded reference files must be shared separately. Reference files added from Google Drive use the current Drive version. Check your organization's sharing settings first.
