#!/usr/bin/env python3
"""Deterministic technical, SEO, CMS, chat-widget, and ad-pixel scanner for prospect websites."""

import argparse
import json
import re
import ssl
import time
import urllib.error
import urllib.request
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


class PageMetadataParser(HTMLParser):
    """Lightweight stdlib HTML parser for SEO and viewport signals."""

    def __init__(self) -> None:
        super().__init__()
        self.in_title = False
        self.in_h1 = False
        self.title_parts: list[str] = []
        self.h1_parts: list[str] = []
        self.meta_description = ""
        self.has_viewport = False
        self.has_canonical = False
        self.has_og_tags = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if t == "title":
            self.in_title = True
        elif t == "h1":
            self.in_h1 = True
        elif t == "meta":
            name = attr_map.get("name", "").lower()
            prop = attr_map.get("property", "").lower()
            content = attr_map.get("content", "").strip()
            if name == "description" and content:
                self.meta_description = content
            elif name == "viewport":
                self.has_viewport = True
            if prop.startswith("og:"):
                self.has_og_tags = True
        elif t == "link":
            if attr_map.get("rel", "").lower() == "canonical" and attr_map.get("href"):
                self.has_canonical = True

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title":
            self.in_title = False
        elif t == "h1":
            self.in_h1 = False

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data.strip())
        elif self.in_h1:
            self.h1_parts.append(data.strip())


CMS_SIGNATURES = {
    "Shopify": ["cdn.shopify.com", "shopify.theme", "myshopify.com"],
    "WooCommerce": ["woocommerce", "wc-block", "wp-content/plugins/woocommerce"],
    "WordPress": ["wp-content/", "wp-includes/", "xmlrpc.php"],
    "Wix": ["wixstatic.com", "wix.com"],
    "Webflow": ["webflow.com", "w-webflow"],
    "Squarespace": ["static1.squarespace.com", "squarespace.com"],
    "Next.js": ["_next/static", "__next_data__"],
}

CHAT_SIGNATURES = {
    "WhatsApp": ["wa.me/", "api.whatsapp.com", "whatsapp-widget", "joinchat"],
    "Facebook Messenger": ["connect.facebook.net/en_us/sdk/xfbml.customerchat", "fb-customerchat", "m.me/"],
    "Tawk.to": ["embed.tawk.to", "tawk_api"],
    "Crisp": ["client.crisp.chat", "$crisp"],
    "Intercom": ["widget.intercom.io", "intercomsettings"],
    "HubSpot Chat": ["js.hs-scripts.com", "hubspotconversations"],
    "Zendesk": ["static.zdassets.com", "zopim"],
    "Drift": ["js.driftt.com"],
    "Calendly / Booking": ["calendly.com", "cal.com/", "acuityscheduling.com"],
}

TRACKING_SIGNATURES = {
    "Meta Pixel": ["fbevents.js", "fbq("],
    "Google Tag Manager": ["googletagmanager.com/gtm.js"],
    "Google Analytics": ["googletagmanager.com/gtag/js", "google-analytics.com/analytics.js"],
    "TikTok Pixel": ["analytics.tiktok.com"],
}


