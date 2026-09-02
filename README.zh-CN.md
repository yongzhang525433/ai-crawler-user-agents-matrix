<h1 align="center">🤖 AI 爬虫 User-Agent 与 IP 特征库</h1>

<p align="center">
  <b>全网最完整的 AI 爬虫 User-Agent、IP 验证与 robots.txt 配置参考。</b><br>
  30 个爬虫 · 20 家厂商 · 已对厂商官方接口逐一实测 · 更新于 2026-09-02
</p>

<p align="center">
  <a href="https://searchvitals.com/tools/ai-crawler-checker"><img src="https://img.shields.io/badge/在线检测-测试你的站点-0F766E?style=for-the-badge&logo=googlechrome&logoColor=white" alt="AI 爬虫在线检测"></a>
  <a href="https://searchvitals.com/tools/llms-txt-generator"><img src="https://img.shields.io/badge/llms.txt-生成器-38BDF8?style=for-the-badge" alt="llms.txt 生成器"></a>
  <a href="https://opensource.org/licenses/MIT"><img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="MIT license"></a>
</p>

<p align="center"><a href="README.md">English</a> · 中文</p>

---

> **10 秒检测线上站点**：这 30 个爬虫里，哪些能真正访问到你的页面，哪些被 WAF 悄悄 403 了？
> 👉 **[SearchVitals AI 爬虫访问检测器](https://searchvitals.com/tools/ai-crawler-checker)** — 免费，无需登录。

---

## 为什么需要这个库

现在每家 AI 厂商都同时跑 2～4 个用途完全不同的爬虫，但自己的文档里往往混为一谈。
结果是大多数站点把策略配反了：屏蔽了会带来引用和流量的 `OAI-SearchBot`，却对只拿走
内容、不给回报的 `GPTBot` 完全放行。

**最关键的一条区分：**

| | 干什么 | 屏蔽后果 |
|---|---|---|
| 🔴 **训练型** | 批量抓取页面用于模型训练 | 对用户无影响，不损失任何流量 |
| 🟢 **AI 搜索型** | 建索引，让助手能引用你 | 从 ChatGPT Search、Perplexity、Claude 的答案里消失 |
| 🔵 **用户触发型** | 真人此刻正把你的链接丢给助手 | 对方看到「我无法访问该页面」 |
| ⚪ **纯指令型** | 只是一个 robots.txt token，没有爬虫 | 防火墙规则永远不会命中，只能写在 robots.txt |

---

## 📋 特征矩阵

机器可读版本：[`data/ai-crawlers.json`](data/ai-crawlers.json)

> ⚠️ **只匹配 token，不要匹配完整 UA 字符串。** 版本号随时会变（`GPTBot/1.1` → `1.2`
> 不会有任何公告）。请对 token 列做**不区分大小写的子串匹配**；全字符串等值匹配的规则
> 迟早会静默失效。

### 🔴 训练型爬虫

| 爬虫 | 厂商 | robots.txt token | UA 匹配 token | IP 验证方式 |
|---|---|---|---|---|
| **GPTBot** | OpenAI | `GPTBot` | `GPTBot` | [gptbot.json](https://openai.com/gptbot.json) |
| **ClaudeBot** | Anthropic | `ClaudeBot` | `ClaudeBot` | rDNS `.anthropic.com` |
| **Claude-Web**（遗留） | Anthropic | `Claude-Web` | `Claude-Web` | rDNS `.anthropic.com` |
| **Google-CloudVertexBot** | Google | `Google-CloudVertexBot` | `Google-CloudVertexBot` | [special-crawlers.json](https://developers.google.com/static/search/apis/ipranges/special-crawlers.json) |
| **meta-externalagent** | Meta | `meta-externalagent` | `meta-externalagent` | AS32934 |
| **Bytespider** | 字节跳动 | `Bytespider` | `Bytespider` | ❌ 未公布 |
| **CCBot** | Common Crawl | `CCBot` | `CCBot` | ❌ AWS us-east-1 |
| **cohere-training-data-crawler** | Cohere | `cohere-training-data-crawler` | 同左 | ❌ 未公布 |
| **AI2Bot** | Allen Institute | `AI2Bot`、`AI2Bot-Dolma` | `AI2Bot` | ❌ 未公布 |
| **Diffbot** | Diffbot | `Diffbot` | `Diffbot` | ❌ 未公布 |
| **ImagesiftBot** | ImageSift / Hive | `ImagesiftBot` | `ImagesiftBot` | ❌ 未公布 |
| **Omgilibot** | Webz.io | `Omgilibot`、`Webzio-Extended` | `omgilibot` | ❌ 未公布 |
| **PanguBot** | 华为 | `PanguBot` | `PanguBot` | ❌ 未公布 |

### 🟢 AI 搜索 / 问答引擎

| 爬虫 | 厂商 | robots.txt token | UA 匹配 token | IP 验证方式 |
|---|---|---|---|---|
| **OAI-SearchBot** | OpenAI | `OAI-SearchBot` | `OAI-SearchBot` | [searchbot.json](https://openai.com/searchbot.json) |
| **Claude-SearchBot** | Anthropic | `Claude-SearchBot` | `Claude-SearchBot` | rDNS `.anthropic.com` |
| **PerplexityBot** | Perplexity | `PerplexityBot` | `PerplexityBot` | [perplexitybot.json](https://www.perplexity.com/perplexitybot.json) |
| **Applebot** | Apple | `Applebot` | `Applebot` | [applebot.json](https://search.developer.apple.com/applebot.json) |
| **Amazonbot** | Amazon | `Amazonbot` | `Amazonbot` | rDNS `.crawl.amazonbot.amazon` |
| **YouBot** | You.com | `YouBot` | `YouBot` | ❌ 未公布 |
| **Timpibot** | Timpi | `Timpibot` | `Timpibot` | ❌ 未公布 |
| **bingbot** | 微软 | `bingbot` | `bingbot` | rDNS `.search.msn.com` |

### 🔵 用户触发型抓取

由真人实时请求触发，通常**不应该**屏蔽。

| 爬虫 | 厂商 | robots.txt token | UA 匹配 token | 遵守 robots.txt？ |
|---|---|---|---|---|
| **ChatGPT-User** | OpenAI | `ChatGPT-User` | `ChatGPT-User` | ✅ |
| **Claude-User** | Anthropic | `Claude-User` | `Claude-User` | ✅ |
| **Perplexity-User** | Perplexity | `Perplexity-User` | `Perplexity-User` | ⚠️ 官方声明不遵守 |
| **meta-externalfetcher** | Meta | `meta-externalfetcher` | `meta-externalfetcher` | ✅ |
| **DuckAssistBot** | DuckDuckGo | `DuckAssistBot` | `DuckAssistBot` | ✅ |
| **MistralAI-User** | Mistral AI | `MistralAI-User` | `MistralAI-User` | ✅ |
| **cohere-ai** | Cohere | `cohere-ai` | `cohere-ai` | ✅ |

### ⚪ 纯指令型 token（不存在对应 UA）

这两个 token **没有爬虫、没有 UA 字符串**，防火墙里写规则永远不会命中，只能在
`robots.txt` 中声明。网上给它们编造 UA 的表格都是错的。

| Token | 厂商 | 实际控制什么 |
|---|---|---|
| `Google-Extended` | Google | 退出 Gemini 训练与 grounding。**不影响** Google 搜索排名，也不影响 AI Overviews 资格，Googlebot 照常抓取。 |
| `Applebot-Extended` | Apple | 退出 Apple Intelligence 训练，同时保留 Applebot 为 Siri / Spotlight 建索引。 |

**微软没有对应 token**，不存在 `Bing-Extended`。官方给出的做法是用 `nocache` /
`noarchive` 的 robots meta 标签或 `X-Robots-Tag` 响应头。

---

## 🎯 三套现成策略

见 [`robots/`](robots/) 目录，复制到网站根目录改名 `robots.txt`，改掉 `Sitemap:` 一行即可。

| 方案 | 适用 | 文件 |
|---|---|---|
| **允许引用、拒绝训练** ⭐ | 绝大多数企业站 | [`allow-ai-search-block-training.txt`](robots/allow-ai-search-block-training.txt) |
| **全部屏蔽** | 付费墙媒体、正在谈内容授权 | [`block-all-ai.txt`](robots/block-all-ai.txt) |
| **最大曝光（GEO）** | SaaS、文档站 | [`allow-all-ai.txt`](robots/allow-all-ai.txt) |

> **⚠️ 一个能让配置全部失效的坑**：爬虫只会读**一个** group（token 最匹配的那个），
> 其余 group 包括 `User-agent: *` 全部忽略。一旦给某个 bot 单独开了 group，你希望它
> 遵守的规则必须在那个 group 里**重写一遍**。

---

## 🛠 服务器 / WAF 配置

`robots.txt` 只是君子协定：Bytespider 不遵守，UA 谁都能伪造。需要强制生效就上边缘层。

| 平台 | 文件 |
|---|---|
| **Nginx** | [`configs/nginx-ai-crawlers.conf`](configs/nginx-ai-crawlers.conf) |
| **Apache** | [`configs/apache-htaccess.conf`](configs/apache-htaccess.conf) |
| **Cloudflare** | [`configs/cloudflare-waf.md`](configs/cloudflare-waf.md) |
| **llms.txt** | [`configs/llms.txt.example`](configs/llms.txt.example) |

两个高频错误：

1. **不要 403 掉 `/robots.txt`**。爬虫拿不到它会认为「没有任何限制」，然后全站抓取。
2. **不要只凭 UA 放行**。`curl -A "GPTBot"` 在 header 层面和 OpenAI 完全一样。

---

## 🔍 验证爬虫真伪

```bash
# 这个请求真的是 Google 吗？
$ ./scripts/verify-crawler-ip.sh 66.249.66.1
66.249.66.1    VERIFIED    PTR=crawl-66-249-66-1.googlebot.com

# 扫一遍访问日志找冒充者
$ grep -iE 'GPTBot|ClaudeBot|PerplexityBot' /var/log/nginx/access.log \
    | ./scripts/verify-crawler-ip.sh --stdin | grep SPOOF

# 用 OpenAI 官方公布的网段生成 nginx 白名单
$ ./scripts/verify-crawler-ip.sh --generate-nginx > /etc/nginx/conf.d/openai-ips.conf
```

完整方法、全部官方 IP 接口、正反向 DNS 双向确认（FCrDNS）：
**[`docs/ip-verification.md`](docs/ip-verification.md)**

---

## ❓ 常见问题

**屏蔽 GPTBot 会让我从 ChatGPT 里消失吗？**
不会。`GPTBot` 只负责训练。ChatGPT 里的引用来自 `OAI-SearchBot`（索引）和
`ChatGPT-User`（实时抓取）。屏蔽前者、保留后两者，既退出训练又保住曝光——这是本库
推荐方案一的全部意义。

**Google-Extended 会影响 SEO 吗？**
不会。它只管 Gemini 的训练与 grounding，Googlebot 照常抓取和排名，AI Overviews 资格
也不受影响（目前不存在「保留搜索但退出 AI Overviews」的 token）。

**Bytespider 疯狂抓取还不看 robots.txt 怎么办？**
已知行为，且字节没公布 IP 段无法校验。只能在边缘层限速或 403，见
[`configs/`](configs/) 里的 nginx `limit_req` 与 Cloudflare 限速规则。

**要屏蔽用户触发型爬虫吗？**
一般不要。它们背后是正在了解你产品的真人，而且只抓一个 URL，不存在抓取预算问题。

---

## 📄 许可

MIT License，由 **[SearchVitals](https://searchvitals.com)** 维护 — 见 [LICENSE](LICENSE)。

可商用，无需署名。觉得有用就点个 ⭐。
