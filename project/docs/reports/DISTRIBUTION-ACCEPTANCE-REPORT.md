# تقرير قبول التوزيع — Survey Studio

**مرشح التحقق:** `2988bcd4ee292d5e5b4cfb03da6b3ff6945be0b7`، الفرع `main`، المستودع العام `azzam-mutlaq-dev/survey-studio`. **Quality:** [46112969353](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46112969353). **CodeQL:** [46112969351](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46112969351). أنهت الوظائف الاثنتا عشرة لـQuality وAnalyze Python بنجاح. بُنيت حزم PyInstaller المؤقتة للأهداف الأربعة، واجتاز كل ملف فحص بقاء عملية قصيرًا على runner مستضاف منفصل.

هذا ليس اختبار قبول مستخدم كاملًا. اختبار smoke يشغّل التطبيق في بيئة CI headless ويتحقق من بقائه حيًا عشر ثوانٍ؛ لا يتحقق من جاهزية الواجهة أو تفاعلها أو عمل التصدير من الحزمة. اختبارات المصدر واختبارات PDF لا تثبت قبولًا تفاعليًا للحزمة المجمدة. GitHub hosted runners هي بيئات CI وليست أجهزة مستخدمين، ولا نزعم إجراء اختبار على جهاز مادي. توثيق GitHub يصف runners كبيئات مستضافة لا كأجهزة مستخدم نهائية [1].

## نتائج المصفوفة

كل نتيجة أدناه تخص اختبار الحزمة المجمدة. `PASS` يعني وجود دليل خاص بالمرشح. `BLOCKED` يعني أن هذا الاختبار لم ينفذ على الحزمة أو أن دليل القبول المطلوب غير متاح. لم يسجل `FAIL` نتيجة اختبار تفاعلي، إذ لم يُنفذ ذلك الاختبار؛ عدم الاختبار ليس نجاحًا ولا فشلًا.

### Linux x86_64 — `ubuntu-latest`

| البند | الحالة | الدليل أو الحد |
|---|---|---|
| بناء الحزمة | PASS | `PyInstaller package (ubuntu-latest)` في Quality 46112969353. ملف QA: artifact 15251030356، ليس Release. |
| SHA-256 | PASS (بصمة artifact QA) | `065534cacde76bde5054e71f57cf158e285c3bfe2abfdf6680edf3464726fd18` لحزمة tar.gz المنزلة من artifact 15251030356. ليست بصمة إصدار مستقر. |
| استخراج وبدء العملية | PASS، بحدود | `Fresh-runner process-survival check (ubuntu-latest)` نجح على runner جديدة وبقيت العملية 10 ثوانٍ. |
| متطلبات النظام الخارجية | BLOCKED | قبل smoke ثُبتت يدويًا `libegl1` و`libxcb-cursor0` و`libxcb-image0` و`libxcb-keysyms1` و`libxcb-icccm4` و`libxcb-render-util0` و`libxcb-xinerama0` و`libxcb-xkb1` و`libxkbcommon-x11-0`. لا يثبت ذلك عمل الحزمة من دونها ولا يغطي توزيعات Linux الأخرى. |
| فتح الواجهة وإغلاقها تفاعليًا | BLOCKED | smoke headless لا يثبت تفاعل نافذة المستخدم أو إغلاقها. |
| استيراد CSV عربي/إنجليزي ومعاينة البيانات والإحصاءات | BLOCKED | لم تختبر هذه الوظائف من داخل الحزمة المجمدة. |
| إنشاء المخططات الستة | BLOCKED | لا توجد أدلة قبول تفاعلي للرسوم داخل الحزمة. |
| تصدير PNG وCSV وPDF وفتح الملفات والتحقق من المحتوى | BLOCKED | اختبارات المصدر/PDF لا تعادل تنفيذ التصدير وفتح نواتجه من التطبيق المجمد. |
| RTL/LTR والعربية/الإنجليزية وأسماء الملفات العربية/المختلطة | BLOCKED | لم تفحص الواجهة المجمدة لهذه الحالات على هذا النظام. |
| الملفات غير الصالحة ورسائل الأخطاء | BLOCKED | لا سجل اختبار تفاعلي للحزمة. |
| أدلة القبول | BLOCKED جزئيًا | سجلات Actions تثبت البناء وبدء العملية فقط؛ لا لقطات قبول تفاعلي أو سجلات تصدير للحزمة. |

### Windows x64 — `windows-latest`

