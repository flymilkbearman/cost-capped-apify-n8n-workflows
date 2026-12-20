#!/usr/bin/env python3
"""FlyMilkBear Cost-Capped B2B Data MCP Server (stdio JSON-RPC 2.0)."""
import json
import os
import sys
import urllib.parse
import urllib.request

TOOLS = [
    {
        "name": "verify_domain_mx",
        "description": "Verify whether a B2B domain has active DNS MX mail records via Cloudflare DoH.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domain": {"type": "string", "description": "Company domain name (e.g. stripe.com)"}
            },
            "required": ["domain"],
        },
    },
    {
        "name": "find_b2b_leads",
        "description": "Run FlyMilkBear Cost-Capped B2B Leads Finder on Apify ($0.002/verified lead, hard maxLeads cap).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "keywords": {"type": "array", "items": {"type": "string"}, "description": "Industry or niche keywords"},
                "location": {"type": "string", "description": "Target city, state, or country"},
                "maxLeads": {"type": "integer", "default": 5, "minimum": 1, "maximum": 100},
                "verifyMx": {"type": "boolean", "default": True},
            },
            "required": ["keywords"],
        },
    },
]


def call_tool(name: str, args: dict) -> dict:
    if name == "verify_domain_mx":
        domain = str(args.get("domain", "")).strip().lower()
        if not domain:
            return {"content": [{"type": "text", "text": "Error: domain is required"}], "isError": True}
        url = f"https://cloudflare-dns.com/dns-query?name={urllib.parse.quote(domain)}&type=MX"
        req = urllib.request.Request(url, headers={"Accept": "application/dns-json", "User-Agent": "FlyMilkBear-MCP/1.0"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        answers = [a.get("data", "") for a in data.get("Answer", []) if a.get("type") == 15]
        result = {"domain": domain, "deliverable": bool(answers), "mx_records": answers}
        return {"content": [{"type": "text", "text": json.dumps(result, indent=2)}]}

    if name == "find_b2b_leads":
        token = os.environ.get("APIFY_TOKEN", "").strip()
        if not token:
            return {
                "content": [{"type": "text", "text": "APIFY_TOKEN environment variable is required to run Apify B2B Leads Finder."}],
                "isError": True,
            }
        payload = json.dumps({
            "keywords": args.get("keywords", ["B2B SaaS"]),
            "location": args.get("location", "San Francisco"),
            "maxLeads": int(args.get("maxLeads", 5)),
            "verifyMx": bool(args.get("verifyMx", True)),
        }).encode("utf-8")
        url = f"https://api.apify.com/v2/acts/MydczJdtJiaA8uiVP/run-sync-get-dataset-items?token={urllib.parse.quote(token)}&timeout=90"
        req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
        with urllib.request.urlopen(req, timeout=100) as resp:
            items = json.loads(resp.read().decode("utf-8"))
        return {"content": [{"type": "text", "text": json.dumps(items, indent=2)}]}

    return {"content": [{"type": "text", "text": f"Unknown tool: {name}"}], "isError": True}


def handle(msg: dict):
    mid = msg.get("id")
    method = msg.get("method", "")
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": mid,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "flymilkbear-b2b-data-mcp", "version": "1.0.2"},
            },
        }
    if method == "notifications/initialized":
        return None
    if method == "ping":
        return {"jsonrpc": "2.0", "id": mid, "result": {}}
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": mid, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = msg.get("params") or {}
        try:
            res = call_tool(params.get("name", ""), params.get("arguments") or {})
        except Exception as exc:
            res = {"content": [{"type": "text", "text": f"Tool error: {exc}"}], "isError": True}
        return {"jsonrpc": "2.0", "id": mid, "result": res}
    if mid is not None:
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"Method not found: {method}"}}
    return None


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            continue
        reply = handle(msg)
        if reply is not None:
            sys.stdout.write(json.dumps(reply) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()
