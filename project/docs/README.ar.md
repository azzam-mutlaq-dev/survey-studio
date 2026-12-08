<p align="center">
  <img src="../assets/branding/survey-studio-mark.png" alt="شعار Survey Studio" width="104">
</p>

<h1 align="center">Survey Studio</h1>

<p align="center"><strong>استكشف ملفات الاستبيان CSV، وراجع الإجابات، وحوّل النتائج المجمّعة إلى مخططات وتقارير.</strong><br>مساحة مكتبية ثنائية اللغة لتحليل وصفي عملي لبيانات الاستبيانات.</p>

<p align="center">
  <a href="https://github.com/azzam-mutlaq-dev/survey-studio/actions/workflows/quality.yml"><img alt="فحوص الجودة" src="https://github.com/azzam-mutlaq-dev/survey-studio/actions/workflows/quality.yml/badge.svg?branch=main"></a>
  <a href="https://github.com/azzam-mutlaq-dev/survey-studio/actions/workflows/codeql.yml"><img alt="CodeQL" src="https://github.com/azzam-mutlaq-dev/survey-studio/actions/workflows/codeql.yml/badge.svg?branch=main"></a>
  <a href="../../LICENSE"><img alt="رخصة MIT" src="https://img.shields.io/badge/License-MIT-6f42c1.svg"></a>
  <a href="../../CITATION.cff"><img alt="بيانات الاستشهاد" src="https://img.shields.io/badge/Citation-CFF%201.2.0-2878b5.svg"></a>
  <img alt="Python 3.10 أو أحدث" src="https://img.shields.io/badge/Python-3.10%2B-3776ab.svg">
  <img alt="PySide6" src="https://img.shields.io/badge/UI-PySide6-41cd52.svg">
</p>

<p align="center">
  <a href="../../README.md">English README</a> ·
  <a href="#المزايا">المزايا</a> ·
  <a href="#معرض-الصور">الصور</a> ·
  <a href="#التثبيت">التثبيت</a> ·
  <a href="README.md">فهرس التوثيق</a> ·
  <a href="../../.github/CONTRIBUTING.md">المساهمة</a> ·
  <a href="../../LICENSE">الترخيص</a>
</p>

<p align="center"><a href="../assets/readme/demo.mp4"><img src="../assets/readme/demo-thumbnail.png" alt="شاهد تسجيلًا حقيقيًا لجولة Survey Studio" width="900"></a></p>
<p align="center"><a href="../assets/readme/demo.mp4">فتح فيديو العرض المسجّل</a> · <a href="../assets/readme/demo-preview.gif">معاينة متحركة قصيرة</a></p>

> **حالة المشروع:** Survey Studio مشروع شيفرة مصدرية غير مُعلن إصدارًا مستقرًا. عند إعادة التحقق الحية في 9 ديسمبر 2026، بقي `main` عند `4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db`، وهو دمج PR #27. نجح [Quality run 47674224492](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47674224492) بوظائفه الاثنتي عشرة، كما نجح أحدث [CodeQL run 47854765556](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47854765556) على SHA نفسه. أما Quality ([46801136895](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46801136895)) وCodeQL ([46801136942](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/46801136942)) على `b8b768cdfb7002c44ce73e1f48d5bc42348e4d25` فهما سجل تاريخي أقدم. شملت Quality اختبارات آلية وبناء PyInstaller وفحوص بقاء العملية على Ubuntu وWindows وmacOS arm64 وmacOS Intel. بقيت عشرة PRs لـDependabot مفتوحة؛ ثلاث تحديثات نشطة تتعارض مع حد Python 3.10 المعلن رغم نجاح فحوص PR، ولا تثبت هذه النتائج إصدارًا مستقرًا أو مُثبّتًا أو توقيعًا وتوثيقًا من Apple أو قبولًا تفاعليًا كاملًا لكل إعداد مكتبي.

## نظرة عامة

