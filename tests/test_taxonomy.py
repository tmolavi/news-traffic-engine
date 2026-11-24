import pytest
from engine.taxonomy.tag_architect import NewsTagSanitizer, TagTaxonomyPolicy, TagHubMetadata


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