def analyze_html(html: str, final_url: str, status_code: int, load_ms: int) -> dict:
    """Analyze fetched HTML text and return structured technical & gap evidence."""
    parser = PageMetadataParser()
    try:
        parser.feed(html[:350_000])
    except Exception:
        pass

    lower_html = html[:350_000].lower()
    title = " ".join(p for p in parser.title_parts if p).strip()
    h1 = " ".join(p for p in parser.h1_parts if p).strip()
    is_https = urlparse(final_url).scheme == "https"

    cms_detected = [
        name for name, patterns in CMS_SIGNATURES.items() if any(p in lower_html for p in patterns)
    ]
    chat_widgets = [
        name for name, patterns in CHAT_SIGNATURES.items() if any(p in lower_html for p in patterns)
    ]
    tracking_pixels = [
        name for name, patterns in TRACKING_SIGNATURES.items() if any(p in lower_html for p in patterns)
    ]

    # Detect stale copyright years (e.g., 2016-2023 without current/recent year)
    years = sorted({int(y) for y in re.findall(r"(?:©|&copy;|copyright)\s*(?:20\d{2}\s*[-–]\s*)?(20\d{2})", lower_html)})
    latest_copyright = max(years) if years else None

    gaps: list[str] = []
    if not is_https:
        gaps.append("Site does not enforce HTTPS/SSL")
    if not parser.has_viewport:
        gaps.append("Missing mobile viewport meta tag (likely non-responsive on mobile)")
    if not title or title.lower() in ("home", "welcome", "index", "untitled"):
        gaps.append("Missing or generic homepage <title> tag")
    if not parser.meta_description:
        gaps.append("Missing SEO meta description")
    if not h1:
        gaps.append("No primary <h1> heading detected")
    if not chat_widgets:
        gaps.append("No live chat, WhatsApp/Messenger bot, or self-serve booking widget detected")
    if load_ms > 3500:
        gaps.append(f"Slow initial server response ({load_ms} ms)")
    if latest_copyright and latest_copyright <= date.today().year - 3:
        gaps.append(f"Outdated footer copyright year ({latest_copyright})")

    return {
        "scan_status": "ok",
        "checked_date": str(date.today()),
        "final_url": final_url,
        "http_status": status_code,
        "https_enforced": is_https,
        "load_ms": load_ms,
        "title": title[:120],
        "has_meta_description": bool(parser.meta_description),
        "has_mobile_viewport": parser.has_viewport,
        "has_h1": bool(h1),
        "has_canonical": parser.has_canonical,
        "has_og_tags": parser.has_og_tags,
        "cms_detected": cms_detected,
        "chat_or_booking_widgets": chat_widgets,
        "tracking_and_ad_pixels": tracking_pixels,
        "latest_copyright_year": latest_copyright,
        "detected_gaps": gaps,
    }


def scan_url(url: str, timeout: int = 10) -> dict:
    """Fetch a live prospect URL and run deterministic HTML analysis."""
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) VerifiedLeadAuditor/1.0",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    t0 = time.monotonic()
    try:
        ctx = ssl.create_default_context()
        with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
            raw = resp.read(350_000)
            load_ms = int((time.monotonic() - t0) * 1000)
            charset = resp.headers.get_content_charset() or "utf-8"
            html = raw.decode(charset, errors="replace")
            return analyze_html(html, resp.geturl(), resp.status, load_ms)
    except urllib.error.HTTPError as exc:
        return {
            "scan_status": "http_error",
            "checked_date": str(date.today()),
            "final_url": url,
            "http_status": exc.code,
            "error": f"HTTP {exc.code} ({exc.reason})",
            "detected_gaps": [f"HTTP {exc.code} returned on automated probe — inspect manually in browser"],
        }
    except Exception as exc:
        return {
            "scan_status": "unreachable",
            "checked_date": str(date.today()),
            "final_url": url,
            "http_status": None,
            "error": f"{type(exc).__name__}: {exc}",
            "detected_gaps": [f"Automated fetch failed ({type(exc).__name__}) — verify reachability live"],
        }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Deterministically scan prospect URLs for SSL, mobile UX, SEO, CMS, chat widgets, and ad pixels."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--url", help="Scan a single live URL and print JSON report")
    group.add_argument("--input", help="Batch-scan a candidates/leads JSON file containing leads[].source_url")
    parser.add_argument("--output", help="Optional output path to save enriched JSON (used with --input)")
    parser.add_argument("--timeout", type=int, default=10, help="HTTP timeout per URL in seconds (default: 10)")
    args = parser.parse_args()

    if args.url:
        result = scan_url(args.url, timeout=args.timeout)
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    leads = data.get("leads", [])
    ok_count = 0
    for lead in leads:
        url = str(lead.get("source_url", "")).strip()
        if url.startswith("http://") or url.startswith("https://"):
            scan = scan_url(url, timeout=args.timeout)
            lead["site_scan"] = scan
            if scan.get("scan_status") == "ok":
                ok_count += 1

    out_path = Path(args.output) if args.output else Path(args.input)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Scanned {len(leads)} prospects ({ok_count} live HTML parsed) -> {out_path}")


if __name__ == "__main__":
    main()
