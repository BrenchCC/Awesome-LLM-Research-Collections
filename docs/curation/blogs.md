# Blog records

Edit the matching item in [data/blog_shares.json](../../data/blog_shares.json). Verify the title, publication date, canonical URL, summary and any linked official GitHub repository against the post. Use exactly these eight fields.

```json
{
  "slug": "stable-lowercase-slug",
  "date": "YYYY-MM-DD",
  "title_en": "Official or English title",
  "title_zh": "本地化标题或适合保留的官方标题",
  "description_en": "One concise English summary.",
  "description_zh": "一句有原文依据的中文简介。",
  "blog_url": "https://example.com/post",
  "github_url": ""
}
```

Use a stable slug matching `^[a-z0-9]+(?:-[a-z0-9]+)*$`. Both slug and canonical blog URL must be unique. Use a valid calendar date, nonempty titles and descriptions and absolute HTTP(S) URLs. Keep `github_url` as the empty string when there is no official linked repository. Do not invent dates or links.

[The generator](../../scripts/sync_blog_shares.py) sorts by descending date and owns both README blog sections and both blog indexes. Keep blogs separate from papers and notes. Report missing dates, ambiguous URLs, absent GitHub links or failed renders.
