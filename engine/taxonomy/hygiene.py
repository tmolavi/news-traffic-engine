"""
Database SEO Hygiene & Content Pruning Engine.
Universal architecture for cleaning tags, eliminating hallucinations, synthesizing leads,
and enforcing strict internal autolinking budgets across all CMS types.
"""

import re
from typing import Dict, List, Any, Optional, Set
from .tag_architect import NewsTagSanitizer


class DatabaseHygieneAuditor:
    """
    Auditor and surgery toolkit for CMS databases (WordPress, Laravel, Django, Custom).
    Prevents database bloat, fixes corrupted titles, and reclaims Google Crawl Budget.
    """

    DEFAULT_BANNED_SUFFIXES = [
        "؛ فهرست کامل و ساعت کاری شعب اعلام شد",
        "; فهرست کامل و ساعت کاری شعب اعلام شد",
        "؛ جزئیات نرخ‌ها اعلام شد + جدول",
        "; جزئیات نرخ‌ها اعلام شد + جدول",
        "؛ ابعاد ماجرا و جزئیات تکمیلی",
        "; ابعاد ماجرا و جزئیات تکمیلی",
        "؛ آخرین وضعیت تحقیقات انتظامی و قضایی",
        "; آخرین وضعیت تحقیقات انتظامی و قضایی",
        "؛ آخرین جزئیات و واکنش‌ها",
        "; آخرین جزئیات و واکنش‌ها",
        "؛ طالع متولدین اعلام شد",
        "; طالع متولدین اعلام شد",
    ]

    BANNED_AUTOLINK_WORDS: Set[str] = {
        "چهار", "ساله", "دقت", "تحریریه", "خواهر", "قطعی", "مجازات", "محکوم", "بازی", "فیلم",
        "ایران", "ایرانیان", "کار", "علم", "رهن", "پول", "خبر", "اخبار", "امروز", "فردا",
        "دیروز", "ساعت", "روز", "ماه", "سال", "قربانیان", "شهادت", "اعدام", "قصاص", "حبس",
        "تحقیقات", "تحقیق", "وضعیت", "انتظامی", "قضایی", "ابعاد", "تکمیلی", "روایت", "میدانی",
        "دو", "سه", "پنج", "شش", "هفت", "هشت", "نه", "ده", "اول", "دوم", "سوم"
    }

    def __init__(self, sanitizer: Optional[NewsTagSanitizer] = None):
        self.sanitizer = sanitizer or NewsTagSanitizer()

    def clean_title(self, title: str, custom_suffixes: Optional[List[str]] = None) -> str:
        """
        Strip repetitive canned AI hallucinations and suffixes from title.
        """
        clean = str(title or "").strip()
        suffixes = (custom_suffixes or []) + self.DEFAULT_BANNED_SUFFIXES

        for s in suffixes:
            clean = clean.replace(s, "")

        clean = re.sub(r'\s+', ' ', clean).strip()
        clean = clean.rstrip("؛; ")
        return clean

    def synthesize_lead(self, content_html: str, existing_lead: Optional[str] = None, max_length: int = 240) -> str:
        """
        Synthesize a clean direct-answer lead (excerpt) if missing or empty.
        Strips HTML tags, menu boilerplates, and emojis.
        """
        if existing_lead and len(existing_lead.strip()) >= 30:
            return existing_lead.strip()

        # Clean HTML tags and boilerplate
        text = re.sub(r'<[^>]+>', ' ', content_html or "")
        text = re.sub(r'[\U00010000-\U0010ffff]|[\u2600-\u27ff]', ' ', text)
        text = re.sub(r'\b(بازی|زبان|پادکست|فیلم|ابزار|قیمت|آب\s*و\s*هوا)\b', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        text = text.replace('&nbsp;', ' ').replace('&zwnj;', ' ')

        if len(text) > 30:
            lead = text[:max_length].rsplit(' ', 1)[0]
            return lead.strip()

        return ""

    def safe_autolink(
        self,
        html_content: str,
        entities: List[Dict[str, str]],
        max_links: int = 4
    ) -> str:
        """
        Token-safe internal autolinking:
        - Never replaces inside existing <a> tags or HTML attributes.
        - Respects strict link budget (default max 4 links per article).
        - Skips generic words, numbers, and stopwords.
        - Replaces only the first occurrence of each entity.
        """
        if not html_content or not entities:
            return html_content

        tokens = re.split(r'(<[^>]+>)', html_content)
        total_links = 0

        for ent in entities:
            if total_links >= max_links:
                break

            name = ent.get("name", "").strip()
            url = ent.get("url", "").strip()

            if not name or not url or len(name) < 4:
                continue

            norm = self.sanitizer.normalize(name)
            if norm in self.BANNED_AUTOLINK_WORDS or not self.sanitizer.is_valid_entity_tag(name):
                continue

            escaped_name = re.escape(name)
            pattern = re.compile(rf'(?<![\w\u0600-\u06FF]){escaped_name}(?![\w\u0600-\u06FF])')

            new_tokens = []
            in_anchor = False
            replaced = False

            for token in tokens:
                if token.startswith("<"):
                    if re.match(r'^<a\b', token, re.I):
                        in_anchor = True
                    elif re.match(r'^</a\s*>', token, re.I):
                        in_anchor = False
                    new_tokens.append(token)
                else:
                    if not in_anchor and not replaced and total_links < max_links:
                        new_text, count = pattern.subn(f'<a href="{url}" class="news-tag">{name}</a>', token, count=1)
                        if count > 0:
                            replaced = True
                            total_links += 1
                        new_tokens.append(new_text)
                    else:
                        new_tokens.append(token)

            tokens = new_tokens

        return "".join(tokens)

    @staticmethod
    def get_http_status_for_pruned_tag(is_brand: bool, is_synonym: bool, is_junk_or_zombie: bool) -> int:
        """
        Status Code Governance:
        - 301 for Brands (redirect to /) and Synonyms (redirect to Master Tag).
        - 410 for Junk/Zombie/Calendar date tags (explicit permanent removal for Googlebot).
        """
        if is_brand or is_synonym:
            return 301
        if is_junk_or_zombie:
            return 410
        return 404