| البند | الحالة | الدليل أو الحد |
|---|---|---|
| بناء الحزمة | PASS | `PyInstaller package (windows-latest)` في Quality 46112969353. ملف QA: artifact 15250063348، ليس Release. |
| SHA-256 | PASS (بصمة artifact QA) | `b0ca02a8437887e9430986bec3f4cee9f5878116325655dcf518c7f5183e21e2` لحزمة tar.gz المنزلة من artifact 15250063348. ليست بصمة إصدار مستقر. |
| استخراج وبدء العملية | PASS، بحدود | `Fresh-runner process-survival check (windows-latest)` نجح لمدة 10 ثوانٍ على runner جديدة. |
| متطلبات النظام الخارجية | BLOCKED | لم يقدم الاختبار مصفوفة اعتماديات Windows نظيفة أو تثبيت مستخدم. يجب فحص runtime/plugin والدعم لكل إصدار Windows مستهدف؛ توثيق Qt يشرح نشرها دون أن يثبت حالة هذه الحزمة [2]. |
| فتح الواجهة وإغلاقها تفاعليًا | BLOCKED | لا محاكاة لمستخدم ولا اختبار نافذة بالماوس/لوحة المفاتيح. |
| استيراد CSV عربي/إنجليزي ومعاينة البيانات والإحصاءات | BLOCKED | لم تختبر من ملف الحزمة المجمدة. |
| إنشاء المخططات الستة | BLOCKED | لا دليل تشغيل تفاعلي لهذه الرسوم في الحزمة. |
| تصدير PNG وCSV وPDF وفتح الملفات والتحقق من المحتوى | BLOCKED | لم تُنشأ وتُفتح هذه المخرجات من التطبيق المجمد ضمن smoke. |
| RTL/LTR والعربية/الإنجليزية وأسماء الملفات العربية/المختلطة | BLOCKED | لا يوجد فحص واجهة للحزمة على Windows. |
| الملفات غير الصالحة ورسائل الأخطاء | BLOCKED | لم تختبر على الحزمة. |
| أدلة القبول | BLOCKED جزئيًا | متاح سجل CI للبناء والبقاء فقط؛ لا لقطات أو آثار قبول UI/export. |

### macOS Apple Silicon arm64 — `macos-latest`

| البند | الحالة | الدليل أو الحد |
|---|---|---|
| بناء الحزمة | PASS | `PyInstaller package (macos-latest)` في Quality 46112969353. ملف QA: artifact 15250746880، ليس Release. |
| SHA-256 | PASS (بصمة artifact QA) | `2d90cb391e227a3cb697a4facbf0dbd656d1c08823b6dbd5b1c8d6e47c70f37d` لحزمة tar.gz المنزلة من artifact 15250746880. ليست بصمة إصدار مستقر. |
| استخراج وبدء العملية | PASS، بحدود | `Fresh-runner process-survival check (macos-latest)` نجح لمدة 10 ثوانٍ على runner arm64 مستضافة. |
| متطلبات النظام الخارجية | BLOCKED | لا قبول على حساب macOS مستخدم نظيف ولا قائمة اعتماديات خارجية مكتملة. |
| فتح الواجهة وإغلاقها تفاعليًا | BLOCKED | smoke headless وليس قبول macOS UI. |
| استيراد CSV عربي/إنجليزي ومعاينة البيانات والإحصاءات | BLOCKED | لم تختبر من الحزمة المجمدة. |
| إنشاء المخططات الستة | BLOCKED | لا دليل تفاعلي للرسوم داخل الحزمة. |
| تصدير PNG وCSV وPDF وفتح الملفات والتحقق من المحتوى | BLOCKED | لا يوجد تنفيذ لهذه السلسلة من التطبيق المجمد في run. |
| RTL/LTR والعربية/الإنجليزية وأسماء الملفات العربية/المختلطة | BLOCKED | لم تختبر الواجهة المجمدة على جهاز Apple Silicon للمستخدم. |
| الملفات غير الصالحة ورسائل الأخطاء | BLOCKED | لا اختبار حزمة. |
| التوقيع وnotarization والأدلة | BLOCKED | لم يقدم run دليل توقيع/توثيق notarization. Apple تنشر متطلبات منفصلة للنشر خارج متجرها [3]. |

### macOS Intel x64 — `macos-15-intel`

| البند | الحالة | الدليل أو الحد |
|---|---|---|
| بناء الحزمة | PASS | `PyInstaller package (macos-15-intel)` في Quality 46112969353. ملف QA: artifact 15250651335، ليس Release. |
| SHA-256 | PASS (بصمة artifact QA) | `b3d8d3c78475865870e4f62d4c01928d06b4451e7e6996f4cc83a6579c9e3d8b` لحزمة tar.gz المنزلة من artifact 15250651335. ليست بصمة إصدار مستقر. |
| استخراج وبدء العملية | PASS، بحدود | `Fresh-runner process-survival check (macos-15-intel)` نجح لمدة 10 ثوانٍ على runner Intel مستضافة. |
| متطلبات النظام الخارجية | BLOCKED | لا توجد تجربة على تثبيت macOS نظيف للمستخدم أو جرد اعتماديات كامل. |
| فتح الواجهة وإغلاقها تفاعليًا | BLOCKED | لا يوجد اختبار تفاعلي للحزمة. |
| استيراد CSV عربي/إنجليزي ومعاينة البيانات والإحصاءات | BLOCKED | لم تختبر من الحزمة المجمدة. |
| إنشاء المخططات الستة | BLOCKED | لا دليل تفاعلي للرسوم. |
| تصدير PNG وCSV وPDF وفتح الملفات والتحقق من المحتوى | BLOCKED | لا سلسلة تصدير وفحص ملفات من الحزمة. |
| RTL/LTR والعربية/الإنجليزية وأسماء الملفات العربية/المختلطة | BLOCKED | لا اختبار تفاعلي للحزمة. |
| الملفات غير الصالحة ورسائل الأخطاء | BLOCKED | لم تختبر على الحزمة. |
| التوقيع وnotarization والأدلة | BLOCKED | لا دليل توقيع/توثيق notarization لهذا المرشح. |