Survey Studio تطبيق مكتبي بلغة Python لفتح إجابات الاستبيانات بصيغة CSV واستكشافها عبر جدول قابل للبحث، ومؤشرات موجزة، ومخططات مجمّعة، وملفات تصدير. هدفه التحليل الوصفي والاستكشاف العملي، وليس تصميم الاستبيانات أو التحليل السببي أو الاستدلال الإحصائي. يختار المستخدم الملف ويعالجه التطبيق ضمن سير العمل المحلي.

تضم الواجهة صفحتين: **نظرة عامة** للمؤشرات وإعداد المخطط، و**الاستجابات** لمعاينة قابلة للفرز والبحث للقراءة فقط. يحتوي المستودع على عينة خيالية من 60 صفًا لتجربة البرنامج دون بيانات مشاركين حقيقية.

## فيديو العرض

ملف MP4 تسجيل شاشة مدته 90 ثانية، بترميز H.264 ومعدل 24 إطارًا في الثانية، للتطبيق وهو يعمل على العينة الاصطناعية المرفقة. أبعاده 1380 × 880 بلا صوت. صورة GIF مقتطف مدته 8 ثوانٍ من التسجيل نفسه، والصورة الثابتة أعلاه إطار منه. توثق الوسائط ما ظهر فعلًا ولا توحي بقدرات غير معروضة.

## معرض الصور

التُقطت الصور التالية حديثًا من التطبيق العامل على سطح مكتب افتراضي بدقة 1920 × 1080. عُرضت العينة الخيالية المرفقة ما لم تكن الصورة لحالة خالية أو لمربع حوار. أبعاد لقطات التطبيق 1380 × 880؛ وصورة قائمة التصدير 1450 × 880 لتشمل قائمة Qt المفتوحة. لم تُستخدم سجلات شخصية.

### نظرة عامة على التطبيق

<a href="../assets/readme/screenshots/04-dashboard-english.png"><img src="../assets/readme/screenshots/04-dashboard-english.png" alt="لوحة Survey Studio بالإنجليزية، مع مؤشرات رضا مجمّعة ومخطط" width="900"></a>

تظهر اللوحة عدد الصفوف والأعمدة والقيم الناقصة والفئات الفريدة للحقول المحددة، ومتوسط ونطاق الحقل الرقمي، إلى جانب إعدادات المخطط ومعاينته.

### استيراد البيانات ومعاينتها

<a href="../assets/readme/screenshots/02-csv-import-dialog.png"><img src="../assets/readme/screenshots/02-csv-import-dialog.png" alt="مربع اختيار ملفات CSV المبني بعناصر Qt الذي يفتحه Survey Studio" width="900"></a>

<a href="../assets/readme/screenshots/03-data-preview-english.png"><img src="../assets/readme/screenshots/03-data-preview-english.png" alt="جدول استجابات بالإنجليزية يضم قيمًا خيالية عربية وإنجليزية" width="900"></a>

<a href="../assets/readme/screenshots/14-data-preview-arabic.png"><img src="../assets/readme/screenshots/14-data-preview-arabic.png" alt="جدول استجابات عربي باتجاه من اليمين إلى اليسار، ببيانات استبيان اصطناعية" width="900"></a>

يفتح زر الاستيراد مربع اختيار ملفات CSV. بعد التحميل، تعرض صفحة الاستجابات جدولًا للقراءة فقط؛ ويبحث حقل البحث في الصفوف المعروضة. سقف المعاينة 1,000 صف، بينما يُحمّل الملف كاملًا إلى الذاكرة.

### إعداد المخطط ومعرض الأنواع

تسمح إعدادات المخطط باختيار النوع وعمود الفئة X وعمود القيمة Y وطريقة التجميع واللون الأساسي. يمكن إخفاء اللوحة لتوسيع مساحة المخطط. تعرض لوحة التطبيق أعلاه مخطط الأعمدة الافتراضي؛ لذلك يعرض المعرض القابل للطي الأنواع الخمسة الأخرى دون تكرار اللقطة نفسها.

<details>
<summary>المخطط الدائري</summary>
<a href="../assets/readme/screenshots/06-chart-pie.png"><img src="../assets/readme/screenshots/06-chart-pie.png" alt="قيم الرضا المجمّعة في مخطط دائري" width="900"></a>
</details>

