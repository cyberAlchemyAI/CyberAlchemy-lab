# Maintaining the repository documentation

[Documentation home](README.md)

## Edit the appropriate surface

Check the `pages` list in the [import manifest](IMPORT-MANIFEST.json) before editing a file.

- **Listed pages** come from [the importer](../../tooling/docs/import_site_docs.py). Adjust the website source for content changes and `github_markdown` for GitHub formatting.
- **Reader navigation** such as the [documentation home](README.md), [walkthrough](quickstart.md), [product thesis](../../product/lab/THESIS.md) and section indexes outside the manifest is maintained as Markdown.
- **Captured assets** retain their exact bytes. Their internal relative links use the original source layout. Keep the [source index](assets/README.md) up to date so readers can find navigable versions.

Run `python3 tooling/docs/check_lab_docs.py` from the repository root after changing documentation. This checks local links, headings, anchors, images and manifest hashes. It covers the Lab edition, the main product guides and the workspace entry points listed in the checker. It skips external URLs and the contents of frozen evidence files.

The checker compares the expandable panels in the [AlchLang module grammar](../../workspaces/products/craft/docs/reference/alchlang-grammar.md) with the [Core EBNF](../../workspaces/products/craft/implementation/cli/docs/COMMERCE-GRAMMAR-V1.ebnf). Keep productions in source order. The comparison skips blank lines and standalone EBNF comments.

The `github-v2` formatting pass updated the checked-in Markdown and its output hashes using the existing edition. The source hashes and capture dates still describe the original website import. A fresh import requires a reviewed website build.

For a change to an imported explanation, update its maintained source and rerun the import. Keep exact governing statements, the examples’ candidate standing, model boundaries and source capture dates intact. A prose edit supplies no reason to change an authority record.

The full website's maintained source and build now live in the [website workspace](../../workspaces/products/lab-website/implementation/site/README.md). After a reviewed build, its generated pages are at `workspaces/products/lab-website/implementation/site/dist/governance-lab-series`. The Markdown import remains a separate operation; the website build does not replace these Markdown pages.

The adopted explanatory wording lives in `workspaces/products/lab-website/implementation/site/editorial-copy.json`. Edit the relevant passage there, rebuild the site, then import the final pages. The prose edition uses the natural editorial voice selected on 12 October 2026. Exact formal bodies keep their captured wording.

## Refresh an imported edition

From repository root, run:

```bash
python3 tooling/docs/import_site_docs.py --site workspaces/products/lab-website/implementation/site/dist/governance-lab-series
```

The argument is the reviewed documentation folder containing its generated HTML, catalog, templates and assets. Craft and the linked robot-learning series are read from their sibling documentation folders. Readers need neither those folders nor this command after the Markdown edition has been added to the repository.

The importer uses only the Python standard library. It reads source HTML without running scripts, rewrites links to repository Markdown or source records, copies referenced illustrations, creates standalone SVG diagrams and includes diagram labels as text. It writes an import manifest with hashes, capture scope and unresolved references. Review any unresolved references before presenting the edition as self-contained.

The command replaces imported pages and refreshes their manifest. It does not write canonical authority records, run the Lab, grant permissions, authorize deployment, commit or publish.

## Visual assets

The illustrations and diagrams in `assets/` accompany the explanation. Diagram geometry and labels come from the reviewed website; embedded styles allow SVGs to be displayed as ordinary repository images. The original KEP design vocabulary supplies their colors and visual presentation. Styles are explanatory presentation, not Lab definitions or governing contracts.

Each diagram also carries its labels in the Markdown text. The company-brain overview uses Mermaid plus an ordinary responsibilities table, so the explanation survives viewers without Mermaid support.

## Standing and freshness

The reference selection is dated in [the catalog](reference/catalog-snapshot.json). Current source links may evolve after import. Check the import manifest and repository authority selection before relying on a captured version as the current governing one.

Operational descriptions keep the selected runtime's source profile and evidence scope. Research ambitions, plans, candidate implementations and admitted implementations retain distinct standing.

## GitHub exercises

Maintain the [reader worksheet](research/worksheet.md) alongside the website study questions. The importer sends readers of the JavaScript form to that worksheet. It also links the historical runtime overview to the [local walkthrough](runtime/quickstart.md). Keep these two guides outside the import manifest. When changing those links, update `github_markdown` in the importer and check the corresponding generated pages and manifest hashes.

## Runtime handbook

Maintain runtime narrative/source-map and explicit reviewed selection in `workspaces/products/lab-website/implementation/site/source/governance-lab-series/runtime`; update the exact site.json selection hash after independent review. Never select an edition by largest filename. Build first, then import the final 14 registered runtime article routes. Generated runtime Markdown is a projection, not another maintained narrative owner. Check source integrity, standing scope, observed failures and remaining journeys separately from site rendering.