## معنى الدليل وحدوده

نجاح Quality وCodeQL يؤكد أن CI انتهى بنجاح على commit المرشح، وأن كل فحوص lint وBandit وفحص الأسرار وCFF وpip-audit والاختبارات وبناء الحزم وفحوص بقاء العملية انتهت دون إخفاق. نُزلت ملفات tar.gz الأربعة من تشغيل المرشح، وفُحصت قراءتها كأرشيفات وحُسبت بصماتها. لا تحول هذه النتائج smoke إلى اختبار قبول كامل، ولا تثبت استقلال حزمة Linux عن مكتبات النظام التي ثُبتت صراحة. أظهر فحص الأرشيفات وجود Lucide وDejaVu وإشعارات بعض المكونات، لكنه لم يجد ملف `../compliance/THIRD_PARTY_NOTICES.md` أو `../compliance/SBOM.cdx.json` أو ملف المشروع `../../../LICENSE` ضمن الحزم الأربع. لذلك تعد البصمات أدلة QA فقط، وتظل الحزم غير صالحة للنشر إلى أن تضاف الإشعارات وSBOM ويعاد البناء والفحص. لا تُخفى تحذيرات Matplotlib/Qt: ظهر `DeprecationWarning` عن `AA_UseHighDpiPixmaps` في سجلات الاختبارات على الأنظمة الأربعة. لم يظهر تحذير Action الخاص بـNode.js 20 بعد تثبيت الإجراءات على SHA، لكن ظهرت تحذيرات Node `Buffer()` القديمة ضمن `download-artifact` في فحوص الدخان؛ تُسجل ولا تُعد فشلًا بحد ذاتها.

القبول التفاعلي يتطلب نسخة كل نظام داخل بيئة مستخدم نظيفة مناسبة، مع تسجيل إصدار نظام التشغيل، المتطلبات المثبتة، سجل تشغيل، لقطات للواجهة، ملفات CSV الاختبارية ونتائج فتح المخرجات، وأدلة أخطاء/تعافٍ. لا يجوز ترقية أي `BLOCKED` إلى `PASS` من دون ذلك. وثائق نشر Qt لكل نظام تساعد على تخطيط هذه الاختبارات لكنها لا تشهد على قبول هذا المرشح [2] [4] [5].

## References

[1]: https://docs.github.com/en/actions/reference/runners/github-hosted-runners "GitHub-hosted runners reference"
[2]: https://doc.qt.io/qt-6/windows-deployment.html "Qt for Windows Deployment"
[3]: https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution "Notarizing macOS Software Before Distribution"
[4]: https://doc.qt.io/qt-6/linux-deployment.html "Qt for Linux Deployment"
[5]: https://doc.qt.io/qt-6/macos-deployment.html "Qt for macOS Deployment"

## بصمات ملفات QA المؤقتة

| النظام | Action artifact | ملف الحزمة | SHA-256 |
|---|---:|---|---|
| Linux x86_64 | 15251030356 | `survey-studio-package.tar.gz` | `065534cacde76bde5054e71f57cf158e285c3bfe2abfdf6680edf3464726fd18` |
| Windows x64 | 15250063348 | `survey-studio-package.tar.gz` | `b0ca02a8437887e9430986bec3f4cee9f5878116325655dcf518c7f5183e21e2` |
| macOS arm64 | 15250746880 | `survey-studio-package.tar.gz` | `2d90cb391e227a3cb697a4facbf0dbd656d1c08823b6dbd5b1c8d6e47c70f37d` |
| macOS Intel x64 | 15250651335 | `survey-studio-package.tar.gz` | `b3d8d3c78475865870e4f62d4c01928d06b4451e7e6996f4cc83a6579c9e3d8b` |

تخص هذه القيم الملفات المنزلة وفُحصت محليًا في بيئة QA. ليست ملفات موقعة من ناشر، ولا مرفقات إصدار Stable، ولا تثبت مطابقة مستقبلية للملف إلا بمقارنة البصمة نفسها.
