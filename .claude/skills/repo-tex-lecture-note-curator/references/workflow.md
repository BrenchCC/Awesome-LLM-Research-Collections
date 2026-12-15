# TeX lecture fidelity

## New conversion or scoped correction

For a new lecture, cover the complete source and companion files. Record and reconcile counts of sections, subsections, display formulas, referenced equation labels, tables, figures (including TikZ), custom environments or callouts and bibliography entries against both QMD pages. For a correction, trace the affected source, dependencies, references and translated outputs. Recheck the full inventory if the change affects document-wide numbering or structure.

Use the repository topic and paired note conventions. Preserve supplied TeX/PDF bytes and record SHA-256 before moving them. Converting a lecture does not imply permission to publish the originals.

## Conversion

- Preserve the source faithfully on the Chinese page. Match its structure, claims, formulas, tables, figure order and conclusions in English. Localize reader-facing text. Map sections to headings, intuition and quotations to localized Quarto callouts, tables to Markdown tables and bibliography entries to a numbered list.
- Expand source-only macros. Use [QMD math](../../../../docs/curation/checks.md#math), preserve cross-references and keep visible equation numbers for displays referenced in the text. Retain complete original numbering only if requested.
- Preserve TikZ meaning and layout. Recreate unsupported figures as high-quality SVG in `notes/assets/<slug>/<lang>/` and localize only their text labels. If using Pandoc, check for dropped TikZ bodies and unsupported math environments.

## Acceptance

Verify source coverage, bilingual headings and figures, formula rendering, and any [download links and hashes](../../../../docs/curation/downloads.md). Include both local Feishu checks with the shared site checks for converted lectures. For explicitly authorized remote delivery verify the Pages artifact, review the Feishu plan for both pages and resources, and require authorization before manual apply. Confirm both languages and a no-change result on the subsequent authorized run. Do not infer remote success from local files.
