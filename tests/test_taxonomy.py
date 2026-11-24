import pytest
from engine.taxonomy.tag_architect import NewsTagSanitizer, TagTaxonomyPolicy, TagHubMetadata
from engine.taxonomy.hygiene import DatabaseHygieneAuditor


class TestTagTaxonomy:
    def test_stopword_rejection(self):
        sanitizer = NewsTagSanitizer()
        assert sanitizer.is_valid_entity_tag("خواهد") is False
        assert sanitizer.is_valid_entity_tag("برای") is False
        assert sanitizer.is_valid_entity_tag("دوباره") is False
        assert sanitizer.is_valid_entity_tag("افزایش") is False
        assert sanitizer.is_valid_entity_tag("کار") is False
        assert sanitizer.is_valid_entity_tag("۱۴۰۵") is False

    def test_calendar_date_rejection(self):
        sanitizer = NewsTagSanitizer()
        assert sanitizer.is_valid_entity_tag("سه شنبه ۳ آذر") is False
        assert sanitizer.is_valid_entity_tag("۳ آذر") is False
        assert sanitizer.is_valid_entity_tag("دوشنبه ۱۴ آبان") is False
        assert sanitizer.is_valid_entity_tag("روز شنبه ۲۵ اسفند") is False
        # Genuine entities with date words or media aggregators must remain valid
        assert sanitizer.is_valid_entity_tag("تعطیلی شنبه") is True
        assert sanitizer.is_valid_entity_tag("قطره") is True
        assert sanitizer.is_valid_entity_tag("اخبار قطره") is True

    def test_brand_name_rejection(self):
        sanitizer = NewsTagSanitizer(brand_names=["ایونا نیوز", "نگاه ایرانیان نیوز"])
        assert sanitizer.is_brand("ایونا نیوز") is True
        assert sanitizer.is_brand("نگاه ایرانیان نیوز") is True
        assert sanitizer.is_valid_entity_tag("ایونا نیوز") is False

    def test_valid_entity_tags(self):
        sanitizer = NewsTagSanitizer()
        assert sanitizer.is_valid_entity_tag("حقوق معلمان") is True
        assert sanitizer.is_valid_entity_tag("ترمیم حقوق فرهنگیان") is True
        assert sanitizer.is_valid_entity_tag("بانک مرکزی") is True

    def test_rule_of_three_threshold(self):
        assert TagTaxonomyPolicy.get_index_directive(1) == "noindex, follow"
        assert TagTaxonomyPolicy.get_index_directive(2) == "noindex, follow"
        assert TagTaxonomyPolicy.get_index_directive(3) == "index, follow"
        assert TagTaxonomyPolicy.get_index_directive(15) == "index, follow"

    def test_routing_strategy(self):
        brand_route = TagTaxonomyPolicy.resolve_routing_strategy("ivnanews", is_brand=True, is_synonym_alias=False, is_deleted_stopword=False)
        assert brand_route["status_code"] == 301
        assert brand_route["destination"] == "/"

        alias_route = TagTaxonomyPolicy.resolve_routing_strategy("ortho-cost", is_brand=False, is_synonym_alias=True, is_deleted_stopword=False, target_master_slug="ortho-price")
        assert alias_route["status_code"] == 301
        assert alias_route["destination"] == "/news/tag/ortho-price"

        dead_route = TagTaxonomyPolicy.resolve_routing_strategy("khahad", is_brand=False, is_synonym_alias=False, is_deleted_stopword=True)
        assert dead_route["status_code"] == 410

    def test_dynamic_meta(self):
        meta = TagHubMetadata.build_dynamic_meta("حقوق معلمان", "ایونا نیوز", "1405/08/24")
        assert "حقوق معلمان" in meta["title"]
        assert "1405/08/24" in meta["title"]

    def test_database_hygiene_clean_title(self):
        auditor = DatabaseHygieneAuditor()
        raw = "بازگشت بیرانوند به پرسپولیس چقدر جدی است؟؛ فهرست کامل و ساعت کاری شعب اعلام شد"
        clean = auditor.clean_title(raw)
        assert clean == "بازگشت بیرانوند به پرسپولیس چقدر جدی است؟"
        assert "ساعت کاری" not in clean

    def test_database_hygiene_lead_synthesis(self):
        auditor = DatabaseHygieneAuditor()
        html = "<p>به گزارش خبرنگار ما، پرونده خانه وحشت وارد فاز تازه ای شده است و مراجع قضایی در حال بررسی مدارک هستند.</p>"
        lead = auditor.synthesize_lead(html)
        assert "پرونده خانه وحشت" in lead
        assert "<p>" not in lead

    def test_safe_autolink_budget_and_filtering(self):
        auditor = DatabaseHygieneAuditor()
        content = "<p>تحقیقات درباره حقوق معلمان و وضعیت چهار متهم پرونده ادامه دارد.</p>"
        entities = [
            {"name": "حقوق معلمان", "url": "/tag/teachers-salary"},
            {"name": "چهار", "url": "/tag/four"}, # Banned word
            {"name": "تحقیقات", "url": "/tag/investigation"}, # Banned word
        ]
        result = auditor.safe_autolink(content, entities, max_links=2)
        assert '<a href="/tag/teachers-salary"' in result
        assert '<a href="/tag/four"' not in result
        assert '<a href="/tag/investigation"' not in result

    def test_pruned_tag_status_code(self):
        assert DatabaseHygieneAuditor.get_http_status_for_pruned_tag(is_brand=True, is_synonym=False, is_junk_or_zombie=False) == 301
        assert DatabaseHygieneAuditor.get_http_status_for_pruned_tag(is_brand=False, is_synonym=True, is_junk_or_zombie=False) == 301
        assert DatabaseHygieneAuditor.get_http_status_for_pruned_tag(is_brand=False, is_synonym=False, is_junk_or_zombie=True) == 410
