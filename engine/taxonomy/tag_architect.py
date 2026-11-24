"""
Newsroom Entity Taxonomy & Tag Architecture Module.
Implements Google Search Central standards for News Entity Hubs, Thin Directory Prevention,
Rule of 3+ (Minimum Viable Corpus), Synonym Merging (Aliasing), and 301/410 Clean Routing.
"""

from typing import Dict, Any, List, Optional
import re
import datetime


class NewsTagSanitizer:
    """
    Sanitizes news tags to prevent search crawl waste, thin content, and stopword spam.
    """

    DEFAULT_BANNED_WORDS = {
        "خواهد", "است", "شد", "شدن", "شده", "بود", "بودن", "این", "آن",
        "با", "در", "برای", "تا", "که", "یک", "از", "دوباره", "افزایش", "کاهش",
        "کار", "علم", "رهن", "پول", "خبر", "اخبار", "جزئیات", "اعلام شد",
        "دارد", "دارند", "می شود", "می‌شود", "می کند", "می‌کند", "کرد", "کرده",
        "ویژه", "جدید", "امروز", "دیروز", "فردا", "ساعت", "روز", "ماه", "سال",
        "همه", "هیچ", "هر", "چند", "باید", "نباید", "شاید", "اما", "اگر",
        "یا", "هم", "نیز", "چون", "پس", "پیش", "پس از", "قبل از", "بعد از",
        "به", "بی", "روی", "زیر", "بین", "میان", "درباره", "در خصوص", "پیرامون",
    }

    def __init__(self, brand_names: Optional[List[str]] = None, custom_banned: Optional[List[str]] = None):
        self.brand_names = set(brand_names or [
            "ایونا", "ایونا نیوز", "نگاه ایرانیان", "نگاه ایرانیان نیوز",
            "نگاه ایرانیان نیوز (ایونا)", "ivna", "ivnanews"
        ])
        self.banned_words = self.DEFAULT_BANNED_WORDS.union(set(custom_banned or []))

    def normalize(self, text: str) -> str:
        """Normalize Persian invisible characters, spaces, and punctuation."""
        t = str(text or "").strip().lower()
        t = re.sub(r'[\u200c\u200e\u200f\-_]', ' ', t)
        t = re.sub(r'\s+', ' ', t).strip()
        return t

    def is_brand(self, tag_name: str) -> bool:
        """Check if tag represents the site's own brand name (must link to / instead)."""
        norm = self.normalize(tag_name)
        for b in self.brand_names:
            if norm == self.normalize(b):
                return True
        return False

    def is_valid_entity_tag(self, tag_name: str) -> bool:
        """
        Validate whether a tag is a genuine search-worthy named entity.
        Rejects stopwords, generic verbs, single syllables, numbers, and brand names.
        """
        raw = str(tag_name or "").strip()
        if not raw:
            return False

        norm = self.normalize(raw)

        # 1. Reject length < 3
        if len(norm) < 3:
            return False

        # 2. Reject pure numbers / years (e.g. 1405, 2028)
        if re.match(r'^[0-9۰-۹\s\-_]+$', norm):
            return False

        # 3. Reject pure calendar dates (e.g. "سه شنبه ۳ آذر", "۳ آذر", "دوشنبه ۱۴ آبان")
        date_pattern = r'^(?:روز\s+)?(?:شنبه|یکشنبه|دوشنبه|سه\s*شنبه|چهارشنبه|پنجشنبه|جمعه)?\s*[0-9۰-۹\s\-_]*(?:فروردین|اردیبهشت|خرداد|تیر|مرداد|شهریور|مهر|آبان|آذر|دی|بهمن|اسفند)\s*[0-9۰-۹\s\-_]*$'
        if re.match(date_pattern, norm):
            return False

        # 4. Reject Brand Names
        if self.is_brand(raw):
            return False

        # 4. Reject exact stopwords / generic verbs
        if norm in self.banned_words:
            return False

        # 5. Reject single-word generic terms that lack search context
        words = norm.split(' ')
        if len(words) == 1 and len(norm) <= 4:
            if norm in {"کار", "علم", "رهن", "پول", "خبر"}:
                return False

        return True

    def filter_tags(self, tags: List[str]) -> List[str]:
        """Filter a list of incoming tags, discarding invalid ones."""
        return [t.strip() for t in tags if self.is_valid_entity_tag(t)]


