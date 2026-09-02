# Contributing

This is a reference people paste into production firewalls. Wrong data here breaks
real sites, so the bar is evidence, not recollection.

## Adding or correcting a crawler

Edit [`data/ai-crawlers.json`](data/ai-crawlers.json) first — it is the source of
truth. Then mirror the change into the README tables and any affected file in
`robots/` and `configs/`.

Include in the PR description **at least one** of:

- A raw access-log line showing the user agent (redact your own IPs, keep the crawler's).
- A link to the operator's own documentation.
- The output of `./scripts/verify-crawler-ip.sh <ip>` for the requesting IP.

Guesses, and lists copied from other repos without a primary source, get closed.

## Field rules

| Field | Rule |
|---|---|
| `ua_match` | The stable token only. No version numbers, no `Mozilla/5.0` prefix. |
| `ua_example` | One real string, copied verbatim from a log or vendor doc. |
| `robots_token` | Exact case as the vendor documents it, even if matching is case-insensitive. |
| `category` | `training`, `search`, `user`, `mixed`, or `directive-only`. |
| `verify.method` | `ip-list`, `rdns`, `asn`, or `none`. Don't invent an endpoint — a 404 URL is worse than admitting there isn't one. |
| `respects_robots` | `true`, `false`, or `"inconsistent"` with a note saying how you know. |

A crawler with no user agent of its own (`Google-Extended`, `Applebot-Extended`) must
have `ua_match: null` and category `directive-only`. Do not fill in a plausible-looking
string — those tokens are the most frequently fabricated entries in AI-crawler lists.

## Before you open the PR

```bash
python3 -c "import json; json.load(open('data/ai-crawlers.json'))"   # valid JSON
bash -n scripts/verify-crawler-ip.sh                                 # valid shell
```

If you touched an endpoint in `docs/ip-verification.md`, confirm it still returns 200
and update the "checked live on" date.

## Scope

In scope: AI training crawlers, AI search indexers, assistant fetchers, and the
robots.txt tokens that govern them.

Out of scope: general SEO bots, uptime monitors, security scanners, and scraping
tooling with no AI vendor behind it.
