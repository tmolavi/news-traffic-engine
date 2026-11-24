"""
Newsroom Entity Taxonomy & Tag Architecture Module.
Implements Google-compliant entity hubs, stopword sanitization, Rule of 3+, and synonym aliasing.
"""

from .tag_architect import NewsTagSanitizer, TagTaxonomyPolicy, TagHubMetadata

__all__ = ["NewsTagSanitizer", "TagTaxonomyPolicy", "TagHubMetadata"]