class TagTaxonomyPolicy:
    """
    Defines architectural lifecycle policies for tags: indexing thresholds,
    synonym aliasing, and 301/410 status code routing.
    """

    MIN_ARTICLES_FOR_INDEX = 3  # Rule of 3+: Minimum viable corpus

    @staticmethod
    def get_index_directive(article_count: int) -> str:
        """
        Determine robots meta directive according to Google Thin Directory guidelines.
        Tags with < 3 articles must NOT pollute search index (noindex, follow).
        """
        if article_count >= TagTaxonomyPolicy.MIN_ARTICLES_FOR_INDEX:
            return "index, follow"
        return "noindex, follow"

    @staticmethod
    def resolve_routing_strategy(tag_slug: str, is_brand: bool, is_synonym_alias: bool, is_deleted_stopword: bool, target_master_slug: Optional[str] = None) -> Dict[str, Any]:
        """
        Decide HTTP status code and destination for a tag URL.
        - Brand tags: 301 redirect to Homepage (/)
        - Merged synonyms: 301 redirect to Master Entity Tag
        - Dead/junk stopword tags: 410 Gone (signals Google to drop cleanly)
        - Normal active tags: 200 OK
        """
        if is_brand:
            return {
                "status_code": 301,
                "destination": "/",
                "reason": "Brand name canonicalized to root homepage"
            }
        if is_synonym_alias and target_master_slug:
            return {
                "status_code": 301,
                "destination": f"/news/tag/{target_master_slug}",
                "reason": "Synonym merged into master entity hub"
            }
        if is_deleted_stopword:
            return {
                "status_code": 410,
                "destination": None,
                "reason": "Junk/stopword tag permanently removed (410 Gone)"
            }
        return {
            "status_code": 200,
            "destination": None,
            "reason": "Active topic hub"
        }


class TagHubMetadata:
    """
    Generates dynamic date-aware metadata and schema markup for news topic hubs.
    """

    @staticmethod
    def build_dynamic_meta(tag_name: str, site_name: str = "پایگاه خبری", date_str: Optional[str] = None) -> Dict[str, str]:
        """
        Generate dynamic meta title and description with temporal cues for Google News freshness.
        """
        current_date = date_str or datetime.datetime.now().strftime("%Y/%m/%d")
        title = f"آخرین اخبار و رویدادهای {tag_name} امروز {current_date} | {site_name}"
        desc = (
            f"تازه‌ترین اخبار، تحلیل‌ها و گزارش‌های اختصاصی پیرامون {tag_name} تا تاریخ {current_date}. "
            f"پوشش زنده تحولات، مصاحبه‌ها و رویدادها در {site_name}."
        )
        return {
            "title": title,
            "description": desc,
            "robots": "index, follow",
        }

    @staticmethod
    def build_collection_schema(tag_name: str, tag_url: str, site_url: str, articles: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Generate JSON-LD Schema graph combining CollectionPage, ItemList, and BreadcrumbList.
        """
        item_elements = []
        for idx, art in enumerate(articles[:10], start=1):
            item_elements.append({
                "@type": "ListItem",
                "position": idx,
                "url": art.get("url", ""),
                "name": art.get("title", ""),
            })

        return {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "CollectionPage",
                    "@id": f"{tag_url}#webpage",
                    "url": tag_url,
                    "name": f"آخرین اخبار {tag_name}",
                    "inLanguage": "fa-IR",
                    "isPartOf": {"@type": "WebSite", "@id": f"{site_url}#website"},
                },
                {
                    "@type": "ItemList",
                    "itemListElement": item_elements,
                },
                {
                    "@type": "BreadcrumbList",
                    "itemListElement": [
                        {"@type": "ListItem", "position": 1, "name": "صفحه اصلی", "item": site_url},
                        {"@type": "ListItem", "position": 2, "name": "برچسب‌ها", "item": f"{site_url}/tags"},
                        {"@type": "ListItem", "position": 3, "name": tag_name, "item": tag_url},
                    ]
                }
            ]
        }
