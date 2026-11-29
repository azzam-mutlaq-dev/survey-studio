# مراجعة تراخيص Qt وPySide6 — Survey Studio

**الحالة: غير محسوم؛ حاجز إصدار مستقر.** هذا تقرير تقني عن الأدلة المتاحة، وليس رأيًا قانونيًا ولا إعلانًا بالامتثال.

## جرد المكونات

ملف المتطلبات يحدد `PySide6>=6.7,<7`، ولا يثبت نسخة واحدة للتوزيع. جرد SBOM الحالي يسجل PySide6 وPySide6_Essentials وPySide6_Addons وShiboken 6.12.0، وPySide6_Pdf وPySide6_WebEngine 6.12.0.140. هذه ميتاداتا لبيئة QA Linux ذات 69 مكونًا، وليست إثباتًا بأن كل وحدة دخلت كل حزمة مجمدة. نسخة PySide6 الظاهرة في جرد QA هي 6.12.0. لا توجد lockfile توحّد الحل عبر المنصات.

| العنصر | الدليل/الإصدار المتاح | ميتاداتا الترخيص | حالة التحقق للتوزيع |
|---|---|---|---|
| PySide6 bindings | SBOM بيئة Linux: 6.12.0 | `LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only` في بيانات الحزمة؛ يشرح المشروع upstream خيارات LGPLv3/GPL/commercial [1] [2] | الخيار الذي اختير لهذا التطبيق غير موثق؛ غير محسوم |
| PySide6_Essentials وPySide6_Addons | SBOM: 6.12.0 | بدائل LGPL/GPL نفسها في الميتاداتا [2] | يلزم جرد كل وحدة وملفاتها الأصلية ضمن كل حزمة |
| Shiboken6 | SBOM: 6.12.0 | الميتاداتا تعرض بدائل LGPL/GPL [2] | يلزم تحديد المكتبات الأصلية التابعة وشروطها وإشعاراتها |
| PySide6_Pdf وPySide6_WebEngine | SBOM: 6.12.0.140 | مذكوران في جرد QA، لا يثبت ذلك وجودهما في حزم النظام الأربعة [2] [3] | يجب إثبات إدخالهما أو استبعادهما من كل artifact |
| Qt runtime/modules/plugins | فحص حزم QA أظهر مكونات Qt أصلية وإضافات منصة؛ انظر تقرير القبول. أسماء المكتبات وحدها لا تعين ترخيص كل module أو أصل تابع | ترخيص Qt يختلف بين المكونات والوحدات، وبعض الوحدات لها شروط إضافية أو مسارات مختلفة [1] [3] | الجرد الثنائي الكامل وربطه بالنسخ والتراخيص ناقص |
| PyInstaller | SBOM بيئة QA: 6.22.3 | GPL-2.0-only في metadata، مع استثناء خاص بمحمّل PyInstaller موثق upstream [4] | الاستثناء خاص بـPyInstaller ولا يحدد شروط Qt أو الاعتماديات الأخرى؛ لم يثبت اكتمال إشعارات bootloader في الحزم |
| pandas وNumPy وMatplotlib | متطلبات runtime بنطاقات غير مثبتة؛ QA SBOM يسجل pandas 2.3.3 وNumPy 2.5.5 وMatplotlib 3.11.2 | تراخيص/إشعارات متعددة ضمن المكونات التابعة؛ metadata وحدها ليست بديلاً عن جرد الملفات المنقولة | يلزم SBOM لكل حزمة وإشعارات التبعيات الأصلية |

تم توثيق وحدات Qt والملفات الأصلية التي ظهرت في الحزم التي فُحصت، ومنها QtCore وQtGui وQtWidgets وQtPdf وQtQml/Quick وQtSvg وQtVirtualKeyboard وإضافات المنصات. لا ينبغي اعتبار هذا قائمة كاملة أو قائمة مكونات موثقة لكل نظام قبل مقارنة artifacts الخاصة بالتشغيل الحالي، وتحليل الاعتمادات الديناميكية والإضافات التابعة. جرد SBOM Linux لا يشمل المكتبات النظامية الخارجية ولا يثبت ما ضمته ملفات macOS وWindows.

