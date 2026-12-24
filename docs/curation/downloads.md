# Authorized note downloads

Enable only the local PDF or TeX files explicitly requested for that bilingual pair. Existing files, directory scans and wildcard matches grant no permission. Keep authorized links on unrelated edits. Do not translate, duplicate, rebuild or replace source attachments unless specifically requested. Record the original SHA-256 before moving supplied files and verify unchanged bytes afterward.

Use `notes/assets/<slug>/` for shared downloads. Include each approved file in both lists on each page. The example assumes both files were requested. Keep the same normalized paths and order, localizing only link text. Do not enable global resources in `_quarto.yml` or expose downloads in README or Notes cards.

```yaml
resources:
  - ../../../assets/<slug>/<file>.pdf
  - ../../../assets/<slug>/<file>.tex
other-links:
  - text: Download Original PDF
    href: ../../../assets/<slug>/<file>.pdf
    icon: file-earmark-pdf
  - text: Download Original TeX
    href: ../../../assets/<slug>/<file>.tex
    icon: file-earmark-code
```

The [validator](../../scripts/check_note_attachments.py) and [converter](../../scripts/feishu_wiki_sync/content.py) require nonempty labels, unique existing files within the repository, matching paired paths and order, and at most 20 MiB (20 × 1024 × 1024 bytes) per file. Check that no extra download appears in `resources` even if absent from `other-links`. That field also controls what Quarto copies.

For a download change, verify native `quarto-other-links` on the intended pages, no unintended exposure, and matching SHA-256 in `_site/`. Pages CI passes `--bundle-dir _note-downloads --manifest _note-downloads/manifest.json` to the validator and uploads `note-downloads-<commit>` with one copy per authorized file and the manifest. Inspect that artifact when remote verification is requested. Feishu validates the same metadata, emits `<source>` resources and includes the authorized file bytes in each page hash.
