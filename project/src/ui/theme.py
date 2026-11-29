"""Survey Studio theme tokens adapted from the Flutter reference app."""

from pathlib import Path
import sys

from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QGraphicsDropShadowEffect
from src.ui.components import (AmbientBackground, GlassComboBox, GlassMenu,
                               GlassMenuButton, GlassPanel)


TOKENS = {
    "dark": {
        "background": "#0A0A0F", "layer": "#0F0F16", "surface": "#111118",
        "surface2": "#171720", "card": "rgba(23, 23, 32, 232)",
        "glass": "rgba(17, 17, 24, 226)", "text": "#F5F5F7",
        "muted": "#A1A1AA", "tertiary": "#71717A", "border": "rgba(255,255,255,24)",
        "border_soft": "rgba(255,255,255,14)", "primary": "#8B5CF6",
        "primary_pressed": "#7C3AED", "primary_soft": "#A78BFA",
        "accent": "#38BDF8", "accent_pressed": "#0284C7", "hover": "#23202F",
        "selected": "rgba(139,92,246,42)", "table_alt": "#15151E",
        "grid": "#343442", "shadow": QColor(0, 0, 0, 84),
    },
    "light": {
        "background": "#F0EEF6", "layer": "#E8E5F0", "surface": "#FFFEFF",
        "surface2": "#F1EFF7", "card": "rgba(255, 254, 255, 238)",
        "glass": "rgba(255, 254, 255, 232)", "text": "#252238",
        "muted": "#625E73", "tertiary": "#858095", "border": "rgba(87,75,125,34)",
        "border_soft": "rgba(87,75,125,20)", "primary": "#7054CC",
        "primary_pressed": "#6043BA", "primary_soft": "#735CC4",
        "accent": "#348FAE", "accent_pressed": "#28758F", "hover": "#F0ECFA",
        "selected": "rgba(112,84,204,24)", "table_alt": "#F5F3FA",
        "grid": "#E3DFEC", "shadow": QColor(50, 39, 82, 25),
    },
}


