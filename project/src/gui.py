"""PySide6 desktop dashboard with bilingual navigation and responsive charts."""
from pathlib import Path
import os
import sys
import pandas as pd

from PySide6.QtCore import QEasingCurve, QPropertyAnimation, Qt
from PySide6.QtGui import QFont, QIcon, QPixmap
from PySide6.QtWidgets import (
    QApplication, QFileDialog, QGraphicsOpacityEffect,
    QHBoxLayout, QLabel, QMainWindow, QMessageBox, QStackedWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget, QGridLayout,
    QSplitter, QAbstractItemView, QToolButton, QLineEdit,
    QHeaderView,
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg, NavigationToolbar2QT
from src import file_handler
from src.charts import COLORS, chart_figure
from src.localization import STRINGS
from src.processing import column_types, overview
from src.ui.theme import TOKENS, add_card_shadow, apply_theme
from src.ui.components import (AmbientBackground, GlassButton, GlassColorPicker, GlassComboBox,
                               GlassMenu, GlassMenuButton, GlassPanel)


def _asset_path(relative):
    """Resolve bundled assets in source runs and PyInstaller app bundles."""
    root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
    return root / "assets" / relative


def _icon(name):
    return QIcon(str(_asset_path(f"icons/{name}.svg")))


class DashboardApp(QMainWindow):
    """Application shell and UI controller; data operations remain in core modules."""
    def __init__(self):
        super().__init__()
        self.lang = "en"
        self.theme = "dark"
        self.df = None
        self.dataset_path = None
        self.figure = None
        self.nav_buttons = {}
        self.metric_cards = []
        self.setMinimumSize(940, 640)
        self.resize(1380, 880)
        self.setWindowIcon(QIcon(str(_asset_path("branding/survey-studio-mark.png"))))
        self._build_ui()
        self._apply_theme()
        self.retranslate()
        self.show_page("dashboard")

    def tr(self, key):
        return STRINGS[self.lang].get(key, key)

    def _localized_type(self, kind):
        key = {"numeric": "type_numeric", "text/category": "type_text", "boolean": "type_boolean", "date/time": "type_date"}.get(kind)
        return self.tr(key) if key else kind

    def _build_ui(self):
        root = AmbientBackground(); self.setCentralWidget(root)
        self.root_layout = QHBoxLayout(root); self.root_layout.setContentsMargins(18, 18, 18, 18); self.root_layout.setSpacing(16)
        self.sidebar = GlassPanel(); self.sidebar.setObjectName("sidebar"); self.sidebar.setFixedWidth(238)
        side = QVBoxLayout(self.sidebar); side.setContentsMargins(15, 18, 15, 16); side.setSpacing(8)
        brand_row = QHBoxLayout(); brand_row.setSpacing(9)
        self.brand_icon = QLabel(); self.brand_icon.setObjectName("brandIcon"); self.brand_icon.setPixmap(QPixmap(str(_asset_path("branding/survey-studio-mark.png"))).scaled(29, 29, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)); brand_row.addWidget(self.brand_icon)
        self.brand = QLabel("Survey Studio"); self.brand.setObjectName("brand"); brand_row.addWidget(self.brand, 1); side.addLayout(brand_row)
        self.nav_dash = self._nav_button("dashboard", "page_dashboard"); side.addWidget(self.nav_dash)
        self.nav_data = self._nav_button("table", "page_data"); side.addWidget(self.nav_data)
        side.addSpacing(18)
        self.dataset_card = GlassPanel(); self.dataset_card.setObjectName("datasetCard")
        dataset_box = QVBoxLayout(self.dataset_card); dataset_box.setContentsMargins(12, 12, 12, 12); dataset_box.setSpacing(5)
        self.dataset_caption = QLabel(); self.dataset_caption.setObjectName("sectionCaption"); dataset_box.addWidget(self.dataset_caption)
        self.filename = QLabel("—"); self.filename.setObjectName("fileName"); self.filename.setWordWrap(True); self.filename.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse); dataset_box.addWidget(self.filename)
        self.dataset_detail = QLabel(); self.dataset_detail.setObjectName("datasetDetail"); self.dataset_detail.setWordWrap(True); dataset_box.addWidget(self.dataset_detail)
        side.addWidget(self.dataset_card)
        side.addStretch(1)
        self.language_button = GlassButton(); self.language_button.setMinimumHeight(43); self.language_button.setIcon(_icon("language")); self.language_button.clicked.connect(self.toggle_language); side.addWidget(self.language_button)
        self.theme_button = GlassButton(); self.theme_button.setMinimumHeight(43); self.theme_button.clicked.connect(self.toggle_theme); side.addWidget(self.theme_button)
        self.version = QLabel("SURVEY STUDIO  ·  UNRELEASED"); self.version.setObjectName("version"); side.addWidget(self.version)

        self.content = QWidget(); self.content_layout = QVBoxLayout(self.content); self.content_layout.setContentsMargins(0, 0, 0, 0); self.content_layout.setSpacing(14)
        self.header = QHBoxLayout(); self.content_layout.addLayout(self.header)
        title_box = QVBoxLayout(); self.heading = QLabel(); self.heading.setObjectName("pageTitle"); self.subtitle = QLabel(); self.subtitle.setObjectName("subtitle"); title_box.addWidget(self.heading); title_box.addWidget(self.subtitle); self.header.addLayout(title_box); self.header.addStretch(1)
        self.status = QLabel(); self.status.setObjectName("statusPill"); self.header.addWidget(self.status, 0, Qt.AlignmentFlag.AlignVCenter)
        self.import_button = GlassButton(); self.import_button.setIcon(_icon("import-white")); self.import_button.setMinimumWidth(148); self.import_button.setObjectName("primaryButton"); self.import_button.clicked.connect(self.import_csv); self.header.addWidget(self.import_button)
        self.export_button = GlassMenuButton(); self.export_button.setIcon(_icon("export")); self.export_button.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon); self.export_button.setObjectName("exportButton"); self.export_button.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup); self.export_button.setMinimumWidth(152)
        self.export_menu = GlassMenu(self.export_button); self.export_button.set_glass_menu(self.export_menu); self.header.addWidget(self.export_button)
        self.pages = QStackedWidget(); self.content_layout.addWidget(self.pages, 1)
        self.dashboard_page = QWidget(); self.dashboard_layout = QVBoxLayout(self.dashboard_page); self.dashboard_layout.setContentsMargins(0, 0, 0, 0); self.dashboard_layout.setSpacing(14); self.pages.addWidget(self.dashboard_page)
        self.data_page = QWidget(); self.data_layout = QVBoxLayout(self.data_page); self.data_layout.setContentsMargins(0, 0, 0, 0); self.data_layout.setSpacing(12); self.pages.addWidget(self.data_page)
        self._build_dashboard_page(); self._build_data_page()
        self.root_layout.addWidget(self.sidebar); self.root_layout.addWidget(self.content, 1)
        for panel in (self.sidebar, self.dataset_card, *self.metric_cards,
                      self.settings_card, self.chart_card, self.table_card):
            panel.register_hover_children()

    def _nav_button(self, icon_name, key):
        page = "dashboard" if icon_name == "dashboard" else "data"
        button = GlassButton(); button.setIcon(_icon(icon_name)); button.setIconSize(QPixmap(20, 20).size()); button.setObjectName("navButton"); button.setCheckable(True)
        button.clicked.connect(lambda: self.show_page(page)); self.nav_buttons[page] = button; setattr(self, f"nav_{page}_key", key); return button

    def _add_shadow(self, card):
        add_card_shadow(card, TOKENS[self.theme])

    def _build_dashboard_page(self):
        self.metrics_host = QWidget(); self.metrics_grid = QGridLayout(self.metrics_host); self.metrics_grid.setContentsMargins(4, 4, 4, 7); self.metrics_grid.setHorizontalSpacing(10); self.metrics_grid.setVerticalSpacing(10); self.dashboard_layout.addWidget(self.metrics_host)
        self.metric_values, self.metric_labels = [], []
        for i in range(6):
            card = GlassPanel(); card.setObjectName("metricCard"); self._add_shadow(card); layout = QVBoxLayout(card); layout.setContentsMargins(15, 12, 15, 12); layout.setSpacing(7)
            value = QLabel("—"); value.setObjectName("metricRangeValue" if i == 5 else "metricValue"); layout.addWidget(value)
            label_row = QHBoxLayout(); label_row.setSpacing(7)
            icon = QLabel(); icon.setObjectName("metricIcon"); icon_names = ("responses", "columns", "missing", "unique", "mean", "range"); icon.setPixmap(_icon(icon_names[i]).pixmap(18, 18)); label_row.addWidget(icon)
            label = QLabel(); label.setObjectName("metricLabel"); label.setWordWrap(True); label_row.addWidget(label, 1); layout.addLayout(label_row)
            self.metric_cards.append(card); self.metric_values.append(value); self.metric_labels.append(label)
        self._layout_metrics(6)
        split = QSplitter(Qt.Orientation.Horizontal); split.setChildrenCollapsible(False); self.dashboard_layout.addWidget(split, 1)
        self.dashboard_splitter = split
        self.settings_card = GlassPanel(); self.settings_card.setObjectName("glassCard"); self._add_shadow(self.settings_card); self.settings_card.setMinimumWidth(210); self.settings_card.setMaximumWidth(270)
        settings = QVBoxLayout(self.settings_card); settings.setContentsMargins(16, 17, 16, 17); settings.setSpacing(8)
        self.settings_title = QLabel(); self.settings_title.setObjectName("cardTitle"); settings.addWidget(self.settings_title)
        self.chart_label = QLabel(); self.chart_combo = GlassComboBox(); self.chart_label.setBuddy(self.chart_combo); self.chart_combo.currentIndexChanged.connect(self._on_chart_type_changed); settings.addWidget(self.chart_label); settings.addWidget(self.chart_combo)
        self.x_label = QLabel(); self.x_combo = GlassComboBox(); self.x_label.setBuddy(self.x_combo); self.x_combo.currentIndexChanged.connect(self.refresh_chart); self.x_combo.currentIndexChanged.connect(lambda *_: self.update_metrics()); settings.addWidget(self.x_label); settings.addWidget(self.x_combo)
        self.y_label = QLabel(); self.y_combo = GlassComboBox(); self.y_label.setBuddy(self.y_combo); self.y_combo.currentIndexChanged.connect(self.refresh_chart); self.y_combo.currentIndexChanged.connect(lambda *_: self.update_metrics()); settings.addWidget(self.y_label); settings.addWidget(self.y_combo)
        self.aggregation_label = QLabel(); self.aggregation_combo = GlassComboBox(); self.aggregation_label.setBuddy(self.aggregation_combo); self.aggregation_combo.currentIndexChanged.connect(self.refresh_chart); self.aggregation_combo.currentIndexChanged.connect(lambda *_: self._update_chart_heading()); settings.addWidget(self.aggregation_label); settings.addWidget(self.aggregation_combo)
        self.color_label = QLabel(); self.color_combo = GlassColorPicker(COLORS, COLORS[0]); self.color_label.setBuddy(self.color_combo)
        self.color_combo.colorChanged.connect(self.refresh_chart)
        color_row = QHBoxLayout(); color_row.setContentsMargins(0, 0, 0, 0); color_row.addWidget(self.color_combo, 1)
        settings.addWidget(self.color_label); settings.addLayout(color_row)
        settings.addStretch(1); split.addWidget(self.settings_card)
        self.chart_card = GlassPanel(); self.chart_card.setObjectName("glassCard"); self._add_shadow(self.chart_card); chart_layout = QVBoxLayout(self.chart_card); self.chart_layout = chart_layout; chart_layout.setContentsMargins(16, 13, 16, 12); chart_layout.setSpacing(6)
        chart_header = QHBoxLayout(); self.chart_title = QLabel(); self.chart_title.setObjectName("cardTitle"); chart_header.addWidget(self.chart_title); chart_header.addStretch(1)
        self.chart_options_button = GlassButton(); self.chart_options_button.setMinimumWidth(116); self.chart_options_button.setCheckable(True); self.chart_options_button.setChecked(True); self.chart_options_button.clicked.connect(self.toggle_chart_settings); chart_header.addWidget(self.chart_options_button); chart_layout.addLayout(chart_header)
        self.chart_context = QLabel(); self.chart_context.setObjectName("subtitle"); chart_layout.addWidget(self.chart_context)
        self.chart_placeholder = QLabel(); self.chart_placeholder.setObjectName("emptyState"); self.chart_placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter); chart_layout.addWidget(self.chart_placeholder, 1)
        split.addWidget(self.chart_card); split.setStretchFactor(0, 0); split.setStretchFactor(1, 1); split.setSizes([270, 850])

    def _build_data_page(self):
        data_toolbar = QHBoxLayout(); self.data_page_title = QLabel(); self.data_page_title.setObjectName("cardTitle"); data_toolbar.addWidget(self.data_page_title); data_toolbar.addStretch(1)
        self.data_info = QLabel(); self.data_info.setObjectName("subtitle"); data_toolbar.addWidget(self.data_info)
        self.search_input = QLineEdit(); self.search_input.setClearButtonEnabled(True); self.search_input.addAction(_icon("search"), QLineEdit.ActionPosition.LeadingPosition); self.search_input.textChanged.connect(self.filter_table); self.search_input.setMinimumWidth(220); data_toolbar.addWidget(self.search_input)
        self.data_layout.addLayout(data_toolbar)
        self.table_card = GlassPanel(); self.table_card.setObjectName("glassCard"); self._add_shadow(self.table_card); box = QVBoxLayout(self.table_card); box.setContentsMargins(10, 10, 10, 10)
        self.table = QTableWidget(); self.table.setAlternatingRowColors(True); self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers); self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows); self.table.setSortingEnabled(True); self.table.setWordWrap(False); self.table.verticalHeader().setVisible(True); self.table.verticalHeader().setDefaultSectionSize(34); self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Interactive); self.table.horizontalHeader().setStretchLastSection(True); box.addWidget(self.table)
        self.data_layout.addWidget(self.table_card, 1)

    def _layout_metrics(self, columns):
        if not hasattr(self, "metrics_grid"):
            return
        while self.metrics_grid.count():
            self.metrics_grid.takeAt(0)
        for column in range(6):
            self.metrics_grid.setColumnStretch(column, 0)
        for column in range(columns):
            self.metrics_grid.setColumnStretch(column, 1)
        for index, card in enumerate(self.metric_cards):
            self.metrics_grid.addWidget(card, index // columns, index % columns)
        self.metric_grid_columns = columns

    def _apply_theme(self):
        apply_theme(self, self.theme)

    def retranslate(self):
        direction = Qt.LayoutDirection.RightToLeft if self.lang == "ar" else Qt.LayoutDirection.LeftToRight
        self.setLayoutDirection(direction)
        # Qt does not consistently inherit direction into popup views on macOS.
        # Set it explicitly so both the closed control and its menu use the same
        # icon, text, and disclosure ordering in Arabic and English.
        combos = (self.chart_combo, self.x_combo, self.y_combo,
                  self.aggregation_combo)
        for combo in combos:
            combo.setLayoutDirection(direction)
            combo.view().setLayoutDirection(direction)
        self.export_menu.setLayoutDirection(direction)
        self.color_combo.setLayoutDirection(direction)
        for button in (*self.nav_buttons.values(), self.import_button, self.export_button,
                       self.language_button, self.theme_button, self.chart_options_button):
            button.setLayoutDirection(direction)
        self.table.setLayoutDirection(direction)
        self.table.horizontalHeader().setLayoutDirection(direction)
        self.table.verticalHeader().setLayoutDirection(direction)
        text_alignment = (
            Qt.AlignmentFlag.AlignRight if self.lang == "ar"
            else Qt.AlignmentFlag.AlignLeft
        ) | Qt.AlignmentFlag.AlignAbsolute
        for label in (
            self.brand, self.heading, self.subtitle, self.dataset_caption,
            self.filename, self.dataset_detail, self.status, *self.metric_values,
            *self.metric_labels, self.settings_title, self.chart_label,
            self.x_label, self.y_label, self.aggregation_label, self.color_label,
            self.chart_title, self.chart_context, self.data_page_title, self.data_info,
        ):
            label.setAlignment(text_alignment | Qt.AlignmentFlag.AlignVCenter)
        self.table.horizontalHeader().setDefaultAlignment(
            text_alignment | Qt.AlignmentFlag.AlignVCenter
        )
        active_page = "dashboard" if self.pages.currentIndex() == 0 else "data"
        self.brand.setText(self.tr("title")); self.heading.setText(self.tr("title" if active_page == "dashboard" else "data")); self.subtitle.setText(self.tr("subtitle" if active_page == "dashboard" else "subtitle_data"))
        self.nav_buttons["dashboard"].setText(self.tr("page_dashboard")); self.nav_buttons["data"].setText(self.tr("page_data"))
        self.dataset_caption.setText(self.tr("dataset")); self.import_button.setText(self.tr("import")); self.export_button.setText(self.tr("export_menu"))
        self.export_button.setAccessibleName(self.tr("export_menu"))
        self.export_button.setToolTip(self.tr("export_menu"))
        self.export_menu.clear()
        for kind, key, icon_name in (("png", "png", "chart-bar"), ("csv", "csv", "table"), ("pdf", "pdf", "document")):
            self.export_menu.addAction(_icon(icon_name), self.tr(key), lambda checked=False, export_kind=kind: self.export(export_kind))
        self.language_button.setText(self.tr("language")); self.theme_button.setText(self.tr("theme_light" if self.theme == "dark" else "theme_dark")); self.theme_button.setIcon(_icon("sun" if self.theme == "dark" else "moon"))
        self.settings_title.setText(self.tr("settings")); self.chart_label.setText(self.tr("chart")); self.x_label.setText(self.tr("x")); self.y_label.setText(self.tr("y")); self.aggregation_label.setText(self.tr("aggregation")); self.color_label.setText(self.tr("color")); self.chart_options_button.setText(self.tr("hide_options" if self.chart_options_button.isChecked() else "show_options")); self.data_page_title.setText(self.tr("data")); self.search_input.setPlaceholderText(self.tr("search_rows")); self.chart_placeholder.setText(self.tr("empty") + "\n\n" + self.tr("empty_hint"))
        for button in (*self.nav_buttons.values(), self.import_button,
                       self.language_button, self.theme_button, self.chart_options_button):
            button.setAccessibleName(button.text())
        self.table.setAccessibleName(self.tr("data"))
        for control, label in ((self.chart_combo, self.chart_label), (self.x_combo, self.x_label),
                               (self.y_combo, self.y_label), (self.aggregation_combo, self.aggregation_label),
                               (self.color_combo, self.color_label)):
            control.setAccessibleName(label.text())
        self.search_input.setAccessibleName(self.tr("search_rows"))
        self.search_input.setAccessibleDescription(self.tr("search_rows"))
        self.chart_combo.blockSignals(True); current = self.chart_combo.currentData() or "bar"; self.chart_combo.clear()
        chart_icons = {"bar": "chart-bar", "pie": "chart-pie", "donut": "chart-donut", "line": "chart-line", "histogram": "chart-histogram", "scatter": "chart-scatter"}
        for key in ("bar", "pie", "donut", "line", "histogram", "scatter"): self.chart_combo.addItem(_icon(chart_icons[key]), self.tr(key), key)
        self.chart_combo.setCurrentIndex(max(0, self.chart_combo.findData(current))); self.chart_combo.blockSignals(False)
        self.aggregation_combo.blockSignals(True); op = self.aggregation_combo.currentData() or "Count"; self.aggregation_combo.clear()
        for key, text in (("Count", "count"), ("Sum", "sum"), ("Mean", "mean_op")): self.aggregation_combo.addItem(self.tr(text), key)
        self.aggregation_combo.setCurrentIndex(max(0, self.aggregation_combo.findData(op))); self.aggregation_combo.blockSignals(False)
        # Reapply after repopulation: some Qt styles reset popup direction when
        # the model is cleared and rebuilt.
        for combo in combos:
            combo.setLayoutDirection(direction)
            combo.view().setLayoutDirection(direction)
        self.status.setText(self.tr("loaded") if self.df is not None else self.tr("ready"))
        self._refresh_type_tooltips()
        if self.df is None:
            self.filename.setText("—"); self.dataset_detail.setText(self.tr("empty_hint"))
        self.update_metrics(); self._update_page_table(); self.refresh_chart()

    def show_page(self, page):
        index = 0 if page == "dashboard" else 1
        previous = self.pages.currentIndex()
        self.pages.setCurrentIndex(index)
        if previous != index and self.isVisible():
            incoming = self.pages.widget(index)
            effect = QGraphicsOpacityEffect(incoming)
            incoming.setGraphicsEffect(effect)
            animation = QPropertyAnimation(effect, b"opacity", self)
            animation.setStartValue(.90)
            animation.setEndValue(1.0)
            animation.setDuration(180)
            animation.setEasingCurve(QEasingCurve.Type.OutCubic)
            animation.finished.connect(lambda page=incoming: page.setGraphicsEffect(None))
            self._page_transition = animation
            animation.start()
        for key, button in self.nav_buttons.items(): button.setChecked(key == page)
        self.heading.setText(self.tr("title") if page == "dashboard" else self.tr("data"))
        self.subtitle.setText(self.tr("subtitle" if page == "dashboard" else "subtitle_data"))

    def _refresh_type_tooltips(self):
        if self.df is None:
            return
        types = column_types(self.df)
        for combo in (self.x_combo, self.y_combo):
            for index in range(combo.count()):
                name = combo.itemData(index)
                if name in types:
                    combo.setItemData(index, self._localized_type(types[name]), Qt.ItemDataRole.ToolTipRole)
        for index, name in enumerate(self.df.columns):
            header = self.table.horizontalHeaderItem(index)
            if header is not None:
                header.setToolTip(self._localized_type(types[name]))

    def toggle_language(self):
        self.lang = "ar" if self.lang == "en" else "en"
        self._apply_theme()
        self.retranslate()

    def toggle_theme(self):
        self.theme = "light" if self.theme == "dark" else "dark"
        self._apply_theme(); self.retranslate()

    def import_csv(self):
        path, _ = QFileDialog.getOpenFileName(self, self.tr("choose"), str(Path.home()), "CSV files (*.csv)")
        if not path: return
        try:
            frame, error = file_handler.load_csv(path)
            if error: raise ValueError(error)
            self.df, self.dataset_path = frame, path
            self.filename.setText(Path(path).name); self.status.setText(self.tr("loaded"))
            types = column_types(frame)
            previous = (self.x_combo.currentData(), self.y_combo.currentData())
            for combo, old in zip((self.x_combo, self.y_combo), previous):
                combo.blockSignals(True); combo.clear()
                for col, kind in types.items():
                    combo.addItem(str(col), col)
                    combo.setItemData(combo.count() - 1, self._localized_type(kind), Qt.ItemDataRole.ToolTipRole)
                if old in types: combo.setCurrentIndex(combo.findData(old))
                combo.blockSignals(False)
            if frame.shape[1]:
                x_default = next((col for col, kind in types.items() if kind != "numeric"), frame.columns[0])
                y_default = next((col for col, kind in types.items() if kind == "numeric"), frame.columns[min(1, frame.shape[1] - 1)])
                if previous[0] not in types:
                    self.x_combo.setCurrentIndex(self.x_combo.findData(x_default))
                if previous[1] not in types:
                    self.y_combo.setCurrentIndex(self.y_combo.findData(y_default))
            self.update_metrics(); self._update_page_table(); self.refresh_chart(); self.show_page("dashboard")
        except Exception:
            QMessageBox.critical(self, self.tr("file_error"), self.tr("file_error_detail"))

    def update_metrics(self):
        keys = ("responses", "columns", "missing", "unique", "mean", "range")
        for label, key in zip(self.metric_labels, keys): label.setText(self.tr(key))
        if self.df is None:
            values = ["—"] * 6
            self.metric_labels[2].setText(self.tr("missing")); self.metric_labels[3].setText(self.tr("unique")); self.metric_labels[4].setText(self.tr("mean")); self.metric_labels[5].setText(self.tr("range"))
        else:
            stats = overview(self.df)
            x, y = self.x_combo.currentData(), self.y_combo.currentData()
            selected_columns = [column for column in (x, y) if column in self.df.columns]
            missing = int(self.df[selected_columns].isna().sum().sum()) if selected_columns else stats["missing"]
            categories = int(self.df[x].nunique(dropna=True)) if x in self.df.columns else stats["unique"]
            numeric = pd.to_numeric(self.df[y], errors="coerce").dropna() if y in self.df.columns else pd.Series(dtype=float)
            mean = f"{numeric.mean():.2f}" if not numeric.empty else "—"
            span = f"{numeric.min():.2f} — {numeric.max():.2f}" if not numeric.empty else "—"
            values = [f"{stats['rows']:,}", str(stats["columns"]), f"{missing:,}", f"{categories:,}", mean, span]
            self.metric_labels[2].setText(self.tr("missing"))
            self.metric_labels[3].setText(self.tr("unique_column").format(column=x or "—"))
            self.metric_labels[4].setText(self.tr("mean_column").format(column=y or "—"))
            self.metric_labels[5].setText(self.tr("range_column").format(column=y or "—"))
            self.dataset_detail.setText(f"{len(self.df):,} {self.tr('rows')} · {len(self.df.columns)} {self.tr('columns')}")
        for label, value in zip(self.metric_values, values): label.setText(value)
        self._update_chart_heading()

    def _update_page_table(self):
        if self.df is None:
            self.data_info.setText(self.tr("empty_hint")); self.table.clear(); self.table.setRowCount(0); self.table.setColumnCount(0); return
        frame = self.df.head(1000); types = column_types(frame)
        self.data_info.setText(self.tr("filtered_rows").format(visible=f"{min(len(frame), 1000):,}", total=f"{min(len(self.df), 1000):,}"))
        self.table.setSortingEnabled(False); self.table.clear(); self.table.setRowCount(len(frame)); self.table.setColumnCount(len(frame.columns))
        headers = [str(col) for col in frame.columns]; self.table.setHorizontalHeaderLabels(headers)
        for column, name in enumerate(frame.columns):
            header = self.table.horizontalHeaderItem(column)
            header.setToolTip(f"{headers[column]} · {self._localized_type(types[name])}")
            width = self.table.fontMetrics().horizontalAdvance(headers[column]) + 28
            self.table.setColumnWidth(column, min(320, max(96, width)))
        for ri, row in enumerate(frame.itertuples(index=False, name=None)):
            for ci, value in enumerate(row):
                item = QTableWidgetItem("" if value is None or str(value) == "nan" else str(value)); item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignAbsolute | (Qt.AlignmentFlag.AlignRight if self.lang == "ar" else Qt.AlignmentFlag.AlignLeft)); self.table.setItem(ri, ci, item)
        self.table.setSortingEnabled(True)
        self.search_input.clear()

    def filter_table(self, query):
        query = query.strip().casefold()
        visible = 0
        for row in range(self.table.rowCount()):
            matches = not query or any(
                query in (self.table.item(row, col).text().casefold() if self.table.item(row, col) else "")
                for col in range(self.table.columnCount())
            )
            self.table.setRowHidden(row, not matches)
            visible += int(matches)
        if self.df is not None:
            loaded = min(len(self.df), 1000)
            self.data_info.setText(self.tr("filtered_rows").format(visible=f"{visible:,}", total=f"{loaded:,}"))

    def _update_chart_heading(self):
        if not hasattr(self, "chart_title"):
            return
        x, y = self.x_combo.currentData(), self.y_combo.currentData()
        if self.df is None or x is None or y is None:
            self.chart_title.setText(self.tr("preview")); self.chart_context.setText(self.tr("empty_hint")); return
        self.chart_title.setText(self.tr(self.chart_combo.currentData() or "bar"))
        operation = self.aggregation_combo.currentData() or "Count"
        self.chart_context.setText(self.tr("result_for").format(
            chart=self.tr(operation.lower() if operation != "Count" else "count"),
            measure=y, category=x))

    def _on_chart_type_changed(self, *_):
        """Choose a compatible Y column for chart types that need numeric data."""
        if self.df is not None and self.chart_combo.currentData() == "histogram":
            y = self.y_combo.currentData()
            numeric = [column for column in self.df.columns
                       if pd.to_numeric(self.df[column], errors="coerce").notna().any()]
            if y not in numeric and numeric:
                self.y_combo.blockSignals(True)
                self.y_combo.setCurrentIndex(self.y_combo.findData(numeric[0]))
                self.y_combo.blockSignals(False)
        self.update_metrics()
        self.refresh_chart()

    def toggle_chart_settings(self, visible):
        self.settings_card.setVisible(visible)
        self.chart_options_button.setText(self.tr("hide_options" if visible else "show_options"))
        total = max(1, self.dashboard_splitter.width())
        if visible:
            panel = min(260, max(220, int(total * .24)))
            self.dashboard_splitter.setSizes([panel, max(1, total - panel)])
        else:
            self.dashboard_splitter.setSizes([0, total])

    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, "metrics_host"):
            columns = 6 if self.width() >= 1220 else 3 if self.width() >= 1000 else 2
            if columns != getattr(self, "metric_grid_columns", None):
                self._layout_metrics(columns)

    def _dispose_chart_widgets(self):
        """Remove the current chart widgets without promoting them to windows."""
        for name in ("chart_toolbar", "chart_canvas"):
            widget = getattr(self, name, None)
            if widget is None:
                continue
            self.chart_layout.removeWidget(widget)
            widget.hide()
            # Keep the chart card as its parent until Qt deletes the widget.
            # setParent(None) turns a formerly visible QWidget into a top-level
            # window, which caused orphaned chart copies after every refresh.
            widget.deleteLater()
            delattr(self, name)

    def refresh_chart(self, *_):
        if not hasattr(self, "chart_card"): return
        self._update_chart_heading()
        if self.df is None or self.x_combo.currentData() is None or self.y_combo.currentData() is None:
            self._dispose_chart_widgets()
            self.figure = None
            self.chart_placeholder.setText(self.tr("empty") + "\n\n" + self.tr("empty_hint"))
            self.chart_placeholder.show()
            self.status.setText(self.tr("ready"))
            return
        try:
            accent = self.color_combo.currentData() or COLORS[0]
            figure = chart_figure(self.df, self.x_combo.currentData(), self.y_combo.currentData(), self.aggregation_combo.currentData() or "Count", self.chart_combo.currentData() or "bar", accent, self.theme, language=self.lang)
            self._dispose_chart_widgets()
            self.figure = figure
            self.chart_placeholder.setText(self.tr("empty") + "\n\n" + self.tr("empty_hint"))
            self.chart_placeholder.hide()
            self.chart_canvas = FigureCanvasQTAgg(self.figure); self.chart_canvas.setMinimumHeight(300); self.chart_layout.addWidget(self.chart_canvas, 1)
            self.chart_toolbar = NavigationToolbar2QT(self.chart_canvas, self.chart_card); self.chart_toolbar.setMaximumHeight(36)
            self.chart_layout.addWidget(self.chart_toolbar); self.chart_card.register_hover_children(); self.chart_canvas.draw_idle()
            self.status.setText(self.tr("loaded") if self.df is not None else self.tr("ready"))
        except Exception as exc:
            self._dispose_chart_widgets()
            self.figure = None
            self.chart_placeholder.setText(str(exc)); self.chart_placeholder.show()
            self.status.setText(f"{self.tr('chart_error')}: {exc}")

    def export(self, kind):
        formats = {"png": "PNG", "csv": "CSV", "pdf": "PDF"}
        if kind not in formats:
            QMessageBox.critical(self, self.tr("exports"), f"Unsupported export format: {kind}")
            return
        if self.df is None:
            QMessageBox.warning(self, self.tr("exports"), self.tr("empty_hint")); return
        suffix = formats[kind].lower()
        path, _ = QFileDialog.getSaveFileName(
            self, self.tr("exports"),
            str(Path.home() / f"survey-report.{suffix}"),
            f"{formats[kind]} (*.{suffix})",
        )
        if not path: return
        target = Path(path).expanduser()
        if target.suffix.lower() != f".{suffix}":
            target = target.with_suffix(f".{suffix}") if target.suffix else Path(f"{target}.{suffix}")
        path = str(target)
        try:
            if kind == "png":
                if self.figure is None: raise ValueError(self.tr("no_chart"))
                ok, msg = file_handler.save_chart(self.figure, path)
                if not ok: raise OSError(msg)
            elif kind == "csv":
                ok, msg = file_handler.export_analysis_csv(self.df, path, self.x_combo.currentData(), self.y_combo.currentData(), self.aggregation_combo.currentData() or "Count")
                if not ok: raise OSError(msg)
            else:
                ok, msg = file_handler.export_pdf(self.df, Path(self.dataset_path or "survey.csv").name, self.figure, path, language=self.lang, theme=self.theme, operation=self.aggregation_combo.currentData(), x=self.x_combo.currentData(), y=self.y_combo.currentData(), kind=self.chart_combo.currentData())
                if not ok: raise OSError(msg)
            self.status.setText(self.tr("saved"))
            QMessageBox.information(self, self.tr("saved"), f"{self.tr('saved')}\n{path}")
        except Exception as exc:
            QMessageBox.critical(self, self.tr("exports"), str(exc))


def start_app():
    app = QApplication.instance() or QApplication([])
    app.setApplicationName("Survey Studio"); app.setOrganizationName("Survey Studio")
    app.setFont(QFont("SF Pro Display" if "mac" in os.sys.platform else "Arial", 10))
    window = DashboardApp(); window.show()
    app.exec()
