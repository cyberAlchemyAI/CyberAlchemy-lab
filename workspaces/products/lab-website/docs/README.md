# Where should I edit a documentation page?

[Website workspace](../README.md) · [Lab documentation](../../../../docs/lab/README.md)

A page on GitHub and an article on the website can share the same explanation. The right place to edit depends on how the reader gets that page.

| Change | Edit here | How to check it |
| --- | --- | --- |
| Improve navigation on GitHub | [Lab documentation home](../../../../docs/lab/README.md) or a section index maintained as Markdown | Follow the relative links in a repository viewer. |
| Change an explanation shared with the website | Find the output file in the [import manifest](../../../../docs/lab/IMPORT-MANIFEST.json), then locate the matching site source or [editorial copy](../implementation/site/editorial-copy.json). | Review the built article and the corresponding imported Markdown. |
| Repair headings, diagrams or links created during import | [Markdown importer](../../../../tooling/docs/import_site_docs.py) | Compare the affected pages and check the new output hashes. |
| Change website layout or navigation | [Website implementation](../implementation/site/README.md) and [design notes](../implementation/site/DESIGN.md) | Build and inspect the site locally. |

## Example question

A reader sees two titles on a GitHub reference page. The website has a single title. Check the manifest for that page's `output`, then inspect how the importer combines the page title and article heading. A fix there can repair the whole family of pages in the next import.

## Check before publishing

From the Lab repository root, run the documentation check.

```bash
python3 tooling/docs/check_lab_docs.py
```

For the website, follow [build instructions](../implementation/site/README.md) and inspect the output in `implementation/site/dist/` within this workspace. The build, [Markdown import](../../../../docs/lab/MAINTENANCE.md) and [deployment](../implementation/site/DEPLOYMENT.md) are separate operations. A local build leaves the checked-in Markdown unchanged.
