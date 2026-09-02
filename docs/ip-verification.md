# Verifying AI crawlers by IP

A `User-Agent` header is a string the client chooses. `curl -A "GPTBot" https://yoursite.com`
is indistinguishable from OpenAI at the header level. So:

- **Blocking** by user agent is fine. Worst case a liar gets blocked, which is the goal anyway.
- **Allowing** by user agent is a hole. Every rule that grants access by name needs an IP check behind it.

Two ways to verify, depending on what the vendor publishes.

---

## Method A — published IP ranges (strongest)

These vendors publish a JSON file of their crawler CIDRs. All endpoints below were
checked live on **2026-09-02** and returned HTTP 200.

| Operator | Endpoint | Covers |
|---|---|---|
| OpenAI | `https://openai.com/gptbot.json` | GPTBot |
| OpenAI | `https://openai.com/searchbot.json` | OAI-SearchBot |
| OpenAI | `https://openai.com/chatgpt-user.json` | ChatGPT-User |
| Perplexity | `https://www.perplexity.com/perplexitybot.json` | PerplexityBot |
| Perplexity | `https://www.perplexity.com/perplexity-user.json` | Perplexity-User |
| Apple | `https://search.developer.apple.com/applebot.json` | Applebot |
| Google | `https://developers.google.com/static/search/apis/ipranges/googlebot.json` | Googlebot (and therefore Google-Extended fetches) |
| Google | `https://developers.google.com/static/search/apis/ipranges/special-crawlers.json` | Google-CloudVertexBot and other special crawlers |
| Google | `https://developers.google.com/static/search/apis/ipranges/user-triggered-fetchers-google.json` | Google user-triggered fetchers |

All of them share one schema:

```json
{
  "creationTime": "2025-10-30T11:00:00.000000",
  "prefixes": [
    { "ipv4Prefix": "23.98.142.176/28" },
    { "ipv6Prefix": "2a01:111:2054:b000::/52" }
  ]
}
```

Pull them into an nginx `geo{}` block:

```bash
./scripts/verify-crawler-ip.sh --generate-nginx > /etc/nginx/conf.d/openai-ips.conf
nginx -t && systemctl reload nginx
```

Re-run it on a schedule. These files change without announcement — a stale allowlist
starts 403-ing the crawler you wanted.

```cron
0 4 * * 1 /opt/ai-matrix/scripts/verify-crawler-ip.sh --generate-nginx > /etc/nginx/conf.d/openai-ips.conf && nginx -s reload
```

---

## Method B — forward-confirmed reverse DNS (when there is no list)

Anthropic, Amazon, Microsoft and DuckDuckGo do not publish crawler CIDRs.
`https://www.anthropic.com/ips.txt` is **404** — do not cite it, and be sceptical of
blog posts that do. Use FCrDNS instead.

Three steps, and skipping the third is the classic mistake:

1. Reverse-lookup the IP → get a hostname.
2. Check the hostname ends in a domain the vendor owns.
3. **Forward-resolve that hostname and confirm it points back to the same IP.**

Step 3 is what makes it trustworthy. Anyone can set a PTR record claiming to be
`crawler.openai.com`; nobody but the domain owner can make that name resolve back.

```bash
$ ./scripts/verify-crawler-ip.sh 66.249.66.1
66.249.66.1    VERIFIED    PTR=crawl-66-249-66-1.googlebot.com
```

Known-good suffixes:

| Operator | Hostname suffix |
|---|---|
| Anthropic | `.anthropic.com` |
| Amazon | `.crawl.amazonbot.amazon` |
| Microsoft / Bing | `.search.msn.com` |
| Google | `.googlebot.com`, `.google.com` |
| Apple | `.applebot.apple.com` |
| DuckDuckGo | `.duckduckgo.com` |

Audit yesterday's log in one line:

```bash
grep -iE 'ClaudeBot|Claude-User|Amazonbot|bingbot' /var/log/nginx/access.log \
  | ./scripts/verify-crawler-ip.sh --stdin \
  | grep SPOOF
```

---

## Method C — ASN (Meta)

Meta publishes no per-crawler list. Their crawlers come out of **AS32934**:

```bash
whois -h whois.radb.net -- '-i origin AS32934' | awk '/^route:/ {print $2}'
```

Coarse — that ASN also carries Facebook's link preview fetchers and other traffic —
but it is enough to catch an obvious spoof.

---

## No verification available

**Bytespider, CCBot, MistralAI-User, cohere-ai, AI2Bot, YouBot, Diffbot,
ImagesiftBot, Omgilibot, Timpibot, PanguBot.**

No published ranges, no reliable rDNS. CCBot runs from AWS `us-east-1`, so its
addresses are shared with half the internet — never allowlist by IP there.

For this tier, only ever *block* or *rate-limit* by user agent. Never grant
anything on the strength of the name.

---

## Cloudflare shortcut

If you are behind Cloudflare, skip all of the above for the vendors it tracks and use
the signed signal in a WAF expression:

```
cf.client.bot_management.verified_bot
```

Cloudflare validates the crawler independently of the UA header. Details and
copy-paste rules: [`configs/cloudflare-waf.md`](../configs/cloudflare-waf.md).

---

## Sanity-check the whole setup

Once the rules are live, confirm from outside your network that you are blocking
exactly what you meant to and nothing else:
**[SearchVitals AI Crawler Access Checker](https://searchvitals.com/tools/ai-crawler-checker)**