## نموذج التوزيع وPyInstaller

إعداد البناء ينشئ مجلد تطبيق one-folder من PyInstaller. هذا يصف شكل الحزمة فقط. وثائق PyInstaller تصف طريقة التشغيل والتجميع؛ ولا تثبت بذاتها إمكانية استبدال Qt أو إعادة ربط التطبيق بمكتبة معدلة، ولا طريقة تحميل التطبيق لتلك المكتبة بعد التعديل [4] [5]. لذلك يلزم فحص عملي لمسار إعادة الربط المناسب لكل نظام، أو وثائق/ترتيب تقني بديل ينطبق على خيار الترخيص المختار.

التزامات LGPLv3 في النص الأصلي مشروطة بطريقة تكوين العمل المشترك وطريقة توزيعه. يتضمن §4 متطلبات إشعار الترخيص ونسخه في حالات منطبقة، وخيارات منها معلومات تسمح بإعادة الربط مع نسخة معدلة من المكتبة، مع شروط إضافية عند انطباقها. لا يمكن استنتاج أن حزمة PyInstaller الحالية تحقق هذه الشروط من مجرد وجود ملفات DLL أو dylib أو `.so` [6]. GPLv2 وGPLv3 لهما نصوص والتزامات مستقلة؛ لا يجوز تطبيق ملخص LGPL عليها [7] [8].

يذكر Qt أن الترخيص يختلف بحسب الوحدة وإصدار Qt، وأن بعض الوحدات لا تتاح لمستخدمي المصدر المفتوح إلا تحت GPL؛ كما أن بعض المكونات الخارجية تبقى خاضعة لشروط upstream، ويشمل QtWebEngine مكونات Chromium ذات تراخيص متعددة [1] [3]. يلزم تثبيت قائمة الوحدات والنسخ الفعلية، ثم تحديد المسار المختار لكل مكوّن قبل اتخاذ قرار توزيع.

## الإشعارات والمصدر وإعادة الربط

فحص artifacts المؤقتة السابقة لم يجد `../compliance/THIRD_PARTY_NOTICES.md` أو `../compliance/SBOM.cdx.json` أو `../../../LICENSE` في جذر مجلد التطبيق، ولم يجد نسخة المشروع من إشعار DejaVu. ظهر إشعار Lucide وإشعار DejaVu الذي يورده Matplotlib. هذا لا يثبت غياب كل إشعار من كل مكان داخل الحزمة، لكنه يعني أن ملفات الإشعارات المطلوبة للمشروع لم يُثبت وصولها إلى الموزع النهائي. يجب إعادة فحص حزم التشغيل الحالي ومراجعة المحتويات الثنائية مباشرة قبل أي توزيع.

قبل الإصدار يجب إعداد لكل منصة: جرد مكونات/نسخ دقيق يضم bindings وShiboken وQt modules/plugins والمكتبات الأصلية التابعة؛ اختيار موثق لمسار LGPL/GPL أو ترخيص تجاري صالح؛ إشعار Qt ونسخة النصوص المطلوبة وإشعارات الطرف الثالث؛ وآلية مصدر أو إعادة ربط قابلة للاستخدام مع تعليمات عملية واختبار استبدال/تحميل حيث يقتضي المسار المختار. قد تفرض GPL أو شروط وحدة معينة نتيجة مختلفة، ولذلك يلزم حسمها من مختص الترخيص قبل النشر [1] [6] [7] [8].

## اعتبارات المنصات

