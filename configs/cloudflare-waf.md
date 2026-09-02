# Cloudflare — AI crawler rules

Cloudflare sees the request before your origin does, which makes it the only
layer that reliably stops a crawler ignoring `robots.txt`. Three ways to do it,
cheapest first.

> Check what your zone is doing right now:
> **[SearchVitals AI Crawler Access Checker](https://searchvitals.com/tools/ai-crawler-checker)**

---

## 1. The one-click switch (no rule writing)

**Security → Bots → AI Scrapers and Crawlers → On**

Available on every plan including Free. Blocks the training crawlers Cloudflare
tracks, and it verifies signatures rather than trusting the UA string — so
spoofed `GPTBot` requests are caught too.

The catch: it is all-or-nothing across the vendors on Cloudflare's list, and the
list is theirs, not yours. If you want Perplexity indexed but GPTBot out, skip to
the custom rules below.

Related toggles worth knowing:
- **AI Labyrinth** — feeds unverified crawlers generated decoy pages instead of a
  403. Use when you want scraping to be expensive rather than blocked.
- **Pay Per Crawl** — meters crawler access with HTTP 402 for participating bots.

---

## 2. Custom WAF rule — block training, keep answer engines

**Security → WAF → Custom rules → Create rule**, action **Block**:

```
(http.user_agent contains "GPTBot")
or (http.user_agent contains "ClaudeBot")
or (http.user_agent contains "Claude-Web")
or (http.user_agent contains "CCBot")
or (http.user_agent contains "Bytespider")
or (http.user_agent contains "meta-externalagent")
or (http.user_agent contains "Google-CloudVertexBot")
or (http.user_agent contains "cohere-training-data-crawler")
or (http.user_agent contains "AI2Bot")
or (http.user_agent contains "Diffbot")
or (http.user_agent contains "ImagesiftBot")
or (http.user_agent contains "omgilibot")
or (http.user_agent contains "PanguBot")
```

Add an exception above it so `robots.txt` is never blocked — a bot that gets a
403 on `robots.txt` treats the site as having no rules at all:

```
(http.request.uri.path eq "/robots.txt")
```
→ action **Skip** → *All remaining custom rules*.

---

## 3. Anti-spoofing rule (the one most people miss)

Allowing `PerplexityBot` by user agent means allowing anyone who types
`PerplexityBot` into curl. Cloudflare exposes a verified-bot signal that is not
forgeable:

**Block** when a request claims to be an AI crawler but is not a verified bot:

```
(not cf.client.bot_management.verified_bot
 and (http.user_agent contains "GPTBot"
      or http.user_agent contains "OAI-SearchBot"
      or http.user_agent contains "ChatGPT-User"
      or http.user_agent contains "ClaudeBot"
      or http.user_agent contains "Claude-SearchBot"
      or http.user_agent contains "Claude-User"
      or http.user_agent contains "PerplexityBot"
      or http.user_agent contains "Perplexity-User"
      or http.user_agent contains "Applebot"
      or http.user_agent contains "Amazonbot"))
```

`cf.client.bot_management.verified_bot` is available on all plans in WAF
expressions. On Free/Pro you can substitute `cf.bot_management.verified_bot` if
your zone predates the rename.

---

## 4. Rate limit instead of block

For a crawler you tolerate but don't trust — Bytespider is the usual candidate:

**Security → WAF → Rate limiting rules**

| Field | Value |
|---|---|
| If incoming requests match | `http.user_agent contains "Bytespider"` |
| Rate | 10 requests per 1 minute |
| Counting characteristic | IP with NAT support |
| Action | Block, 1 hour |

---

## 5. Worker — serve a different page to AI crawlers

Cloaking risk applies: showing a bot content a human cannot see violates Google's
guidelines and can get you demoted. Only use this for *additive* markup, such as
injecting license terms or a citation hint into the same document.

```js
export default {
  async fetch(request, env) {
    const ua = request.headers.get("user-agent") || "";
    const isAiSearch = /OAI-SearchBot|PerplexityBot|Claude-SearchBot/i.test(ua);
    const response = await fetch(request);

    if (!isAiSearch) return response;

    const patched = new Response(response.body, response);
    patched.headers.set("X-Content-License", "CC-BY-4.0; attribution required");
    return patched;
  },
};
```
