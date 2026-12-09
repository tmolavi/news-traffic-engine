# News Traffic Engine

**[English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)**

**Xəbər portalları üçün trafik, Google News indeksləməsi, Generative Engine Optimization (GEO) və Google Discover artımı üzrə avtonom AI agent çərçivəsi.**

---

## Layihə İcmalı və İmkanlar

**`news-traffic-engine`** xəbər redaksiyalarının axtarış və süni intellekt yönləndirmə trafikini bərpa etmək üçün nəzərdə tutulmuşdur:
- **Google News & Discover Optimizasiyası:** NewsArticle JSON-LD, XML News Sitemap və başlıq/E-E-A-T yoxlamaları.
- **GEO & AI Axtarış Hazırlığı:** Mənbə istinadları, fakt sıxlığı və sitatlaşdırıla bilən struktur bloklar.
- **RSS / Xəbər Monitorinqi:** Çoxmənbəli RSS və GDELT axınları ilə aktual mövzuların izlənməsi.

---

## Quraşdırma və Test

```bash
git clone https://github.com/tmolavi/news-traffic-engine.git
cd news-traffic-engine
pip install -e ".[dev]"
pytest
```

---

## Süni İntellekt Modelləri, API-lər və İnteqrasiyalar

Xəbər axtarışı (GDELT, RSS), SEO/GEO analizi və məzmun zənginləşdirməsi üçün provayderdən asılı olmayan adapterlər (OpenAI, Gemini, Anthropic, Groq, DeepSeek, lokal Ollama) dəstəklənir. Bütün tövsiyələr və `.env` şablonları üçün [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) sənədinə baxın. [MIT Lisenziyası](LICENSE).

---

## Əlaqəli Tədqiqatlar və Məqalələr (Molavi.pro)

- **[Xəbər Saytlarının Trafiki Niyə Düşdü və Süni İntellektlə Onu Necə Bərpa Etmək Olar?](https://molavi.pro/az/notes/news-traffic-engine-newsroom-growth)** — Xəbər portallarında AI dövründə trafik artımı və GEO strategiyası.
- **[Xəbər Mərkəzi Avtomatlaşdırma Sistemi: Memarlıq, CMS və ROI](https://molavi.pro/az/notes/newsroom-automation-system)** — Redaksiya avtomatlaşdırması və CMS inteqrasiyası.
