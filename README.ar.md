<div align="center">

![News Traffic Engine Banner](assets/news-traffic-engine-banner.svg)

# ⚡ محرك حركة المرور الإخبارية (News Traffic Engine)

**[English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)**
### إطار عمل وكلاء الذكاء الاصطناعي لأتمتة حركة المرور الإخبارية، الفهرسة الفورية في Google News، وتحسين محركات التوليد (GEO) والظهور في Google Discover

[![CI](https://github.com/tmolavi/news-traffic-engine/actions/workflows/ci.yml/badge.svg)](https://github.com/tmolavi/news-traffic-engine/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)](https://www.python.org/)
[![GEO Ready](https://img.shields.io/badge/GEO-ChatGPT%20%7C%20Perplexity%20%7C%20AI%20Overviews-brightgreen)](https://github.com/tmolavi/news-traffic-engine)
[![Agent Ready](https://img.shields.io/badge/Agents-Hermes%20%7C%20Claude%20%7C%20Antigravity%20%7C%20Cursor%20%7C%20Codex-purple)](AGENTS.md)

> **اللغات:** [English](README.md) · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Türkçe](README.tr.md) · [Español](README.es.md)

</div>

---

## 📌 نبذة عامة عن المشروع

في عصر الذكاء الاصطناعي، لم تعد استراتيجيات تحسين محركات البحث (SEO) التقليدية كافية لغرف الأخبار والمواقع الصحفية. أصبحت المنصات الإجابة الذكية مثل **ChatGPT Search** و **Perplexity AI** و **Google AI Overviews** وخدمة **Google Discover** هي المصدر الأول لجلب ملايين الزيارات التلقائية.

مشروع **News Traffic Engine (NTE)** هو نظام برمجي مفتوح المصدر تم تصميمه بواسطة **[تقي مولوي (Taghi Molavi)](https://molavi.pro/ar)** (مؤسس أدوات [GEO-Scope](https://github.com/tmolavi/geo-scope) و [SAGE](https://github.com/tmolavi/sage-audit)) بالتعاون الاستراتيجي مع **[وكالة إنتن للتسويق الرقمي (Inten Digital Marketing Agency)](https://inten.asia/en)** الرائدة في التحول الرقمي السحابي والبنية التحتية للمواقع الضخمة في آسيا.

---

## 📊 جدول المقارنة الفنية مع الأدوات المنافسة (Benchmark)

| الميزة والمعيار الفني | News Traffic Engine (NTE) | google-indexing-script | newspaper4k | Postiz | إضافات Yoast / RankMath | claude-seo |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **الفهرسة الفورية في Google (<15 دقيقة)** | ✅ أصلي ومدمج | ✅ محلي | ❌ غير متوفر | ❌ غير متوفر | ⚠️ محدود | ❌ غير متوفر |
| **بروتوكول IndexNow (Bing, Yandex)** | ✅ مدعوم أصلياً | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ⚠️ بسيط | ❌ غير متوفر |
| **تدقيق قابلية الاقتباس (GEO)** | ✅ درجة من 100 | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ⚠️ نصوص فقط |
| **إنشاء ملف `/llms.txt` تلقائياً** | ✅ قياسي ومنظم | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ⚠️ عام |
| **مخطط NewsArticle و LiveBlog الكامل** | ✅ رسم بياني + sameAs | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ✅ أساسي | ⚠️ ثابت |
| **التدقيق الفني لـ Google Discover** | ✅ المقاسات + السرعة | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر |
| **التوزيع الآلي عبر منصة n8n** | ✅ مسار عمل جاهز | ❌ غير متوفر | ❌ غير متوفر | ⚠️ واجهة يدوية | ❌ غير متوفر | ❌ غير متوفر |
| **إشعارات الويب الفورية (Web Push)** | ✅ VAPID متكامل | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر |
| **التوافق مع وكلاء الذكاء الاصطناعي** | ✅ مواصفات متعددة | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ❌ غير متوفر | ⚠️ كلود فقط |

---

## 🤖 التكامل مع وكلاء الذكاء الاصطناعي (AI Coding Agents)

تم بناء محرك حركة المرور الإخبارية ليعمل تحت إشراف الوكلاء الأذكياء مباشرة:
* **[Hermes Agent](HERMES.md):** استقبال تنبيهات النشر، وإعادة صياغة العناوين وتوزيعها فورياً.
* **[Claude Code & Claude AI](CLAUDE.md):** تدقيق الأكواد وضمان الجودة واختبارات الأداء.
* **[Google Antigravity & Gemini](AGENTS.md):** تكامل أصلي مع بيئة وأدوات Antigravity.
* **[Cursor](.cursorrules):** الالتزام بقواعد الفقرات النموذجية والسرعة أثناء كتابة قوالب الأخبار.
* **[OpenAI Codex و Kimi Code](AGENTS.md):** تنفيذ التعليمات البرمجية والأتمتة الشاملة.

---

## ❓ الأسئلة الشائعة (FAQ) حول نمو المواقع الإخبارية

### س1: كيف تنجح Google Indexing API في تقليص زمن الفهرسة إلى أقل من 15 دقيقة؟
تتجاوز واجهة Google Indexing API طوابير الزحف التقليدية وتوجه برامج الزحف لزيارة الرابط ذي الأولوية القصوى خلال 5 إلى 15 دقيقة، مما يتيح للأخبار العاجلة التأهل الفوري لقسم **أهم الأخبار (Top Stories)**.

### س2: ما هو تحسين محركات التوليد (GEO) ولماذا هو مصيري للمواقع الإخبارية؟
تحسين محركات التوليد (GEO) هو هندسة المحتوى الإخباري ليتم اقتباسه بواسطة نماذج الذكاء الاصطناعي (مثل ChatGPT Search و Perplexity). تظهر الأبحاث أن 92% من الاقتباسات تُمنح للمحتوى المقسم لفقرات بين 130 و 175 كلمة مع الإجابة المباشرة في أول 45 كلمة من المقدمة.

### س3: ما هي الشروط الإلزامية لدخول الخبر في خدمة Google Discover؟
يشترط Google Discover ثلاثة معايير تقنية إلزامية: 1. وسم `<meta name="robots" content="max-image-preview:large">`. 2. صورة بارزة بعرض لا يقل عن 1200 بكسل بنسبة 16:9. 3. سرعة تحميل LCP على الهاتف أقل من 1.5 ثانية واستقرار بصري CLS أقل من 0.05.

### س4: كيف تسهم أتمتة النشر على الشبكات وقنوات المراسلة في تضاعف الزيارات؟
تحدث أكثر من 60% من تفاعلات الأخبار العاجلة في أول ساعتين من نشرها. يوفر النشر الآلي عبر n8n دفقات فورية من القراء تعطي محركات البحث إشارات قوية بسرعة انتشار الخبر ورواجه.

### س5: ما الدور الذي يلعبه ملف `/llms.txt` في ظهور الخبر لدى الذكاء الاصطناعي؟
يقدم هذا الملف ملخصاً نصياً خفيفاً خالياً من أكواد التنسيق الثقيلة، مما يسهل على نماذج اللغة قراءة التحليلات والأخبار وتخزينها في قواعد RAG بأقل استهلاك للتوكنات.

### س6: هل يتكامل هذا المحرك مع منصات إدارة المحتوى مثل WordPress و Laravel؟
نعم؛ عبر خطافات الويب (Webhooks) ومسار العمل n8n، يمكن لأي نظام إخباري تشغيل تدقيق GEO وبناء المخططات والفهرسة التلقائية بمجرد الضغط على زر النشر.

---

## 🚀 التثبيت والاستخدام السريع

```bash
git clone https://github.com/tmolavi/news-traffic-engine.git
cd news-traffic-engine
pip install -e .
```

### فحص قابلية اقتباس الخبر في محركات الذكاء الاصطناعي:
```bash
news-traffic audit-geo \
  --headline "اتفاقية تاريخية في قمة الطاقة العالمية" \
  --lead "فيينا، 29 أكتوبر — توصل وزراء الطاقة في قمة فيينا يوم الخميس إلى اتفاق شامل لإدارة الإنتاج بما يحد من تقلبات الأسعار بنسبة 20 بالمائة." \
  --body "استمرت الجلسات المغلقة لأكثر من ست ساعات متواصلة..."
```

---

## 👥 المطورون والشركاء

* **المهندس المعماري الرئيسي:** **[تقي مولوي (Taghi Molavi)](https://molavi.pro/ar)** — باحث ومهندس نظم الذكاء الاصطناعي، ومؤلف إطاري العمل العالمي GEO-Scope و SAGE.
  * الموقع الرسمي: [https://molavi.pro/ar](https://molavi.pro/ar)
  * البريد الإلكتروني: `contact@molavi.pro`

* **الشريك التقني المؤسسي:** **[وكالة إنتن للتسويق الرقمي (Inten Digital Marketing Agency)](https://inten.asia/en)** — الشركة الرائدة في التحول الرقمي وأتمتة الذكاء الاصطناعي والبنية التحتية للمواقع ذات الحركة الكثيفة في آسيا.
  * الموقع الرسمي: [https://inten.asia/en](https://inten.asia/en)

---

## 📄 الترخيص (License)

هذا المشروع منشور تحت رخصة **MIT** المفتوحة. طالع ملف [LICENSE](LICENSE) لمزيد من التفاصيل.

<!-- ECOSYSTEM_INTEGRATION_START -->
## البنية المعمارية والتكامل في المنظومة

- **Ecosystem Layer**: `Layer 4: GEO Intelligence`
- **Role**: محرك SEO لغرف الأخبار وGoogle News/Discover وIndexNow وحوكمة التصنيفات في الطبقة الرابعة.
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->

---

## نماذج الذكاء الاصطناعي وواجهات API والتكاملات

يتبع هذا المستودع البنية المستقلة عن المزود المحددة في [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md). يمكنك تهيئة OpenAI أو Google Gemini أو Anthropic Claude أو DeepSeek أو Qwen أو Groq أو OpenRouter أو Ollama المحلي عبر متغيرات البيئة، بينما تعمل المزايا الحتمية دون أي مفاتيح مدفوعة.

## أبحاث ومقالات ذات صلة على Molavi.pro

- **[لماذا تراجعت زيارات المواقع الإخبارية وكيف نستعيدها عبر الذكاء الاصطناعي؟](https://molavi.pro/ar/notes/news-traffic-engine-newsroom-growth)**
- **[نظام أتمتة غرف الأخبار: البنية الهندسية وتكامل ووردبريس](https://molavi.pro/ar/notes/newsroom-automation-system)**
