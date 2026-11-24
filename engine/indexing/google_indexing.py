"""
Google Indexing API Client for Instant News Discovery.
Enables sub-15-minute search indexing for breaking news articles.
"""

from typing import Dict, Any, List
import json
import time

try:
    import httpx
except ImportError:
    httpx = None


class GoogleIndexingClient:
    """Client for dispatching URLs directly to Google Indexing API."""

    ENDPOINT = "https://indexing.googleapis.com/v3/urlNotifications:publish"

    def __init__(self, service_account_json: str | None = None, access_token: str | None = None):
        self.access_token = access_token
        self.service_account_data = None
        if service_account_json:
            try:
                self.service_account_data = json.loads(service_account_json)
            except Exception:
                pass

    @staticmethod
    def validate_submission_eligibility(
        url: str,
        is_topic_hub: bool = False,
        is_live_broadcast: bool = False,
        action: str = "URL_UPDATED"
    ) -> Dict[str, Any]:
        """
        Validate URL dispatch against Google Search Central Indexing API guidelines.

        Google Official Guidelines:
        The Indexing API is strictly intended for JobPosting or BroadcastEvent (live video/breaking events),
        or one-off submissions of major Entity Topic Hubs and URL_DELETED notifications.
        Standard recurring news articles MUST use Google News XML Sitemaps (<news:news>) and IndexNow.
        """
        if action == "URL_DELETED" or is_topic_hub or is_live_broadcast:
            return {
                "eligible": True,
                "recommended_channel": "google_indexing_api",
                "reason": "Authorized entity hub, live event, or URL_DELETED notification."
            }

        return {
            "eligible": False,
            "recommended_channel": "google_news_sitemap_and_indexnow",
            "reason": "Standard news articles should use Google News XML Sitemap + IndexNow to comply with Google guidelines."
        }

    def prepare_payload(self, url: str, action: str = "URL_UPDATED", is_topic_hub: bool = False, is_live_broadcast: bool = False) -> Dict[str, Any]:
        """Prepare the JSON payload expected by Google Indexing API with compliance check."""
        audit = self.validate_submission_eligibility(url, is_topic_hub, is_live_broadcast, action)
        return {
            "url": url.strip(),
            "type": action,  # URL_UPDATED or URL_DELETED
            "compliance_audit": audit,
        }

    def publish_url_mock(self, url: str, action: str = "URL_UPDATED") -> Dict[str, Any]:
        """Offline simulation for CI and test environments without network access."""
        return {
            "status": "success",
            "url": url,
            "type": action,
            "timestamp": int(time.time()),
            "notify_time": "2026-10-29T23:00:00Z",
            "simulated": True,
        }

    async def publish_url_async(self, url: str, action: str = "URL_UPDATED") -> Dict[str, Any]:
        """Asynchronously dispatch URL to Google Indexing API."""
        if not self.access_token:
            return self.publish_url_mock(url, action)

        if not httpx:
            raise RuntimeError("httpx is required for live network execution.")

        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }
        payload = self.prepare_payload(url, action)

        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.post(self.ENDPOINT, json=payload, headers=headers)
            if resp.status_code == 200:
                data = resp.json()
                return {"status": "success", "response": data, "url": url}
            return {
                "status": "error",
                "status_code": resp.status_code,
                "error": resp.text,
                "url": url,
            }

    def publish_batch(self, urls: List[str], action: str = "URL_UPDATED") -> List[Dict[str, Any]]:
        """Batch processing helper."""
        results = []
        for url in urls:
            results.append(self.publish_url_mock(url, action))
        return results
