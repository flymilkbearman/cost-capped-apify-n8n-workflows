# Cost-Capped Apify & n8n Automation Workflows (Zero Runaway Bills)

Production-ready **n8n workflow JSONs**, **cURL/API snippets**, and **MCP-ready** examples for three cost-capped, pay-per-event Apify Actors built to eliminate surprise bills, null-row charges, and HTTP 403 blocks.

| Workflow | Actor (Free $5/mo Apify Tier Included) | Key Safeguard | Pricing |
|---|---|---|---|
| **1. Weekly Meta Ad Library Spy** | [Meta & FB Ad Library Scraper](https://apify.com/flymilkbear/meta-ad-library-cost-capped-scraper?fpr=u0e1o9) | Hard `maxAds` stop + **0% null billing** | `$1.50 / 1K` validated ads ($0 start fee) |
| **2. Zero-Bounce B2B Email Enricher** | [MX-Verified B2B Contact Enricher](https://apify.com/flymilkbear/fast-website-email-social-contact-enricher?fpr=u0e1o9) | Live DNS MX check + **100% domain dedupe** | `$1.40–$2.00 / 1K` verified leads ($0 on empty) |
| **3. 4-ATS Global Job Search API** | [4-ATS Global Job API](https://apify.com/flymilkbear/startup-ats-hiring-signal-lead-scraper?fpr=u0e1o9) | Official Greenhouse/Lever/Ashby/Workable APIs (**0% 403**) | `$1.40–$2.00 / 1K` deduped jobs |

## Quick Start (1-Line cURL / n8n HTTP Request)

```bash
curl -X POST "https://api.apify.com/v2/acts/flymilkbear~meta-ad-library-cost-capped-scraper/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "adLibraryUrls": [
      "https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=shopify&search_type=keyword_unordered"
    ],
    "activeStatus": "active",
    "maxAds": 50,
    "proxyConfiguration": { "useApifyProxy": true }
  }'
```

## Guides & Documentation
- [How to Scrape Facebook & Meta Ad Library Without Surprise $27+ Bills](https://flymilkbear.com/blog/facebook-ad-library-scraper-cost-capped-2026)
- [Zero-Bounce MX-Verified B2B Email Enrichment Guide](https://flymilkbear.com/blog/mx-verified-b2b-email-enricher-zero-bounce-2026)
- [Scrape Greenhouse, Lever, Ashby & Workable Jobs With 0% 403 Blocks](https://flymilkbear.com/blog/4-ats-global-job-api-greenhouse-lever-ashby-workable-2026)

## Claude Desktop / Cursor MCP Server Setup

All 3 Actors also work directly inside **Claude Desktop, Cursor, Windsurf, or ChatGPT** via Apify's official MCP server (with **Adaptive Cost: `$0` on empty/blocked/duplicate rows** and Apify's `$5/mo` free tier):

```json
{
  "mcpServers": {
    "apify-cost-capped-stack": {
      "url": "https://mcp.apify.com/?tools=flymilkbear/meta-ad-library-cost-capped-scraper,flymilkbear/fast-website-email-social-contact-enricher,flymilkbear/startup-ats-hiring-signal-lead-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```