<details>
<summary>المخطط الحلقي</summary>
<a href="../assets/readme/screenshots/07-chart-donut.png"><img src="../assets/readme/screenshots/07-chart-donut.png" alt="قيم الرضا المجمّعة في مخطط حلقي" width="900"></a>
</details>

<details>
<summary>المخطط الخطي</summary>
<a href="../assets/readme/screenshots/08-chart-line.png"><img src="../assets/readme/screenshots/08-chart-line.png" alt="قيم مجمّعة معروضة في مخطط خطي" width="900"></a>
</details>

<details>
<summary>المدرج التكراري</summary>
<a href="../assets/readme/screenshots/09-chart-histogram.png"><img src="../assets/readme/screenshots/09-chart-histogram.png" alt="توزيع قيم الرضا الرقمية في مدرج تكراري" width="900"></a>
</details>

<details>
<summary>المخطط المبعثر</summary>
<a href="../assets/readme/screenshots/10-chart-scatter.png"><img src="../assets/readme/screenshots/10-chart-scatter.png" alt="مخطط مبعثر مبني من حقول الاستبيان المختارة" width="900"></a>
</details>

### العربية والإنجليزية والمظهر

<a href="../assets/readme/screenshots/11-dashboard-arabic.png"><img src="../assets/readme/screenshots/11-dashboard-arabic.png" alt="لوحة التطبيق بالعربية وباتجاه من اليمين إلى اليسار" width="900"></a>

<a href="../assets/readme/screenshots/12-dashboard-light-theme.png"><img src="../assets/readme/screenshots/12-dashboard-light-theme.png" alt="لوحة التطبيق الإنجليزية بالمظهر الفاتح" width="900"></a>

