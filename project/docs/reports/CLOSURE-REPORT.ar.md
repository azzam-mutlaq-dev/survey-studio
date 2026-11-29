# تقرير إغلاق ومراجعة جودة Survey Studio

**تاريخ التحديث:** 28 نوفمبر 2026. **المستودع:** [azzam-mutlaq-dev/survey-studio](https://github.com/azzam-mutlaq-dev/survey-studio)، عام، الفرع `main`. **النسخة البرمجية التي اجتازت التحقق متعدد الأنظمة:** `2d56502b5e866ce932a7216638e650c607cf92a8`. فحوص Actions الخضراء أدناه تخص هذا الـcommit. لم يُنشأ Tag أو GitHub Release، ولم تُعلن الحزم بوصفها إصدارات مستقرة.

## الخلاصة والحكم

وصلت تعديلات إصلاح الجودة إلى GitHub، واجتازت النسخة البرمجية اختبارات Linux وWindows وmacOS Apple Silicon وmacOS Intel، مع تغطية فروع 90% لكل نظام. اجتاز CodeQL وRuff وBandit وdetect-secrets وCFF وpip-audit. نجحت كذلك عمليات بناء PyInstaller واختبارات بقاء العملية على runners جديدة. هذا لا يثبت تثبيتًا تفاعليًا أو قبولًا للاستخدام على جهاز نظيف.

**NOT READY FOR STABLE RELEASE.** لم يُحسم مسار إعادة توزيع Qt/PySide6 والتزاماته التقنية والقانونية. كما لم يخضع تثبيت/تفاعل الحزم لاختبار كامل على بيئات مستخدم نظيفة، ولا يوجد إثبات مستقل لهوية المؤلف أو سلسلة ملكية كل عنصر. لم أنشئ إصدارًا مستقرًا امتثالًا لشرط المستخدم.

## مستودع GitHub ونتائج Actions

- [Quality — التشغيل النهائي 46100349890](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349890)، على `2d56502b5e866ce932a7216638e650c607cf92a8`.
- [CodeQL — التشغيل النهائي 46100349911](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349911)، على الـcommit نفسه.
- بعد دفع توثيق الجودة في commit `e1e9fda78811612d538b38d49e6f49dc47cad250`، اجتاز [Quality 46101378380](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46101378380) و[CodeQL 46101378478](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46101378478) أيضًا. تغييرات هذا الـcommit توثيقية ولا تعدل كود التطبيق.
- اجتاز commit التوثيق `65bc6592f4683679cfcd95b9bb5526eb7602a04f` [Quality 46102523581](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46102523581) و[CodeQL 46102523573](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46102523573). أظهر CodeQL تنبيهًا بأن Action v3 يصل إلى الإهمال في ديسمبر 2026؛ لم يؤثر التنبيه في نجاح التحليل.
- رُقّي سير CodeQL إلى Action v4 في commit `d734d5265025438ff3d8fdf3fbaad6547cfb6d97`. نجح CodeQL 46104437040، لكن Quality 46104437102 أخفق في اختبار حركة واحد على macOS Intel؛ علّق الاختبار على زاوية `-0.2901` بدل الصفر بعد انتظار ثابت. الوظائف الأخرى، بما فيها الاختبارات على الأنظمة الثلاثة الأخرى وبناء الحزم وفحوص بقاء العملية، نجحت.
- عالج commit الاختبار `b2ea91ca816eb4ca997fec85e19c85f463f06ad4` سباق التوقيت بانتظار إشارة `finished` والتحقق من نقطتي نهاية الحركة، من دون حذف الاختبار أو تقليل شروطه. اجتاز [Quality 46105179696](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46105179696) و[CodeQL 46105179686](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46105179686) على commit نفسه؛ ونجحت مصفوفة الاختبارات والبناء على الأنظمة الأربعة.
- اجتاز commit تحديث التقارير `de4d3544784a03471722b86373ebe7958a4e0afc` [Quality 46105698729](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46105698729) و[CodeQL 46105698418](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46105698418). سجّلت اختبارات الأنظمة الأربعة 53 اختبارًا و9 اختبارات فرعية لكل نظام.
- النتيجة لكل من Linux x86_64 وWindows وmacOS arm64 وmacOS x64: **53 اختبارًا و9 اختبارات فرعية ناجحة، وتغطية فروع 90%** (1,419 عبارة، 100 غير مغطاة؛ 344 فرعًا، 67 مغطاة جزئيًا).
- نجحت وظائف Ruff وBandit وdetect-secrets وCFF validation وpip-audit على مصفوفة الاختبار، ونجح CodeQL.
- بُنيت حزمة PyInstaller one-folder لكل هدف، واستُخرجت وشُغّل الملف التنفيذي على runner مستضاف جديد لكل نظام، وظلت العملية حية طوال فحص 10 ثوانٍ. قبل فحص Ubuntu ثُبتت مكتبات `libegl1` و`libxcb-cursor0` و`libxcb-image0` و`libxcb-keysyms1` و`libxcb-icccm4` و`libxcb-render-util0` و`libxcb-xinerama0` و`libxcb-xkb1` و`libxkbcommon-x11-0`؛ لذلك لا يثبت الفحص تشغيل التطبيق دونها. فحص بدء وبقاء قصير فقط، وليس تثبيتًا للنظام، أو تفاعلًا مع الواجهة، أو اختبار تصدير من التطبيق المجمد، أو قبولًا شاملًا لبيئة مستخدم نظيفة.
- كل اختبار منصة سجّل 88 تحذير `DeprecationWarning` من Matplotlib/Qt حول `AA_UseHighDpiPixmaps` المتقادم. لم تُخفَ هذه التحذيرات. ترقية CodeQL إلى v4 أزالت تحذير إهمال CodeQL Action v3 من تشغيله اللاحق؛ بقيت تحذيرات Node.js 20 في Quality للأفعال `actions/checkout@v4` و`actions/setup-python@v5` و`actions/upload-artifact@v4` و`actions/download-artifact@v4`، وفي CodeQL لـ`actions/checkout@v4`. هذه تحذيرات أدوات upstream وليست نتيجة ثغرة في التطبيق.
- فرع `main` غير محمي حاليًا وفق استجابة GitHub API. لم تُفعّل حماية الفرع. لا توجد Tags أو Releases في المستودع.

## المشكلات التي ظهرت والإصلاحات

1. **CSV والاستيراد والتصدير:** قُرئت قيم `NA` و`N/A` و`NULL` كنصوص حرفية، مع استمرار التعامل مع الخانة الفارغة كمفقودة. أضيف التحقق من السجلات قصيرة الحقول، وعولج تحييد صيغ الجداول التي تبدأ بمحارف ASCII أو محارف كاملة العرض. أضيفت اختبارات انحدار.
2. **ترتيب البيانات:** المخططات الزمنية ترتب التواريخ زمنيًا مع الاحتفاظ بالنقاط. الفئات الرقمية غير التاريخية تحافظ على ترتيب إدخالها.
3. **PDF والخطوط:** أصبح التصدير يستخدم `QPdfWriter`، وسُجل DejaVu Sans صراحةً لرسم المحتوى. أرفق الترخيص في `licenses/DEJAVU-FONT-LICENSE.txt` ووُثق المصدر في `../compliance/THIRD_PARTY_NOTICES.md`.
4. **فشل استخراج العربية على Windows:** أظهر `pdftotext -layout` في CI نصًا إنجليزيًا وأرقامًا مع مقاطع عربية فارغة، رغم وجود DejaVu Sans مضمنًا وخريطة Unicode واستخراج pypdf للنص العربي. استُخدم بدلًا منه `pdftotext -raw -enc UTF-8` لاختبار استخراج النص، ثم نجح هذا الفحص ضمن Quality النهائي على Windows. هذا تغيير مبرر بمخرجات Poppler الفعلية، وليس برهانًا على تطابق التخطيط أو الاستخراج في كل قارئ PDF.
5. **اختبار حركة الواجهة على Apple Silicon:** الانتظار الثابت 35 ms لم يترك وقتًا كافيًا لحركة زر التصدير. أصبح الاختبار ينتظر مدة الحركة ويتحقق من حالتي الفتح والإغلاق؛ اجتاز الاختبار على Apple Silicon في التشغيل النهائي.
6. **مسارات موارد PyInstaller:** فشل سابق بسبب تفسير مسار نسبي بالنسبة إلى مجلد مواصفات مؤقت. عُدّلت الإحالات إلى مسارات مطلقة، واجتازت البنايات الأربع واختبارات بقاء العملية.
7. **فاحص الأسرار:** عُدّل نطاق الفحص ليشمل ملفات Git المتتبعة وغير المستبعدة ويتجاهل المخرجات المولدة المستبعدة فعلًا؛ لم يُضف baseline أو allowlist لإخفاء نتائج.
8. **التوثيق وسلسلة التوريد:** أضيفت/حُدثت ملفات الأمن والتطوير والجودة والحقوق، وCFF وSBOM وأدوات البناء والتحقق. لا يساوي ذلك حسم التزامات إعادة توزيع Qt/PySide6.

لا تزال سجلات المحاولات الفاشلة متاحة. من أمثلتها [Quality 46099699180](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46099699180) (فشل Poppler في وضع layout)، و[Quality 46092064603](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46092064603) (إخفاق Poppler وسباق توقيت الحركة)، ثم [Quality 46100349890](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349890) الأخضر بعد إصلاح استراتيجية الفحص والاختبار. لا تُحذف نتائج الإخفاق السابقة ولا تُعامل كنجاحات.

## الاختبارات والتغطية والأمن

نجح على كل نظام 53 اختبارًا و9 اختبارات فرعية. التغطية المبلغ عنها 90% بفروعها على جميع runners. وفي التحقق المحلي النهائي على Linux/Python 3.12.3، نجحت اختبارات pytest، وRuff (`--select E4,E9,F`)، وBandit، وpip-audit، وفحوص الفرق والملفات. Bandit لم يسجل نتائج في 1,691 سطر مصدر. فحوص pip-audit لم تجد ثغرات معروفة في متطلبات التشغيل والتطوير والبناء وقت الفحص. نجح فحص الأسرار بلا baseline، والتحقق من `../../../CITATION.cff` بـcffconvert، وCodeQL. هذه نتائج وقتية آلية ولا تمنح ضمانًا أمنيًا مطلقًا.

SBOM بصيغة CycloneDX 1.6 يسرد 69 مكونًا من بيئة QA؛ SHA-256: `551e1183b074ca5b6202074761b475ca07e11dde7b67ac49fced5b7f980f07af`. لا يمثل جردًا كاملًا لكل مكون في الحزم المجمدة لكل منصة. تقارير النطاق والقيود في `SECURITY-REVIEW.md` و`QUALITY-REPORT.md`.

## PDF والتوطين

غطت الحالات الاصطناعية العربية والإنجليزية والمختلطة، RTL/LTR، أسماء ملفات عربية ومختلطة، نصًا طويلًا، عدة صفحات، جداول، أرقامًا ومحارف خاصة، والمخططات الستة. فُتحت ورُسمت صفحات PDF عبر Qt، وفُحص استخراج Unicode باستخدام pypdf، واستخدم Poppler عند توفره. شمل الفحص ملفات PDF اصطناعية متعددة، بما في ذلك أرشيف مراجعة محلي من 14 حالة.

القيود التي ينبغي عدم إخفائها: قد يفصل استخراج بعض الحروف العربية أو يعيد ترتيبها، وقد يلتبس ترتيب RTL/LTR في أسماء مختلطة، وبعض التقارير قليلة المحتوى تتضمن فراغًا كبيرًا. لم تُجرَ تجربة طباعة فعلية، ولم تُختبر واجهة قارئ PDF أصلي على Windows أو macOS. لا يوجد ادعاء بدعم عربي كامل أو تطابق بصري واستخراجي في كل قارئ.

- مراجعة PDF محلية: `/home/ubuntu/surveystudio-followup/qa/artifacts/pdf-review-final-v4.zip`، SHA-256: `5cfaebd871773465145243783c5e82ca8a3875e4ac728daa65fb4820fcbe81c4`.
- عينة مراجعة Windows من CI الأخضر: `/home/ubuntu/surveystudio-followup/qa/artifacts/windows-ci-green/quality-46100349890-pdf-review-windows.zip`، SHA-256: `b15a8fb38c013fc2990b0aa0f3e3cfb3c5f4985070393d7fb9ac49b011c8828c`.

## الملفات والتغييرات

مقارنةً بـ`016cc78e5466871d94847c05b5a2dd8b28dc8b25` تغيرت 31 مسارًا (1,704 إضافة و244 حذفًا). تشمل المجموعات الرئيسة: `.github/workflows/quality.yml` وCodeQL وDependabot؛ إصلاحات CSV والمخططات وPDF في `src/`؛ اختبارات PDF والواجهة والاستيراد والتصدير في `tests/`؛ أدوات أرشفة الحزم وفحص الأسرار؛ `../compliance/SBOM.cdx.json` و`../compliance/THIRD_PARTY_NOTICES.md` وترخيص DejaVu؛ الهوية البصرية ولقطات UI؛ وREADME باللغتين ووثائق البناء والتطوير والجودة والأمن والإصدار.

بقيت الأصول الأصلية الـ49 وملفات البيانات/التقرير الثلاثة غير المثبتة الحقوق خارج المستودع. العينة الموجودة اصطناعية ومكونة من 60 صفًا. حُفظت المدخلات الأصلية دون تعديل، وحُفظت نسخة احتياطية مستقلة؛ تحققت بصمات SHA-256 المدونة في `backups/pre-repair-016cc78/INPUT-SHA256SUMS.txt` و`BACKUP-SHA256SUMS.txt` بنجاح. هذه الملفات والسجلات موجودة خارج GitHub العام.

## التراخيص والحقوق

نص MIT وبيانات CFF التي زود بها المستخدم أُدرجا في المشروع، مع رابط المستودع الصحيح، واجتاز CFF التحقق. لم يتم التحقق مستقلًا من هوية صاحب الاسم أو صلاحية منح الترخيص أو سلسلة ملكية المحتوى. المكونات الخارجية تظل خاضعة لشروطها الخاصة.

تُظهر بيانات PySide6/Qt 6.12.0 بدائل تراخيص LGPL/GPL. لم يُحسم مسار توزيع Qt داخل حزمة PyInstaller، بما يشمل وحدات Qt والمكتبات الأصلية والإشعارات وإتاحة المصدر أو ترتيبات إعادة الربط والالتزامات المطبقة. لا أقدم رأيًا قانونيًا. يجب حسم المسألة قبل أي إصدار مستقر؛ ترخيص المشروع MIT لا يحول تراخيص المكتبات إلى MIT.

## الحزم والروابط والبصمات

نجحت بنايات Linux x86_64 وWindows x64 وmacOS arm64 وmacOS Intel في Quality run 46100349890، واختبارات البقاء على runners مستقلة جديدة. الحزم المنشورة داخل Actions مؤقتة ومخصصة لـQA وليست تنزيلات إصدار رسمي. راجع تبويب Artifacts في [تشغيل Quality](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349890). حزمة Linux المحلية القديمة محفوظة هنا: `/home/ubuntu/surveystudio-followup/qa/artifacts/packages/SurveyStudio-linux-x86_64-py312-qa.tar.gz`، SHA-256: `7b98db5b191455c83b95fc1aa482cdcb41dec5e9e208049bc992e7c55ff6ad58`؛ اختُبرت على مضيف البناء نفسه فقط.

نُزلت حزم QA من Artifacts تشغيل Quality 46100349890، وفُحصت سلامة أرشيفات tar.gz وقُورنت بصماتها. الروابط مؤقتة لمدة سبعة أيام، وقد يتمكن زوار المستودع من تنزيلها خلال هذه المدة؛ ليست Release ولا إعلانًا عن جاهزية مستقرة. بصمات SHA-256 تخص ملفات `.tar.gz` المحفوظة داخل مساحة QA، لا غلاف ZIP الخارجي لـGitHub:

| النظام | رابط Artifact المؤقت | SHA-256 لحزمة tar.gz |
|---|---|---|
| Linux x86_64 | [artifact 15245327305](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349890/artifacts/15245327305) | `ff78bd77b661218eaaff0ef8fef4f255d7d6843f43e742f12101cf30e477bbb3` |
| Windows x64 | [artifact 15244554040](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349890/artifacts/15244554040) | `97b873559535b169a1a198f9949fa8f76739a396a45b73b5ee912eda4b04884b` |
| macOS Apple Silicon arm64 | [artifact 15245490549](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349890/artifacts/15245490549) | `2b859f3c3fd3f9ffd46f7ba3a8c68ae63e2037950d554eb4f5024c043e63f7ad` |
| macOS Intel x64 | [artifact 15244374356](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46100349890/artifacts/15244374356) | `33f4a58224d46bd2b8bd20f395ffccf9f8b9cdcc1c32be63d63b6b9fcc45ffad` |

النسخ وبيان SHA-256 portable محفوظة خارج المستودع في `/home/ubuntu/surveystudio-followup/qa/artifacts/final-package-qa/`. بصمة `SHA256SUMS.txt` هي `1f42382970e9fd0f773420852d227cb216626bc230929eeb214890d5d1d200a2`. اختُبرت سلامة كل أرشيف باستخدام `tar -tzf` وطوبقت البصمات باستخدام `sha256sum -c`. لا تصف هذه الحزم بأنها مستقلة أو جاهزة للاستخدام قبل تثبيت واختبار تفاعلي على أجهزة نظيفة.

## بوابات Stable Release الاثنتا عشرة

| # | الشرط | النتيجة | الدليل أو العائق |
|---|---|---|---|
| 1 | نجاح CI على جميع الأنظمة | **مستوفى للنسخة البرمجية المتحققة** | Quality 46100349890 أخضر على Linux وWindows وmacOS arm64 وx64. |
| 2 | الاختبارات بلا إخفاء إخفاق | **مستوفى** | 53 اختبارًا و9 اختبارات فرعية لكل نظام؛ لا skip أو xfail لإخفاء فشل. |
| 3 | Lint والأمان والاعتماديات | **مستوفى وقت الفحص** | Ruff وBandit وdetect-secrets وpip-audit وCodeQL وCFF اجتازت. |
| 4 | حسم توزيع Qt/PySide6 | **غير مستوفى** | لا يوجد حسم تقني/قانوني لطريقة إعادة توزيع Qt والتزاماتها. |
| 5 | وضوح حقوق الأصول والبيانات | **جزئي/غير مستوفى للإصدار** | المواد مجهولة الحقوق مستبعدة، لكن التحقق المستقل من سلسلة الملكية غير متاح. |
| 6 | صحة ../../../LICENSE و../../../CITATION.cff | **الملفات والتحقق مستوفيان؛ الصلاحية غير مثبتة مستقلًا** | النص والبيانات من المستخدم، وCFF اجتاز التحقق؛ الهوية والسلطة القانونية غير محققتين. |
| 7 | بناء الحزم المستهدفة | **مستوفى كعملية بناء** | PyInstaller بنى أهداف المنصات الأربعة. |
| 8 | اختبار الحزم على بيئات نظيفة | **جزئي/غير مستوفى للإصدار** | فك وتشغيل وبقاء 10 ثوانٍ على runners جديدة؛ لا تثبيت تفاعلي أو فحص تصدير من الحزمة أو قبول مستخدم نهائي. |
| 9 | اكتمال الوثائق | **مستوفى للوثائق المذكورة** | README عربي/إنجليزي ووثائق التثبيت والاستخدام والبناء والتطوير والاختبارات والتوزيع والقيود. |
| 10 | عدم وجود أسرار أو بيانات خاصة | **مستوفى وقت الفحص** | فحوص الأسرار ناجحة؛ المواد الأصلية المستبعدة بقيت خارج المستودع. |
| 11 | عدم وجود أخطاء حرجة معروفة | **لا فشل حرج معروف ضمن الاختبارات؛ القبول غير مكتمل** | القيود والتحذيرات وعدم تجربة الطباعة والقراء الأصليين موثقة. |
| 12 | توثيق القيود المتبقية | **مستوفى** | تقارير الجودة والإغلاق تسجل القيود والتحذيرات والعوائق. |

## ما لم يُنجز وسبب ذلك

لم أُنشئ Tag أو Stable Release، ولم أرفع تنزيلات إصدار عامة، لأن البند 4 لم يُحسم، والبندين 5 و8 غير مكتملين للإصدار. اكتمل تنزيل Artifacts المؤقتة وفحص أرشيفاتها وتوثيق بصماتها ضمن QA؛ لا يجعل ذلك الحزم إصدارات رسمية. لم أفعّل حماية `main`؛ حالتها غير محمية. لم تُختبر الطباعة الفعلية أو التفاعل مع قارئ PDF أصلي على جميع المنصات. هذه عوائق موثقة وليست ادعاءات نجاح.

## مراجع وسجلات

- تقرير الجودة التفصيلي: `QUALITY-REPORT.md`.
- سجل تشخيص فشل Windows PDF ومحاولاته وإصلاحه: `/home/ubuntu/surveystudio-followup/qa/logs/windows-pdf-root-cause-2026-11-28.txt`.
- سجل Windows الفاشل السابق: `/home/ubuntu/surveystudio-followup/qa/logs/quality-46099699180-windows-failed.log`.
- سجل التحقق المحلي: `/home/ubuntu/surveystudio-followup/qa/logs/local-validation-poppler-raw-2026-11-28.log`.
- بيان بصمات المدخلات والنسخة الاحتياطية: `/home/ubuntu/surveystudio-followup/backups/pre-repair-016cc78/INPUT-SHA256SUMS.txt` و`BACKUP-SHA256SUMS.txt`.
- المستودع: [github.com/azzam-mutlaq-dev/survey-studio](https://github.com/azzam-mutlaq-dev/survey-studio).

[1]: https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners reference"

## جرد كامل للمسارات المتغيرة

```text
.github/dependabot.yml
.github/workflows/codeql.yml
.github/workflows/quality.yml
.gitignore
../project/CHANGELOG.md
CLOSURE-REPORT.ar.md
../guides/DEVELOPMENT.md
../project/GITHUB-METADATA.md
QUALITY-REPORT.md
../../README.ar.md
../../README.md
../compliance/SBOM.cdx.json
SECURITY-REVIEW.md
../compliance/THIRD_PARTY_NOTICES.md
assets/branding/survey-studio-mark.png
licenses/DEJAVU-FONT-LICENSE.txt
requirements-dev.txt
screenshots/dashboard-ar.png
screenshots/dashboard-en.png
screenshots/responses-en.png
src/charts.py
src/file_handler.py
src/gui.py
src/processing.py
tests/pdf_support.py
tests/test_dashboard.py
tests/test_export_safety.py
tests/test_pdf_reports.py
tools/archive_built_app.py
tools/check_secrets.py
tools/smoke_built_app.py
```
