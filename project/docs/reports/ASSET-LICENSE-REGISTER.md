# سجل حقوق الأصول والتراخيص — Survey Studio

**تاريخ المراجعة:** 2026-11-29. **مرشح الحزم الذي فُحص:** commit `2988bcd4ee292d5e5b4cfb03da6b3ff6945be0b7`، Quality run 46112969353. **الحكم العام:** السجل يجمع الأدلة ولا يثبت ملكية أو إذنًا غير موثق. التحقق من تراخيص Qt/PySide6 غير محسوم؛ إشعارات المشروع وSBOM لم يُعثر عليهما داخل حزم QA الأربع، ولذلك يمنع التوزيع المستقر حاليًا.

## المواد المرئية والبيانات والملفات

| الملف/المجموعة | المصدر والمؤلف/صاحب الحق | الترخيص وحقوق الاستخدام/التعديل/التوزيع | دليل المصدر والترخيص | التحقق والحالة |
|---|---|---|---|---|
| `assets/icons/*.svg` (26 رمزًا مستخدمًا/موزعًا) | رموز Lucide Static 1.80.0؛ Lucide Contributors. بعض الرموز الواردة في قائمة Feather المرفقة مشتقة من Feather/Cole Bemis | ISC لـLucide؛ MIT للرموز المحددة المشتقة من Feather. الإشعار يسمح بالاستخدام والنسخ والتعديل والتوزيع وفق الشروط والنصوص المرفقة [1] | `assets/icons/LUCIDE-LICENSE.txt` يتضمن النصين والقائمة؛ صفحة الترخيص الرسمية [1]؛ سجل المصدر في `../compliance/THIRD_PARTY_NOTICES.md` | ملف محلي موجود، والإشعار ظهر ضمن كل حزمة QA مفحوصة. لم يُتحقق فرديًا من أي رمز يتبع أي شق في جميع الملفات؛ مراجعة قائمة المصدر مطلوبة قبل إصدار |
| `assets/branding/survey-studio-mark.png` | صورة مولدة بالذكاء الاصطناعي لهذا المشروع من prompt نصي، دون صورة مرجعية أو الأصول الـ49 المستبعدة. المؤلف البشري/الملكية الحصرية غير مثبتة | لا يوجد نص ترخيص مستقل أو تأكيد حصري لحقوق المؤلف أو العلامة. حقوق الاستخدام التجاري/التعديل/التوزيع غير محسومة من الأدلة الحالية | provenance والبصمة في `../compliance/THIRD_PARTY_NOTICES.md`؛ البصمة المسجلة `b1c844be7b5a22fe77024614f2bbd0a68e99bf2c85a9537ec9838b51ce3e8c87` | منشأ عملية التوليد موثق، لكن الوضع القانوني/العلامة غير مثبت؛ يلزم اعتماد مالك المشروع/مراجعة عند اللزوم قبل stable |
| `screenshots/dashboard-en.png`, `screenshots/dashboard-ar.png`, `screenshots/responses-en.png` | لقطات حقيقية التقطت من التطبيق في هذا العمل على Linux بتاريخ 2026-11-28، باستخدام بيانات اصطناعية. لا دليل يؤكد صاحب حق مستقل أو ما إذا كانت اللقطة تتضمن عناصر طرف ثالث | لا ترخيص منفصل. الاستخدام والتعديل والتوزيع مقصود لأغراض توثيق واجهة المشروع، لكن لا تُعامل كدليل ملكية مستقلة أو اعتماد لمنصة | `../compliance/THIRD_PARTY_NOTICES.md` يصف الالتقاط ويورد SHA-256 لكل لقطة | صور مطابقة للمشروع كما توثّق؛ المصداقية البصرية مثبتة من سجل المشروع، لكن لا حسم مستقل لسلسلة الحقوق/العلامة |
| `data/sample_survey.csv` | مولد محلي بقواعد دورية ثابتة من `tools/generate_sample_data.py`؛ 60 صفًا خياليًا بلا بيانات مستوردة أو سمات لأشخاص حقيقيين | لا ترخيص بيانات مستقل. حقوق التوزيع المقصودة للمثال مرتبطة بملكية الكود المولد وغير مثبتة مستقلًا. استخدام تجريبي فقط، وليس بيانات استدلالية | `data/README.md` و`../compliance/THIRD_PARTY_NOTICES.md`؛ SHA-256 `2050f1b438006a40ac9ce462447f30276c62df371985cae54bbb38c805a19365` | قواعد التوليد قابلة لإعادة الإنتاج؛ لا نُسبت لمستخدم أو شخص بعينه. صلاحية الترخيص تبقى غير مستقلة |
| `assets/icons/LUCIDE-LICENSE.txt` | Lucide وFeather/Cole Bemis بحسب النصوص المدرجة | ISC وMIT كما هو مبين داخل الملف؛ نسخ الإشعار وتوزيعه مطلوبان وفق نصوص التراخيص | النص المحلي وصفحة Lucide الرسمية [1] | ظهر داخل حزم QA. غير كافٍ وحده لإشعارات جميع الاعتماديات |
| `licenses/DEJAVU-FONT-LICENSE.txt` وملف الخط المشمول من Matplotlib | الخط من Matplotlib الموزع مع DejaVu Sans؛ التراخيص تنسب الحقوق إلى Bitstream، وتغييرات DejaVu إلى الملك العام، وبعض glyphs إلى Tavmjong Bah/Arev | نص الترخيص المحلي يجيز النسخ والتوزيع بشروط الإشعار، ويضع قيد إعادة التسمية عند تعديل الخط وقيد عدم بيع الخط منفردًا؛ راجع النص الكامل [2] | النص محفوظ محليًا؛ upstream DejaVu ../../../LICENSE [2]؛ Matplotlib يوزع ملفات الخط/الإشعار | الأرشيفات الأربع تضم `LICENSE_DEJAVU` في موارد Matplotlib، لكن لم يظهر مسار ملف الترخيص المنسوخ في المشروع بالاسم نفسه. يلزم ربط النص المرفق بالنسخة المشحونة في إشعارات الإصدار |
| `../../../LICENSE` و`../../../CITATION.cff` | نص الترخيص وبيانات المؤلف قدمها المستخدم؛ لم يتم التحقق مستقلًا من الهوية أو الصلاحية أو سلسلة الملكية | نص المشروع MIT يجيز الاستخدام والنسخ والتعديل والتوزيع وإعادة الترخيص والبيع بشرط إرفاق الإشعار، وفق النص المحلي. لا يمتد إلى أطراف ثالثة | `../../../LICENSE` و`../../../CITATION.cff`؛ تحقق CFF سابق بـ`cffconvert --validate`، كما اجتاز CI على commit المرشح | صحة وجود النص وCFF متحققة؛ هوية صاحب الحق والسلطة لمنح ترخيص المشروع غير مثبتتين مستقلًا. ملف ../../../LICENSE غير موجود ضمن الحزم المفحوصة |
| README وملفات التوثيق واختبارات المشروع وأدوات البناء وكود Python | محتوى مستودع Survey Studio. التوزيع تحت إشعار MIT الذي زوده المستخدم؛ المؤلف/السلطة غير محققين مستقلًا | MIT وفق `../../../LICENSE` للمحتوى الذي يملكه صاحب الحق فقط؛ لا يغطي المكونات الخارجية أو المادة المجهولة | ملفات GitHub والمستودع العام؛ `../../../LICENSE` و`../../../CITATION.cff` | تدقيق المستودع رصد الملفات؛ لا ادعاء سلسلة ملكية مستقلة |
| الملفات الأصلية المرئية الـ49 | أصول واردة في أرشيف الإدخال؛ المصدر والمؤلف والمالك والترخيص والإذن مجهولة | لا توجد حقوق استخدام/تعديل/توزيع مثبتة؛ لا تُدرج في المشروع أو الحزم | قائمة الملفات ومعالجتها في `../compliance/THIRD_PARTY_NOTICES.md`؛ محفوظة خارج شجرة المشروع مع manifest بصمات | مستبعدة من الشجرة والحزم محل العمل. أسماءها وتفاصيلها وسجلها في ذلك التقرير؛ لا يعاد استخدامها حتى إثبات الإذن |
| `data/sales_data.csv`, `data/sample_data.csv`, `reports/summary.txt` الأصلية | ملفات أصلية من أرشيف الإدخال؛ المصدر/المؤلف/المالك/الإذن والسynthetic status مجهول | لا حقوق توزيع مثبتة | جرد `../compliance/THIRD_PARTY_NOTICES.md`؛ محفوظة خارج شجرة المشروع فقط | مستبعدة؛ لا يُستنتج عدم وجود بيانات شخصية من مجرد مراجعة ظاهرية |
| مخرجات PDF والصور المختبرة في CI/QA | مولدة من التطبيق عبر اختبارات/QA؛ البيانات الاصطناعية والخطوط والاعتماديات قد تظهر داخل المخرج | ليست تراخيص مستقلة؛ قد تحتوي بيانات اعتماديات/خطوط مضمنة، ويلزم فحص كل ملف قبل التوزيع | ملفات QA وسجلات الاختبارات والتوثيق المحلي؛ ليست مرفقات stable | لا تُعامل كمواد إصدار، ولا يوجد اعتماد شامل لمخرجات كل منصة |