يبدّل زر اللغة الواجهة بين العربية باتجاه RTL والإنجليزية باتجاه LTR. كما يبدّل زر المظهر بين الوضعين الداكن والفاتح. تبقى بعض قيود استخراج النص وترتيب النص المختلط داخل PDF؛ راجع [القيود المعروفة](#القيود-المعروفة).

### التصدير والتقرير

<a href="../assets/readme/screenshots/13-export-menu.png"><img src="../assets/readme/screenshots/13-export-menu.png" alt="قائمة التصدير مع خيارات PNG وCSV وPDF" width="900"></a>

<a href="../assets/readme/exports/survey-analysis-page-1.png"><img src="../assets/readme/exports/survey-analysis-page-1.png" alt="الصفحة الأولى من تقرير PDF الفعلي الذي أنشأه التطبيق للعينة الخيالية" width="700"></a>

تعرض قائمة التصدير إجراءات حفظ المخطط PNG ونتائج التجميع CSV وإنشاء تقرير PDF. صورة التقرير ناتجة عن تحويل ملف PDF حقيقي أنشأه التطبيق أثناء جلسة الالتقاط. توجد ملفات المثال في [`project/assets/readme/exports/`](../assets/readme/exports/).

## المزايا

- استيراد CSV بترميزات UTF-8 وUTF-8 مع BOM وWindows-1256 وWindows-1252.
- التحقق من امتداد الملف والملفات الفارغة والسجلات التالفة والعناوين المكررة، وعرض رسالة مقروءة عند فشل التحميل.
- استنتاج أنواع أساسية للأعمدة: رقمي، نص/فئة، منطقي، وتاريخ/وقت.
- عرض ستة مؤشرات موجزة: عدد الصفوف، وعدد الأعمدة، والقيم الناقصة في X وY، والفئات الفريدة، ومتوسط العمود الرقمي ونطاقه.
- معاينة حتى 1,000 صف في جدول للقراءة فقط قابل للفرز، والبحث ضمن القيم المعروضة.
- تجميع قيم Y حسب X باستخدام **Count** أو **Sum** أو **Mean**.
- اختيار اللون الأساسي وإظهار لوحة إعدادات المخطط أو إخفاؤها.
- التبديل بين العربية والإنجليزية وبين المظهر الداكن والفاتح.
- تصدير المخطط PNG، ونتائج التحليل المجمّعة CSV بترميز UTF-8 مع BOM، أو تقرير وصفي PDF.
- تحييد أولي للنصوص الشبيهة بصيغ الجداول عند التصدير إلى CSV؛ قد تختلف الاستجابة باختلاف برنامج الجداول.

## أنواع المخططات

| النوع | السلوك الحالي |
| --- | --- |
| أعمدة | يعرض القيم المجمّعة؛ ويقصر الفئات على أعلى 12 مجموعة. |
| دائري | يعرض قيمًا مجمّعة غير سالبة، ويتطلب قيمة واحدة على الأقل أكبر من صفر. |
| حلقي | مخطط دائري مع الإجمالي في المركز، ويخضع لقيد القيم غير السالبة نفسه. |
| خطي | يعرض القيم المجمّعة ويحافظ على ترتيب الفئات؛ ويرتب تواريخ ISO الواضحة زمنيًا. |
| مدرج تكراري | يستخدم قيماً رقمية من حقل Y المحدد. |
| مبعثر | يستخدم أزواج X/Y الرقمية إن توفرت، ويدعم أيضًا X فئويًا مع Y رقمي. |

يرفض الدائري والحلقي القيم السالبة. تتطلب عمليات Sum وMean والمدرج التكراري قيمًا رقمية قابلة للاستخدام. تظهر أخطاء الإدخال أو الرسم في منطقة المخطط أو في نافذة تنبيه، ولا تُعرض بصفتها نتائج صحيحة.

## استيراد البيانات ومعالجتها

يفتح التطبيق ملف CSV يحدده المستخدم. يجرب ترميزات Unicode أولًا، ثم يوازن بين ترميزات عربية وغربية شائعة بحسب شواهد المحارف. يرفض السجلات غير المتسقة والعناوين المكررة بعد إزالة المسافات. تُعامل الخلايا الفارغة كقيم ناقصة، بينما لا تتحول تلقائيًا سلاسل مثل `NA` إلى قيم مفقودة.

يُحمّل الملف كاملًا إلى الذاكرة؛ ويقتصر سقف الجدول المرئي على 1,000 صف. يجري الاستيراد والملخص والتجميع والرسم على خيط الواجهة؛ وقد يتوقف تفاعل الواجهة مؤقتًا مع ملفات كبيرة جدًا.

## إمكانات التصدير

- **PNG:** حفظ المخطط المعروض حاليًا.
- **CSV:** حفظ نتائج التجميع حسب X وY بترميز UTF-8 مع BOM، مع تحييد دفاعي للنصوص الشبيهة بصيغ الجداول.
- **PDF:** إنشاء تقرير يضم المؤشرات والملخصات الوصفية والنتائج المجمّعة والمخطط الحالي عند توفره. تتحكم لغة الواجهة في تسميات التقرير واتجاه صفحته.

راجع المخرجات قبل مشاركتها؛ التصدير لا يخفي هوية البيانات ولا يتحقق من معناها.

## دعم العربية والإنجليزية

تترجم الواجهة التنقل وعناصر التحكم والتسميات واتجاه الجدول والنصوص المرتبطة بالمخططات، مع RTL للعربية وLTR للإنجليزية. يدعم تقرير PDF خطًا Unicode. قد يختلف تشكيل العربية وترتيب استخراج النص باختلاف قارئ PDF، خصوصًا في النص المختلط العربي واللاتيني وأسماء الملفات؛ راجع [دليل التطوير](guides/DEVELOPMENT.md) قبل الاعتماد على استخراج نص PDF.

## التقنيات

- Python 3.10 أو أحدث هو الحد الأدنى المعلن للتوافق. تستخدم مصفوفة CI
  الحالية Python 3.12؛ ولا تختبر Python 3.10.
- PySide6 / Qt للواجهة المكتبية وكتابة PDF
- pandas وNumPy للبيانات والجداول والملخصات
- Matplotlib للمخططات
- PyInstaller لبناء حزمة التطبيق ذات المجلد الواحد

قوائم الاعتماديات مفصولة في [`project/requirements.txt`](../requirements.txt) و[`project/requirements-dev.txt`](../requirements-dev.txt) و[`project/requirements-build.txt`](../requirements-build.txt).

## نظرة على البنية

يشغّل `project/main.py` الواجهة من `src.gui`. تنسق الواجهة الصفحات والاستيراد والمؤشرات وإعداد المخطط والتصدير. تتولى `src/processing.py` قراءة CSV واستنتاج أنواع الأعمدة والمؤشرات والتجميع. ينشئ `src/charts.py` الأشكال البيانية. تنفذ `src/file_handler.py` عمليات CSV وPNG وPDF، وتحسب `src/statistics.py` الإحصاءات الوصفية. توجد العناصر البصرية والثيمات القابلة لإعادة الاستخدام في `src/ui/`.

## بنية المستودع

```text
.
├── .github/                 # سير العمل وسياسات المساهمة
├── CITATION.cff             # بيانات الاستشهاد في جذر المستودع
├── LICENSE                  # إشعار MIT في الجذر
├── README.md                # التعريف الإنجليزي
└── project/
    ├── assets/              # أصول التطبيق ووسائط README
    │   └── readme/          # الصور والفيديو وGIF وملفات المثال
    ├── data/                # عينة CSV خيالية
    ├── docs/                # الأدلة وملاحظات الامتثال والتقارير
    ├── main.py
    ├── requirements*.txt
    ├── src/                 # وحدات التطبيق
    ├── tests/               # الاختبارات الآلية
    └── tools/               # أدوات البناء والجودة
```

## متطلبات النظام

- Python 3.10 أو أحدث لتشغيل المصدر، وبيئة مكتبية متوافقة مع Qt/PySide6.
- جلسة عرض رسومية متوافقة مع Qt للاستخدام التفاعلي.
- قد تحتاج بعض توزيعات Linux إلى مكتبات Qt/XCB للنظام؛ يثبت سير GitHub المطلوب لعدّاء Linux الخاص به وقد تختلف التوزيعات المحلية.

يمر سير GitHub حاليًا على Python 3.12 في عدّاءات Ubuntu وWindows وmacOS arm64 وmacOS Intel. الحد الأدنى الموثق للتوافق هو Python 3.10، لكنه ليس إصدار Python الذي تستخدمه مصفوفة CI الحالية. تسجل المصفوفة تشغيلًا آليًا ولا تمثل تعهدًا بدعم كل إصدار نظام أو خادم عرض أو تركيبة حزم أو إعداد مكتبي.

## التثبيت

نفّذ الأوامر من جذر المستودع؛ ملفات التطبيق داخل `project/`.

### Linux (Bash)

```bash
cd project
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

### macOS (Bash أو zsh)

```bash
cd project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

### Windows PowerShell

```powershell
Set-Location project
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python main.py
```

إذا منع PowerShell تفعيل البيئة، راجع [توثيق Python الرسمي لـvenv](https://docs.python.org/3/library/venv.html). تثبت هذه الخطوات التطبيق من المصدر؛ لا تنزل مُثبّتًا جاهزًا.

## التشغيل من المصدر

من مجلد `project/` نفّذ `python main.py`. اختر **استيراد CSV** وحدد ملفًا، ثم راجع المؤشرات وانتقل إلى **الاستجابات** للبحث والفرز في المعاينة. يتضمن [`project/data/sample_survey.csv`](../data/sample_survey.csv) بيانات خيالية فيها تسميات عربية وإنجليزية؛ راجع [`project/data/README.md`](../data/README.md).

## بناء التطبيق

ثبّت متطلبات البناء من `project/`:

```bash
cd project
python -m pip install -r requirements-build.txt
```

لإنشاء حزمة PyInstaller ذات مجلد واحد:

```bash
python -m PyInstaller --noconfirm --clean --windowed --onedir \
  --name SurveyStudio --exclude-module tkinter --exclude-module _tkinter \
  --add-data "data:data" --add-data "assets:assets" main.py
```

يستخدم Windows فاصلة منقوطة بين مصدر البيانات ووجهتها في `--add-data`، مثل `--add-data "data;data"`. لمحاولة البناء على macOS، نفّذ `./build_macos.sh` من مجلد `project/`. ينبغي البناء والقبول على النظام والمعمارية المستهدفين. لا يوجد مُثبّت منشور أو إصدار ثنائي ثابت أو موقع من Apple حاليًا.

## تشغيل الاختبارات

أوامر Bash التالية مشتركة بين Linux وmacOS. من `project/` فعّل البيئة الافتراضية المنشأة أعلاه، وثبّت متطلبات التطوير، ثم شغّل الفحوص الأساسية المستخدمة في CI:

```bash
cd project
python -m pip install -r requirements-dev.txt
QT_QPA_PLATFORM=offscreen coverage run --branch -m pytest -v
coverage report --show-missing
ruff check --select E4,E9,F .
bandit -r src -f txt
python tools/check_secrets.py
pip-audit -r requirements.txt
pip-audit -r requirements-dev.txt
pip-audit -r requirements-build.txt
cd .. && cffconvert --validate
```

في Windows PowerShell، نفّذ الأوامر التالية من `project/` بعد تفعيل البيئة الافتراضية:

```powershell
python -m pip install -r requirements-dev.txt
$env:QT_QPA_PLATFORM = "offscreen"
coverage run --branch -m pytest -v
coverage report --show-missing
ruff check --select E4,E9,F .
bandit -r src -f txt
python tools/check_secrets.py
pip-audit -r requirements.txt
pip-audit -r requirements-dev.txt
pip-audit -r requirements-build.txt
Set-Location ..
cffconvert --validate
Remove-Item Env:QT_QPA_PLATFORM
```

في إعادة التحقق الحية بتاريخ 9 ديسمبر 2026، بقي `main` عند `4ea73cfee4ab6ab5a79730d746e1e67a8a2b90db`، ونجح [Quality رقم 47674224492](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47674224492) و[أحدث CodeQL رقم 47854765556](https://github.com/azzam-mutlaq-dev/survey-studio/actions/runs/47854765556) على هذا الرأس نفسه. اكتملت وظائف Quality الاثنتا عشرة، وتشمل الاختبارات وبناء PyInstaller وفحص بقاء التطبيق 10 ثوانٍ بعد فك الحزمة على Ubuntu وWindows وmacOS arm64 وmacOS Intel باستخدام Python 3.12. هذا دليل آلي على الرأس المحدد، وليس اختبار قبول تفاعليًا أصليًا كاملًا. لم تُنفذ يدويًا أوامر التثبيت الواردة في README على macOS أو Windows.

## مثال لسير عمل

1. شغّل البرنامج واختر **استيراد CSV**.
2. افتح العينة الخيالية `project/data/sample_survey.csv`.
3. راجع المؤشرات، وافتح **الاستجابات** للبحث أو فرز المعاينة.
4. في **نظرة عامة** اختر فئة لمحور X وحقلًا رقميًا لمحور Y.
5. اختر **Count** أو **Sum** أو **Mean**، ثم نوعًا من المخططات الستة واللون الأساسي.
6. صدّر المخطط PNG أو النتائج المجمّعة CSV أو تقرير PDF وصفيًا.

## التوثيق

- [فهرس الوثائق](README.md)
- [دليل التطوير والتحقق](guides/DEVELOPMENT.md)
- [ملاحظات اختبار macOS](guides/MACOS-TESTING.ar.md)
- [خارطة الطريق](project/ROADMAP.md)
- [تقرير الجودة](reports/QUALITY-REPORT.md)
- [تقرير وسائط README وفحوصها](README-QUALITY-REPORT.md)
- [إشعارات الأطراف الثالثة](compliance/THIRD_PARTY_NOTICES.md)
- [README الإنجليزية](../../README.md)

## خارطة الطريق

تُعد [خارطة الطريق](project/ROADMAP.md) المرجع للعمل المخطط وعوائق الإصدار. العناصر الواردة فيها خطط وليست وظائف متاحة. لا توجد نسخة مستقرة أو إصدار منشور لـSurvey Studio حاليًا.

## القيود المعروفة

- يقتصر البرنامج على الاستكشاف الوصفي؛ ولا يقدم إرشادًا لتصميم الاستبيان أو تحليلًا استدلاليًا.
- يحتفظ بكامل CSV في الذاكرة، ويجري المعالجة والرسم على خيط الواجهة.
- يعرض الجدول حتى 1,000 صف، مع تحميل جميع الصفوف.
- يتطلب الدائري والحلقي قيمًا مجمعة غير سالبة؛ وتتطلب عمليات عدة بيانات رقمية.
- قد لا يحافظ استخراج نص PDF على دقة ترتيب النص العربي واللاتيني، حتى إذا بدت الصفحة المرئية مقروءة.
- قد تختلف مربعات حوار النظام وسلوك Qt بين بيئات سطح المكتب. لا يغطي CI جميع سيناريوهات التفاعل الأصلي أو إمكانية الوصول.
- نطاقات الاعتماديات معلنة دون ملف قفل يعيد بناء إصدار ثابت. حزم PyInstaller الحالية لأغراض QA ولا تُعد مهيأة للتوزيع.

## الأمان

تعامل مع ملفات الاستبيان باعتبارها بيانات مستخدم. استخدم بيانات اصطناعية في بلاغات الأعطال العامة، ولا ترفع سجلات شخصية أو سرية. لا يوثق مسار الشيفرة ميزة رفع إلى خدمة سحابية؛ ولا يشكل ذلك ضمانًا لسلوك جميع الاعتماديات أو نظام التشغيل. راجع [سياسة الأمن](../../.github/SECURITY.md) للإبلاغ عن الثغرات. لم يخضع المشروع لتدقيق أمني مهني.

## المساهمة

اقرأ [سياسة المساهمة](../../.github/CONTRIBUTING.md) و[دليل التطوير](guides/DEVELOPMENT.md) و[عناصر خارطة الطريق المفتوحة](project/ROADMAP.md). اجعل التغيير محددًا وأضف الاختبارات أو حدّثها. عند تغيير الواجهة، أرفق لقطة حقيقية من التطبيق باستخدام بيانات اصطناعية ووثّق منشأها.

## الترخيص

يضم المستودع [نص MIT](../../LICENSE) الذي قدمه المستخدم. وجود النص موثق، أما ملكية المشروع وصلاحية ترخيص كامل محتواه فلم تتحققا بصورة مستقلة. لا يحل إشعار MIT محل تراخيص أو إشعارات الأصول والبرمجيات الخارجية.

## إشعارات الأطراف الثالثة

راجع [إشعارات الأطراف الثالثة](compliance/THIRD_PARTY_NOTICES.md) و[سجل تراخيص الأصول](reports/ASSET-LICENSE-REGISTER.md) و`project/assets/icons/LUCIDE-LICENSE.txt`. ما زالت التزامات إعادة توزيع Qt/PySide6 لحزمة مستقبلية بحاجة إلى مراجعة؛ حزمة CI ليست إصدارًا جاهزًا للتوزيع.

## الاستشهاد

توجد بيانات الاستشهاد في [`CITATION.cff`](../../CITATION.cff). عند الاستشهاد بالمشروع، استخدم القيم المسجلة فيه. لم يجر تحقق مستقل من الهوية أو الصلاحية.

```bibtex
@software{survey_studio,
  title   = {Survey Studio},
  author  = {Saeed, Azzam Mutlaq Nasser},
  year    = {2026},
  url     = {https://github.com/azzam-mutlaq-dev/survey-studio}
}
```

## الشكر

يعتمد Survey Studio على Python وQt for Python/PySide6 وpandas وNumPy وMatplotlib وPyInstaller وأيقونات SVG من Lucide. تبقى تراخيص وإشعارات أصحاب هذه المشاريع واجبة؛ راجع وثائق الأطراف الثالثة في المستودع.

## المؤلف

تسمي بيانات الاستشهاد المقدمة للمستودع Azzam Mutlaq Nasser Saeed مؤلفًا للمشروع. هذا الإسناد ينقل بيانات المستودع ولا يمثل تحققًا مستقلاً من الهوية أو الحقوق.