| المنصة | ما ثبت في بناء CI | ما لم يثبت بعد |
|---|---|---|
| Linux x86_64 | بناء PyInstaller وفحص بقاء العملية نجحا على runner Linux. إعداد smoke يثبت مجموعة مكتبات نظامية، منها EGL وXCB وXKB. وثائق Qt تنبه إلى أن `ldd` على الملف التنفيذي وحده لا يكشف جميع اعتماديات plugins، وأن متطلبات runtime تختلف [9] [10]. | لا قبول على توزيعة نظيفة للمستخدم؛ لا جرد كامل للمكتبات التي لا يوردها التطبيق أو لخطة دعمها؛ ولا اختبار إعادة ربط.
| Windows x64 | بناء one-folder وبقاء العملية نجحا على runner Windows؛ فحص سابق للحزمة رصد plugin منصة Windows. توثيق Qt يشرح نشر plugins/runtime على Windows [11]. | لا تثبيت/واجهة تفاعلية على جهاز مستخدم؛ لا جرد اعتماديات DLL كامل ولا اختبار استبدال مكتبة.
| macOS arm64 | بناء one-folder وبقاء العملية نجحا على runner macOS arm64؛ فحص سابق رصد plugin Cocoa. وثائق Qt تغطي نشر application bundle على macOS [12]. | لا قبول على جهاز Apple Silicon نظيف، ولا توثيق توقيع/توثيق notarization للمرشح. Apple تشرح متطلبات notarization للنشر خارج المتجر [13].
| macOS Intel x64 | بناء one-folder وبقاء العملية نجحا على runner Intel macOS؛ فحص سابق رصد plugin Cocoa. | لا قبول على جهاز Intel نظيف ولا دليل notarization/التوقيع أو إعادة الربط.

## أسئلة عالقة والتوصية الفنية

لا يثبت الدليل المتاح: أي خيار ترخيص اختير فعليًا؛ القائمة الدقيقة لكل Qt module وnative library في كل artifact؛ كفاية الإشعارات؛ إتاحة source/relinking أو مسار بديل؛ جاهزية كل مكوّن PyInstaller لإعادة التوزيع بالطريقة المختارة؛ أو صحة سلطة الترخيص للمواد المنسوبة إلى صاحب المشروع. المطلوب أن يختار صاحب الحق والمسؤول عن الإصدار المسار المقصود، ويقدم المختص مراجعة لكل إصدار ووحدة ومكوّن، ثم يرفق الفريق أدلة المصدر/إعادة الربط والإشعارات ويعيد بناء وفحص الحزم الأربع.

**التوصية:** إبقاء القرار `NOT READY FOR STABLE RELEASE`. لا يكفي إدراج `../../../LICENSE` الخاص بالمشروع أو ميتاداتا SBOM لإغلاق هذه البوابة. لا يتضمن هذا التقرير استنتاجًا قانونيًا نهائيًا.

## References

[1]: https://doc.qt.io/qt-6/licensing.html "Qt 6 Licensing"
[2]: https://github.com/pyside/pyside-setup/blob/dev/README.pyside6.md "PySide6 upstream README"
[3]: https://doc.qt.io/qtforpython-6/licenses.html "Qt for Python Third-Party Licenses"
[4]: https://pyinstaller.org/en/stable/license.html "PyInstaller License"
[5]: https://pyinstaller.org/en/stable/operating-mode.html "PyInstaller Operating Modes"
[6]: https://www.gnu.org/licenses/lgpl-3.0.en.html "GNU Lesser General Public License version 3"
[7]: https://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html "GNU General Public License version 2"
[8]: https://www.gnu.org/licenses/gpl-3.0.en.html "GNU General Public License version 3"
[9]: https://doc.qt.io/qt-6/linux-deployment.html "Qt for Linux Deployment"
[10]: https://doc.qt.io/qt-6/linux-requirements.html "Qt for Linux Requirements"
[11]: https://doc.qt.io/qt-6/windows-deployment.html "Qt for Windows Deployment"
[12]: https://doc.qt.io/qt-6/macos-deployment.html "Qt for macOS Deployment"
[13]: https://developer.apple.com/documentation/security/notarizing-macos-software-before-distribution "Notarizing macOS Software Before Distribution"