def apply_theme(window, mode):
    """Apply consistent tokens to all Qt controls while preserving widget logic."""
    t = TOKENS[mode]
    asset_root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[2])) / "assets"
    chevron = (asset_root / "icons" / "chevron-down.svg").as_posix()
    window.setStyleSheet(f"""
      QMainWindow {{ background:transparent; color:{t['text']}; }}
      QWidget {{ color:{t['text']}; font-family:'Avenir Next','SF Pro Display','Helvetica Neue',Arial; font-size:13px; background:transparent; }}
      QFrame#sidebar, QFrame#glassCard, QFrame#datasetCard, QFrame#metricCard {{ background:transparent; border:0; }}
      QLabel#brand {{ color:{t['primary_soft']}; font-size:19px; font-weight:800; padding:10px 5px 18px; }}
      QLabel#pageTitle {{ font-size:30px; font-weight:800; }}
      QLabel#subtitle, QLabel#metricLabel, QLabel#fileName {{ color:{t['muted']}; }}
      QLabel#datasetDetail {{ color:{t['tertiary']}; font-size:11px; }}
      QLabel#sectionCaption, QLabel#version {{ color:{t['tertiary']}; font-size:10px; font-weight:800; letter-spacing:1px; }}
      QLabel#fileName {{ padding:4px 1px 10px; }}
      QLabel#metricIcon {{ color:{t['primary_soft']}; font-size:17px; }}
      QLabel#metricValue {{ font-size:25px; font-weight:800; }}
      QLabel#metricRangeValue {{ font-size:19px; font-weight:800; }}
      QLabel#cardTitle {{ font-size:16px; font-weight:800; }}
      QLabel#statusPill {{ background:{t['card']}; border:1px solid {t['border']}; border-radius:15px; padding:9px 14px; color:{t['muted']}; }}
      QPushButton {{ background:transparent; border:1px solid transparent; border-radius:13px; padding:10px 13px; text-align:{'right' if window.lang == 'ar' else 'left'}; }}
      QPushButton:hover {{ background:transparent; border-color:transparent; }}
      QPushButton:pressed {{ background:transparent; }}
      QPushButton#primaryButton {{ background:transparent; border:1px solid transparent; color:white; font-weight:800; padding:12px 14px; }}
      QPushButton#navButton {{ background:transparent; border:1px solid transparent; border-radius:14px; padding:12px 13px; }}
      QPushButton#navButton:hover {{ background:transparent; }}
      QPushButton#navButton:checked {{ background:transparent; color:{t['primary_soft']}; font-weight:800; }}
      QComboBox {{ background:qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 rgba(255,255,255,{'34' if mode == 'dark' else '230'}), stop:.18 {t['card']}, stop:1 rgba({'139,92,246,22' if mode == 'dark' else '112,84,204,13'})); color:{t['text']}; border:1px solid {t['border']}; border-radius:15px; padding:{'9px 12px 9px 38px' if window.lang == 'ar' else '9px 38px 9px 12px'}; min-height:23px; selection-background-color:{t['primary']}; }}
      QComboBox:hover {{ background:{t['hover']}; border-color:{t['primary_soft']}; }}
      QComboBox:focus, QComboBox:on {{ border:1px solid {t['primary_soft']}; }}
      QComboBox::drop-down {{ subcontrol-origin:padding; subcontrol-position:{'left' if window.lang == 'ar' else 'right'} center; width:32px; border:0; border-{'right' if window.lang == 'ar' else 'left'}:1px solid {t['border_soft']}; }}
      QComboBox::down-arrow {{ image:url({chevron}); width:12px; height:12px; }}
      QComboBox QAbstractItemView {{ background:{'#171720' if mode == 'dark' else '#FFFEFF'}; color:{t['text']}; border:1px solid {t['border']}; border-radius:15px; outline:0; padding:7px; selection-background-color:{t['selected']}; selection-color:{t['text']}; show-decoration-selected:1; max-height:280px; }}
      QComboBox QAbstractItemView::item {{ min-height:30px; padding:5px 11px; border-radius:10px; margin:1px 0; }}
      QComboBox QAbstractItemView::item:hover {{ background:{t['hover']}; }}
      QComboBox QAbstractItemView::item:selected {{ background:{t['selected']}; color:{t['primary_pressed']}; font-weight:700; }}
      QLineEdit {{ background:{t['card']}; border:1px solid {t['border']}; border-radius:13px; padding:10px 13px; selection-background-color:{t['primary']}; }}
      QLineEdit:focus {{ border:1px solid {t['primary_soft']}; }}
      QToolButton#exportButton {{ background:transparent; border:0; padding:0; }}
      QToolButton#colorPicker {{ background:{t['card']}; border:1px solid {t['border']}; border-radius:13px; padding:3px; }}
      QToolButton#colorPicker:hover {{ background:{t['hover']}; border-color:{t['primary_soft']}; }}
      QToolButton#colorPicker::menu-indicator {{ subcontrol-origin:padding; subcontrol-position:{'left' if window.lang == 'ar' else 'right'} bottom; width:8px; height:8px; }}
      QMenu {{ background:rgba({'20,20,30,246' if mode == 'dark' else '255,254,255,246'}); color:{t['text']}; border:1px solid {t['border']}; border-radius:17px; padding:7px; }}
      QMenu::item {{ padding:11px 24px; margin:1px 0; border-radius:10px; border-bottom:1px solid {t['border_soft']}; }}
      QMenu::item:selected {{ background:{t['selected']}; color:{t['text']}; }}
      QTableWidget {{ background:{t['glass']}; alternate-background-color:{t['table_alt']}; gridline-color:{t['grid']}; border:0; border-radius:16px; selection-background-color:{t['selected']}; selection-color:{t['text']}; }}
      QHeaderView::section {{ background:{t['surface2']}; color:{t['muted']}; padding:11px 10px; border:0; border-bottom:1px solid {t['border']}; font-weight:800; }}
      QTableCornerButton::section {{ background:{t['surface2']}; border:0; }}
      QSplitter::handle {{ background:transparent; width:10px; }}
      QLabel#emptyState {{ color:{t['muted']}; font-size:16px; line-height:1.5; }}
      QToolBar {{ background:{t['surface2']}; border:1px solid {t['border_soft']}; border-radius:11px; spacing:5px; padding:4px; }}
      QToolButton {{ background:transparent; border:0; border-radius:7px; padding:5px; }}
      QToolButton:hover {{ background:{t['hover']}; }}
      QScrollBar:vertical {{ width:9px; background:transparent; margin:4px 1px; }}
      QScrollBar::handle:vertical {{ background:{t['tertiary']}; border-radius:4px; min-height:30px; }}
      QScrollBar::add-line:vertical,QScrollBar::sub-line:vertical {{ height:0; }}
    """)
    window._theme_tokens = t
    background = window.centralWidget()
    if isinstance(background, AmbientBackground):
        background.update()
    for panel in window.findChildren(GlassPanel):
        panel.update()
        panel.register_hover_children()
    for widget in window.findChildren(GlassMenuButton):
        effect = QGraphicsDropShadowEffect(widget)
        effect.setBlurRadius(19); effect.setOffset(0, 5); effect.setColor(t['shadow'])
        widget.setGraphicsEffect(effect)
    for combo in window.findChildren(GlassComboBox):
        palette = combo.view().palette()
        popup_surface = QColor("#171720" if mode == "dark" else "#FFFEFF")
        highlight = QColor(t["primary"])
        highlight.setAlpha(48 if mode == "dark" else 34)
        palette.setColor(QPalette.ColorRole.Base, popup_surface)
        palette.setColor(QPalette.ColorRole.Window, popup_surface)
        palette.setColor(QPalette.ColorRole.Text, QColor(t["text"]))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(t["text"]))
        palette.setColor(QPalette.ColorRole.Highlight, highlight)
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor(t["text"]))
        combo.view().setPalette(palette)
        combo.view().setAutoFillBackground(True)
        combo.view().viewport().setPalette(palette)
        combo.view().viewport().setAutoFillBackground(True)
        popup = combo.view().window()
        popup.setPalette(palette)
        popup.setAutoFillBackground(True)
    for menu in window.findChildren(GlassMenu):
        shadow = menu.graphicsEffect()
        shadow.setColor(t['shadow'])
    window.setWindowTitle(window.tr("title"))
    window.refresh_chart()


def add_card_shadow(card, tokens):
    effect = QGraphicsDropShadowEffect(card)
    effect.setBlurRadius(24)
    effect.setOffset(0, 8)
    effect.setColor(tokens["shadow"])
    card.setGraphicsEffect(effect)
    if isinstance(card, GlassPanel):
        card.configure_shadow(effect)
