# Senior Skills

14 مهارة Senior لـ Claude و Codex. نفس ملف SKILL.md يعمل في الاثنين، يختلف مكان الحفظ فقط.

## السلسلتان
- **البيع:** customer-research ← mvp-builder ← pricing-strategist ← offer-builder ← product-description-writer ← landing-page-builder ← meta-ads-copywriter ← follow-up-writer ← analytics-decision
- **المحتوى:** title-writer + thumbnail-maker + reels-editor + repurpose-content
- **الكود:** code-reviewer

## المهارات

### سلسلة البيع
| المهارة | ماذا تفعل |
|---|---|
| [customer-research](skills/customer-research/SKILL.md) | صوت العميل الحقيقي من التعليقات والمراجعات والرسائل، وتحويله إلى خريطة رسائل |
| [mvp-builder](skills/mvp-builder/SKILL.md) | تحويل فكرة إلى منتج أولي قابل للاختبار في يوم واحد دون إفراط في البناء |
| [pricing-strategist](skills/pricing-strategist/SKILL.md) | تسعير المنتج أو الخدمة على أساس القيمة، بثلاث باقات وقواعد خصم |
| [offer-builder](skills/offer-builder/SKILL.md) | بناء عرض كامل: نتيجة ومكافآت وضمان حقيقي وسبب صادق للشراء الآن |
| [product-description-writer](skills/product-description-writer/SKILL.md) | وصف منتج أو خدمة يبيع بالفوائد لا بالمواصفات |
| [landing-page-builder](skills/landing-page-builder/SKILL.md) | تخطيط وكتابة ومراجعة صفحة هبوط تحوّل الزائر إلى عميل |
| [meta-ads-copywriter](skills/meta-ads-copywriter/SKILL.md) | إعلانات فيسبوك وإنستغرام تحوّل، مع خطة اختبار للزوايا والخطافات |
| [follow-up-writer](skills/follow-up-writer/SKILL.md) | رسائل متابعة تبيع دون إزعاج، عبر واتساب والبريد |
| [analytics-decision](skills/analytics-decision/SKILL.md) | قرار بالأرقام: تكبير أو انتظار أو إيقاف، بعتبات محددة قبل الاختبار |

### سلسلة المحتوى
| المهارة | ماذا تفعل |
|---|---|
| [title-writer](skills/title-writer/SKILL.md) | عناوين فيديو تجذب النقر وتعمل مع الصورة المصغرة كوحدة واحدة |
| [thumbnail-maker](skills/thumbnail-maker/SKILL.md) | تصميم ونقد واختبار صور مصغرة ليوتيوب تكسب النقرة |
| [reels-editor](skills/reels-editor/SKILL.md) | مونتاج ريلز عمودي قصير في CapCut بسير عمل قابل للتكرار |
| [repurpose-content](skills/repurpose-content/SKILL.md) | تحويل فيديو أو منشور واحد قوي إلى محتوى أصيل لكل منصة |

### الكود
| المهارة | ماذا تفعل |
|---|---|
| [code-reviewer](skills/code-reviewer/SKILL.md) | مراجعة كود كتبه ذكاء اصطناعي واكتشاف أخطائه قبل الدمج |

## التثبيت
### Claude Code
انسخ مجلدات المهارات من `skills/` إلى `.claude/skills/` في مشروعك.
### Codex
انسخها إلى `.codex/skills/`.
### claude.ai
ارفع مجلد مهارة واحدة كـ ZIP من الإعدادات.

## قاعدة كل المهارات
القالب أداة، ليست بوابة. ابدأ من ما يرسله المستخدم. لا تخترع أرقاماً أو شهادات.

## البنية
```
skills/<skill-name>/SKILL.md
skills/<skill-name>/TEMPLATE-*.md
reels-editor-template/
scripts/validate_skills.py
```