**حزمة مرشح QA:** فحصنا ملفات tar.gz الأربعة من Quality 46112969353، ووجدنا إشعار Lucide وملفات إشعارات بعض التبعيات داخل الموارد. لم نجد `../compliance/THIRD_PARTY_NOTICES.md` أو `../compliance/SBOM.cdx.json` أو `../../../LICENSE` الخاص بالمشروع ضمن أي من الحزم المفحوصة. هذا عائق توزيع مادي، لا مجرد فجوة توثيق للمصدر.

## مكتبات Python والجرد المرافق

`../compliance/SBOM.cdx.json` هو CycloneDX 1.6، SHA-256 `551e1183b074ca5b6202074761b475ca07e11dde7b67ac49fced5b7f980f07af`، ويصف 69 مكونًا مثبتًا في بيئة QA Linux/Python 3.12.3. ليس SBOM لكل منصة أو للحزم المجمدة، ولا يشمل المكتبات النظامية مثل EGL/XCB. القيم أدناه هي license metadata كما وردت في SBOM، لا تحليلًا قانونيًا كاملًا لنصوص كل مكون ولا تأكيدًا أن جميعها موجودة في كل artifact.

| مكون QA | الإصدار | بيان الترخيص في SBOM | موضع الاستخدام/الحقوق والتوزيع | حالة التحقق |
|---|---:|---|---|---|
| altgraph | 0.17.5 | MIT | اعتماد بناء تابع لـPyInstaller؛ راجع إشعار upstream ضمن بيئة التوزيع | metadata فقط؛ يحتاج جرد frozen |
| attrs | 26.1.0 | MIT | أداة/اعتماد QA غير مطلوب في runtime المعلن | QA inventory |
| bandit | 1.9.4 | Apache-2.0 | أداة أمن تطوير، ليست runtime | QA inventory |
| boolean.py | 5.0 | BSD-2-Clause | اعتماد لأداة QA | QA inventory |
| CacheControl | 0.15.0 | Apache-2.0 | اعتماد لأداة تدقيق/QA | QA inventory |
| certifi | 2026.11.20 | MPL-2.0 | CA bundle قد يدخل اعتماديات؛ تحقق إدراجه في frozen bundle | metadata فقط |
| cffconvert | 2.0.0 | Apache classifier | أداة تحقق CFF، تطوير | QA inventory |
| charset-normalizer | 3.5.3 | MIT | اعتماد Python غير مباشر | metadata فقط |
| click | 8.5.1 | BSD-3-Clause | اعتماد CLI غير مباشر | metadata فقط |
| contourpy | 1.4.0 | BSD-3-Clause | اعتماد Matplotlib | metadata فقط |
| coverage | 7.17.5 | Apache-2.0 | أداة اختبار | QA inventory |
| cycler | 0.12.1 | BSD classifier | اعتماد Matplotlib | metadata فقط |
| cyclonedx-python-lib | 11.13.0 | Apache-2.0 | أداة توليد SBOM؛ generator منفصل عن بيئة الهدف | QA inventory |
| defusedxml | 0.7.1 | Python-2.0 | اعتماد Python غير مباشر | metadata فقط |
| detect-secrets | 1.5.0 | Apache classifier | أداة فحص أسرار تطوير | QA inventory |
| docopt | 0.6.2 | MIT | اعتماد أداة | QA inventory |
| filelock | 4.3.2 | MIT | اعتماد غير مباشر | metadata فقط |
| fonttools | 4.69.1 | MIT | اعتماد بيانات الخط/Matplotlib | metadata فقط |
| idna | 3.20 | BSD-3-Clause | اعتماد Python غير مباشر | metadata فقط |
| iniconfig | 2.3.1 | MIT | اعتماد pytest | QA inventory |
| jsonschema | 3.2.0 | MIT | اعتماد أداة/QA | QA inventory |
| kiwisolver | 1.5.1 | BSD classifier | اعتماد Matplotlib | metadata فقط |
| license-expression | 30.4.4 | Apache-2.0 | أداة QA | QA inventory |
| markdown-it-py | 4.3.0 | MIT | اعتماد QA | QA inventory |
| matplotlib | 3.11.2 | Python-2.0 | runtime؛ يتضمن أصولًا وخطوطًا بإشعارات منفصلة | إصدار QA؛ إشعار DejaVu في الأرشيف؛ يلزم BOM حزمة |
| mdurl | 0.1.2 | MIT | اعتماد غير مباشر QA | metadata فقط |
| msgpack | 1.2.4 | Apache-2.0 | اعتماد QA | metadata فقط |
| numpy | 2.5.5 | BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0 | runtime؛ تراخيص مكونات متعددة | إصدار QA فقط؛ يلزم فحص binary notices |
| packageurl-python | 0.17.6 | MIT | أداة SBOM/QA | QA inventory |
| packaging | 26.4 | Apache-2.0 OR BSD-2-Clause | اعتماد Python | metadata فقط |
| pandas | 2.3.3 | BSD classifier | runtime | إصدار QA؛ إشعار binary لم يحسم لكل artifact |
| pillow | 13.0.0 | MIT-CMU | اعتماد/دعم صور محتمل | metadata فقط |
| pip | 26.3 | MIT | أداة تثبيت QA | ليس runtime مجمدًا مثبتًا |
| pip-requirements-parser | 32.0.1 | MIT | أداة pip-audit | QA inventory |
| pip_api | 0.0.35 | Apache classifier | اعتماد pip-audit | QA inventory |
| pip_audit | 2.10.1 | Apache classifier | أداة تدقيق التطوير | QA inventory |
| platformdirs | 4.14.9 | MIT | اعتماد Python | metadata فقط |
| pluggy | 1.7.0 | MIT | اعتماد pytest | QA inventory |
| py-serializable | 2.2.0 | Apache-2.0 | اعتماد CycloneDX | QA inventory |
| Pygments | 2.21.0 | BSD-2-Clause | أداة توثيق/QA | QA inventory |
| pyinstaller | 6.22.3 | GPL-2.0-only | أداة بناء؛ bootloader لديه استثناء موثق من مشروع PyInstaller، لا يعفي Qt أو المكتبات الأخرى [3] | QA inventory؛ يلزم فحص bootloader/الإشعارات المشحونة |
| pyinstaller-hooks-contrib | 2026.10 | GPL-2.0-only; Apache classifier | أدوات hooks للبناء | QA inventory؛ تحقق من الملفات المضمومة |
| pykwalify | 1.8.0 | MIT | اعتماد أداة | QA inventory |
| pyparsing | 3.3.3 | MIT | اعتماد غير مباشر | metadata فقط |
| pypdf | 6.21.4 | BSD-3-Clause | أداة اختبار PDF فقط؛ ليس ضمن runtime requirements | QA inventory؛ إشعار كامل في THIRD_PARTY_NOTICES |
| pyrsistent | 0.20.0 | MIT | اعتماد QA | QA inventory |
| PySide6 | 6.12.0 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | Python/Qt bindings؛ المنتج الفعلي غير محسوم [4] [5] | blocker: خيار الترخيص، الإشعارات، source/relinking غير مثبتة |
| PySide6_Addons | 6.12.0 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | Qt bindings addons؛ جرد الوحدات الفعلية غير مكتمل | blocker: ترخيص كل وحدة/وجودها في كل artifact |
| PySide6_Essentials | 6.12.0 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | Qt bindings essentials | blocker: حصر modules والمكتبات الثنائية |
| PySide6_Pdf | 6.12.0.140 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | موجود في SBOM QA، ولا يثبت أنه داخل كل حزمة | needs package-level proof |
| PySide6_WebEngine | 6.12.0.140 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | موجود في SBOM QA، ولا يثبت أنه داخل كل حزمة؛ WebEngine ومكوناته لها تراخيص upstream متعددة [2] | needs package-level proof and third-party notices |
| pytest | 9.2.0 | MIT | أداة اختبار | QA inventory |
| python-dateutil | 4.0.0 | BSD-3-Clause | اعتماد pandas | metadata فقط |
| pytz | 2026.6 | MIT | اعتماد بيانات وقت | metadata فقط |
| PyYAML | 6.0.4 | MIT | اعتماد أداة | metadata فقط |
| requests | 2.34.2 | Apache-2.0 | اعتماد أدوات QA | metadata فقط |
| rich | 15.0.0 | MIT | اعتماد CLI QA | QA inventory |
| ruamel.yaml | 0.19.1 | MIT | اعتماد أدوات QA | QA inventory |
| ruff | 0.17.6 | MIT | أداة lint | QA inventory |
| setuptools | 84.2.1 | MIT | أداة بناء Python | QA inventory |
| shiboken6 | 6.12.0 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | bindings generator/runtime المرتبط بـPySide6 [4] | blocker: يلزم مكون/ملف ومصدر/إشعار مفصل |
| six | 1.17.0 | MIT | اعتماد Python | metadata فقط |
| sortedcontainers | 2.4.0 | Apache classifier | اعتماد QA | metadata فقط |
| stevedore | 5.10.0 | Apache-2.0 | اعتماد أداة | QA inventory |
| tomli | 2.5.0 | MIT | اعتماد QA | QA inventory |
| tomli_w | 1.2.0 | MIT | اعتماد QA | QA inventory |
| typing_extensions | 4.16.0 | PSF-2.0 | اعتماد Python | metadata فقط |
| tzdata | 2026.6 | Apache-2.0 | اعتماد بيانات المناطق الزمنية | metadata فقط |
| urllib3 | 2.8.0 | MIT | اعتماد requests/أدوات QA | metadata فقط |

