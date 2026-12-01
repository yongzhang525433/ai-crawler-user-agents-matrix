<h1 align="center">🤖 AI Crawler User-Agent &amp; IP Matrix</h1>

<p align="center">
  <b>The most complete open reference for AI crawler user agents, IP verification, and robots.txt rules.</b><br>
  30 crawlers · 20 operators · major vendors re-verified 2026-12-01
</p>

<p align="center">
  <a href="data/ai-crawlers.json"><img src="https://img.shields.io/badge/crawlers-30-0F766E?style=for-the-badge" alt="30 crawlers"></a>
  <a href="https://github.com/yongzhang525433/ai-crawler-user-agents-matrix/actions/workflows/validate.yml"><img src="https://github.com/yongzhang525433/ai-crawler-user-agents-matrix/actions/workflows/validate.yml/badge.svg" alt="validate"></a>
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#-the-matrix">Matrix</a> ·
  <a href="#-pick-your-policy">Policy</a> ·
  <a href="#-copy-paste-configs">Configs</a> ·
  <a href="#-verify-that-a-crawler-is-real">Verification</a> ·
  <a href="#-faq">FAQ</a> ·
  <a href="README.zh-CN.md">中文</a>
</p>

---

> **Test your live site in 10 seconds.** Which of these 30 crawlers can actually reach
> your pages right now — and which is your WAF silently 403-ing?
> 👉 **[SearchVitals AI Crawler Access Checker](https://searchvitals.com/tools/ai-crawler-checker)** — free, no login.

---

## Why this repo exists

Every AI vendor now ships two to four *different* crawlers with *different* purposes,
and treats them as one thing in their own docs. The result is that most sites get the
policy exactly backwards: they block `OAI-SearchBot` (which would have cited them and
sent traffic) while leaving `GPTBot` (which trains on them and sends nothing) wide open.

This repo separates them, one row per crawler, so you can write a rule that means what
you think it means.

**The single most useful distinction:**

| | What it does | Block it and… |
|---|---|---|
| 🔴 **Training** | Bulk-collects pages to train model weights | Nothing changes for your users. No traffic lost. |
| 🟢 **AI search** | Indexes you so an assistant can cite you | You vanish from ChatGPT Search, Perplexity, Claude answers. |
| 🔵 **User-triggered** | A human pasted your URL into an assistant *right now* | That person sees *"I couldn't access that page."* |
| ⚪ **Directive-only** | A robots.txt token, no crawler of its own | Nothing to block at the firewall — robots.txt is the only lever. |

---

## 📋 The Matrix

Machine-readable version: [`data/ai-crawlers.json`](data/ai-crawlers.json)

> ⚠️ **Match on the token, not the full string.** Every version number below drifts —
> `GPTBot/1.1` becomes `1.2` without an announcement. Use a case-insensitive
> *substring* match on the token column. An exact-equality rule on the UA string is a
> rule that silently stops working.

### 🔴 Training crawlers

| Bot | Operator | robots.txt token | UA token to match | IP verification |
|---|---|---|---|---|
| **GPTBot** | OpenAI | `GPTBot` | `GPTBot` | [gptbot.json](https://openai.com/gptbot.json) |
| **ClaudeBot** | Anthropic | `ClaudeBot` | `ClaudeBot` | rDNS `.anthropic.com` |
| **Claude-Web** *(legacy)* | Anthropic | `Claude-Web` | `Claude-Web` | rDNS `.anthropic.com` |
| **Google-CloudVertexBot** | Google | `Google-CloudVertexBot` | `Google-CloudVertexBot` | [special-crawlers.json](https://developers.google.com/static/search/apis/ipranges/special-crawlers.json) |
| **meta-externalagent** | Meta | `meta-externalagent` | `meta-externalagent` | AS32934 |
| **Bytespider** | ByteDance | `Bytespider` | `Bytespider` | ❌ none published |
| **CCBot** | Common Crawl | `CCBot` | `CCBot` | ❌ AWS us-east-1 |
| **cohere-training-data-crawler** | Cohere | `cohere-training-data-crawler` | `cohere-training-data-crawler` | ❌ none published |
| **AI2Bot** | Allen Institute | `AI2Bot`, `AI2Bot-Dolma` | `AI2Bot` | ❌ none published |
| **Diffbot** | Diffbot | `Diffbot` | `Diffbot` | ❌ none published |
| **ImagesiftBot** | ImageSift / Hive | `ImagesiftBot` | `ImagesiftBot` | ❌ none published |
| **Omgilibot** | Webz.io | `Omgilibot`, `Webzio-Extended` | `omgilibot` | ❌ none published |
| **PanguBot** | Huawei | `PanguBot` | `PanguBot` | ❌ none published |

### 🟢 AI search / answer engines

| Bot | Operator | robots.txt token | UA token to match | IP verification |
|---|---|---|---|---|
| **OAI-SearchBot** | OpenAI | `OAI-SearchBot` | `OAI-SearchBot` | [searchbot.json](https://openai.com/searchbot.json) |
| **Claude-SearchBot** | Anthropic | `Claude-SearchBot` | `Claude-SearchBot` | rDNS `.anthropic.com` |
| **PerplexityBot** | Perplexity | `PerplexityBot` | `PerplexityBot` | [perplexitybot.json](https://www.perplexity.com/perplexitybot.json) |
| **Applebot** | Apple | `Applebot` | `Applebot` | [applebot.json](https://search.developer.apple.com/applebot.json) |
| **Amazonbot** | Amazon | `Amazonbot` | `Amazonbot` | rDNS `.crawl.amazonbot.amazon` |
| **YouBot** | You.com | `YouBot` | `YouBot` | ❌ none published |
| **Timpibot** | Timpi | `Timpibot` | `Timpibot` | ❌ none published |
| **bingbot** | Microsoft | `bingbot` | `bingbot` | rDNS `.search.msn.com` |

**Note:** `Amazonbot` and `bingbot` are tagged `mixed` in `data/ai-crawlers.json` — they
feed both classic search and AI surfaces, so this table's heading is a simplification.

### 🔵 User-triggered fetchers

Fired by a live human request. These are the ones you almost never want to block.

| Bot | Operator | robots.txt token | UA token to match | Obeys robots.txt? |
|---|---|---|---|---|
| **ChatGPT-User** | OpenAI | `ChatGPT-User` | `ChatGPT-User` | ✅ |
| **Claude-User** | Anthropic | `Claude-User` | `Claude-User` | ✅ |
| **Perplexity-User** | Perplexity | `Perplexity-User` | `Perplexity-User` | ⚠️ vendor states no |
| **meta-externalfetcher** | Meta | `meta-externalfetcher` | `meta-externalfetcher` | ✅ |
| **DuckAssistBot** | DuckDuckGo | `DuckAssistBot` | `DuckAssistBot` | ✅ |
| **MistralAI-User** | Mistral AI | `MistralAI-User` | `MistralAI-User` | ✅ |
| **cohere-ai** | Cohere | `cohere-ai` | `cohere-ai` | ✅ |

### ⚪ Directive-only tokens (no user agent exists)

These have **no crawler and no UA string**. Firewall rules matching them will never
fire — you can only set them in `robots.txt`. Any table that gives them a user agent
is wrong.

| Token | Operator | What it actually controls |
|---|---|---|
| `Google-Extended` | Google | Opts you out of Gemini training/grounding. **Does not** affect Google Search ranking or AI Overviews eligibility. Googlebot still crawls you. |
| `Applebot-Extended` | Apple | Opts you out of Apple Intelligence training while Applebot keeps indexing for Siri and Spotlight. |

**Microsoft has no equivalent token.** There is no `Bing-Extended`. The documented
lever for keeping content out of Copilot answers while staying in the Bing index is the
`nocache` / `noarchive` robots meta tag or `X-Robots-Tag` header.

---

## 🎯 Pick your policy

Three ready files in [`robots/`](robots/). Copy one to your web root as `robots.txt`
and edit the `Sitemap:` line.

| Recipe | For | File |
|---|---|---|
| **Be cited, don't be trained** ⭐ | Most businesses. Keeps AI search traffic, drops training. | [`allow-ai-search-block-training.txt`](robots/allow-ai-search-block-training.txt) |
| **Block everything** | Publishers, paywalls, active licensing talks. | [`block-all-ai.txt`](robots/block-all-ai.txt) |
| **Maximum visibility** | SaaS and docs sites optimising for AI recommendations. | [`allow-all-ai.txt`](robots/allow-all-ai.txt) |

<details>
<summary><b>⚠️ The robots.txt bug that breaks half of these configs</b></summary>

A crawler reads **exactly one group** — the most specific one matching its token — and
ignores every other group in the file, including `User-agent: *`.

```robots.txt
User-agent: *
Disallow: /admin/          # ← GPTBot never sees this line

User-agent: GPTBot
Disallow: /private/        # ← the ONLY rule GPTBot obeys
```

GPTBot here happily crawls `/admin/`. Once you give a bot its own group, that group must
repeat every rule you want it to follow. Rule of thumb: check with a validator, not by
reading.
</details>

---

## 🛠 Copy-paste configs

`robots.txt` is a polite request. Bytespider ignores it, and anyone can spoof any UA.
For rules you need *enforced*, use the edge.

| Platform | File | Notes |
|---|---|---|
| **Nginx** | [`configs/nginx-ai-crawlers.conf`](configs/nginx-ai-crawlers.conf) | `map`-based, plus rate-limiting and an anti-spoof block |
| **Apache** | [`configs/apache-htaccess.conf`](configs/apache-htaccess.conf) | `BrowserMatchNoCase` + `RequireAll` |
| **Cloudflare** | [`configs/cloudflare-waf.md`](configs/cloudflare-waf.md) | One-click toggle, custom WAF expressions, verified-bot anti-spoofing, rate limits, Worker example |
| **llms.txt** | [`configs/llms.txt.example`](configs/llms.txt.example) | Curated page map for assistants |

Two things every one of these gets wrong in the wild:

1. **Never 403 `/robots.txt`.** A crawler that can't fetch it concludes there are no
   rules and crawls everything. All configs here carve out an exception.
2. **Never allowlist by user agent alone.** See below.

---

## 🔍 Verify that a crawler is real

`curl -A "GPTBot"` looks exactly like OpenAI at the header level. Blocking by UA is
safe; *allowing* by UA is an open door.

```bash
# Is this hit really Google?
$ ./scripts/verify-crawler-ip.sh 66.249.66.1
66.249.66.1    VERIFIED    PTR=crawl-66-249-66-1.googlebot.com

# Audit a whole access log for impostors
$ grep -iE 'GPTBot|ClaudeBot|PerplexityBot' /var/log/nginx/access.log \
    | ./scripts/verify-crawler-ip.sh --stdin | grep SPOOF

# Generate an nginx allowlist from OpenAI's published ranges
$ ./scripts/verify-crawler-ip.sh --generate-nginx > /etc/nginx/conf.d/openai-ips.conf
```

Full guide, every published endpoint, and the forward-confirmed rDNS method:
**[`docs/ip-verification.md`](docs/ip-verification.md)**

---

## ❓ FAQ

<details>
<summary><b>Will blocking GPTBot remove me from ChatGPT?</b></summary>

No. `GPTBot` is training only. Citations in ChatGPT come from `OAI-SearchBot`
(the index) and `ChatGPT-User` (live fetches). Block `GPTBot`, keep the other two, and
you stay visible while opting out of training. This is the single most common
misconfiguration and the reason for recipe 1.
</details>

<details>
<summary><b>Does Google-Extended hurt my SEO?</b></summary>

No. It governs Gemini training and grounding only. Googlebot still crawls and ranks you
normally, and you remain eligible for AI Overviews — those are served from the regular
Search index, and there is no token that opts out of AI Overviews while keeping Search.
</details>

<details>
<summary><b>Bytespider is hammering my server and ignoring robots.txt.</b></summary>

Known behaviour. `robots.txt` will not fix it and ByteDance publishes no IP list to
verify against. Rate-limit or 403 it at the edge — nginx `limit_req` zone or a
Cloudflare rate-limiting rule, both in [`configs/`](configs/).
</details>

<details>
<summary><b>Should I block user-triggered fetchers?</b></summary>

Usually no. `ChatGPT-User`, `Claude-User` and `Perplexity-User` fire because a real
person asked an assistant about your page — often a prospect mid-evaluation. Blocking
them shows that person *"I couldn't access that page."* They also fetch one URL, not
your whole site, so there is no crawl-budget argument.
</details>

<details>
<summary><b>Is any of this legally binding?</b></summary>

`robots.txt` is a convention, not a contract. If you need enforcement, block at the edge
and state your terms explicitly on the site. Several vendors now offer paid licensing,
and Cloudflare's Pay Per Crawl meters access with HTTP 402.
</details>

<details>
<summary><b>How do I check my config is actually working?</b></summary>

Rules pass `nginx -t` and still block the wrong bot. Test from outside your network
against the real UA strings — the free checker linked at the top of this page does
exactly that, with no login and no install.
</details>

---

## 🧾 Data & freshness

`data/ai-crawlers.json` is the source of truth. It carries a version string, a
`ua_match` field per crawler (the only field you should match on in production), and a
`verify` block describing how to confirm the crawler is genuine.

The file is validated on every push by [`scripts/validate.py`](scripts/validate.py):
required fields, allowed categories, unique names, and a shell-syntax check for
`verify-crawler-ip.sh`. Run it locally before opening a PR.

**Last full re-verification: 2026-09-02.** Major vendors re-checked 2026-12-01:
OpenAI, Anthropic, Google, Apple, Meta, Perplexity, Microsoft. Vendors change tokens
and UA strings without notice. If you spot drift, a PR with one line of raw log output
is enough to start.

---

## 📁 What's in here

```
├── data/ai-crawlers.json          # Machine-readable source of truth (30 crawlers)
├── robots/                        # Three ready-to-deploy robots.txt policies
├── configs/                       # Nginx · Apache · Cloudflare WAF · llms.txt
├── docs/ip-verification.md        # Every published IP endpoint + FCrDNS method
├── scripts/verify-crawler-ip.sh   # Verify an IP, audit a log, generate an allowlist
├── scripts/validate.py            # Schema + consistency check for the data file
└── .github/workflows/validate.yml # CI: validates the data on every push
```

---

## 🔗 Related

- [AI Crawler Access Checker](https://searchvitals.com/tools/ai-crawler-checker) — test any domain against all 30 tokens, free, no login
- [Free SEO & AI tools](https://searchvitals.com/tools) — robots.txt tester, llms.txt generator, structured data checker, INP checker
- [llms.txt generator](https://searchvitals.com/tools/llms-txt-generator) — build a spec-compliant `llms.txt`

---

## 🤝 Contributing

New crawler in your logs? Version bump? A vendor published an IP list?
Open a PR — see [CONTRIBUTING.md](CONTRIBUTING.md). One row of raw log output is
enough evidence to start.

## 📄 License

MIT License. Maintained by **[SearchVitals](https://searchvitals.com)** — see [LICENSE](LICENSE).

Use it in commercial products, no attribution required. A ⭐ helps other engineers find it.