لا ينبغي استنتاج أن حزم PyInstaller الأربع تحتوي كل مكونات الجدول. يلزم إنتاج SBOM من كل artifact أو من بناء مقفل reproducible ومقارنة الملف الثنائي الفعلي، بما في ذلك shared libraries وplugins والخطوط ومكونات النظام. ميتاداتا PyPI/SBOM ليست بديلًا عن نصوص الترخيص أو مراجعتها.

## المكونات الأصلية في حزم QA ومتطلبات الإشعار

الفحص المباشر للأرشيفات أعاد: `libQt6Core.so.6` و`libqxcb.so` في Linux؛ `Qt6Core.dll` و`qwindows.dll` في Windows؛ و`libqcocoa.dylib` ضمن أطر Qt على macOS arm64 وIntel. هذا إثبات وجود الملفات فقط، وليس قائمة كاملة. Qt يذكر أن تراخيص Qt تختلف حسب الوحدة، وأن مكونات طرف ثالث تحتفظ بتراخيصها الأصلية [2] [4]. فحص أسماء الملفات لم يجد `../compliance/THIRD_PARTY_NOTICES.md` أو `../compliance/SBOM.cdx.json` أو `../../../LICENSE` المشروع في الأرشيفات الأربعة. ظهرت ملفات Lucide وDejaVu وبعض ملفات تراخيص numpy وMatplotlib. يلزم حصر كامل للـDLL/dylib/so والـplugins وإشعاراتها قبل التوزيع.

## مصادر أساسية

[1]: https://lucide.dev/license "Lucide License"
[2]: https://github.com/dejavu-fonts/dejavu-fonts/blob/master/LICENSE "DejaVu upstream license"
[3]: https://pyinstaller.org/en/stable/license.html "PyInstaller License"
[4]: https://doc.qt.io/qt-6/licensing.html "Qt 6 Licensing"
[5]: https://github.com/pyside/pyside-setup/blob/dev/README.pyside6.md "PySide6 upstream README"
[6]: https://www.gnu.org/licenses/lgpl-3.0.en.html "GNU Lesser General Public License version 3"
[7]: https://doc.qt.io/qtforpython-6/licenses.html "Qt for Python Third-Party Licenses"

## القرار

**يظل الإصدار المستقر محجوبًا.** تتطلب الإزالة: (أ) حسم مسار Qt/PySide6 وShiboken لكل وحدة أصلية مع مراجعة مختص؛ (ب) تأكيد سلسلة ملكية المواد التي رخصها المستخدم أو استبدال ما لا يمكن إثباته؛ (ج) تضمين الإشعارات وSBOM و../../../LICENSE المناسبة داخل الحزم الأربع وإعادة فحصها؛ و(د) قبول تفاعلي للحزم في بيئات نظيفة. لا ينسب هذا السجل للمستخدم تأليفًا أو ملكية لمجرد ورود الملف في الأرشيف أو تقديم بيانات ترخيصه.
