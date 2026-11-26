"""Reusable, custom-painted glass surfaces for the Survey Studio UI."""

from PySide6.QtCore import QEasingCurve, QEvent, QPointF, Property, QPropertyAnimation, QRect, QSize, QTimer, Qt, Signal
from PySide6.QtGui import QColor, QCursor, QFontMetrics, QIcon, QLinearGradient, QPainter, QPainterPath, QPen, QRadialGradient
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
                               QGraphicsDropShadowEffect, QMenu, QPushButton,
                               QSizePolicy, QStyle, QStyleOptionViewItem, QStyledItemDelegate,
                               QToolButton, QWidget, QWidgetAction)


class AmbientBackground(QWidget):
    """The Flutter reference's vertical gradient with quiet purple/cyan light."""

    def paintEvent(self, event):
        del event
        dark = getattr(self.window(), "theme", "dark") == "dark"
        rect = self.rect()
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        gradient = QLinearGradient(0, 0, 0, max(1, rect.height()))
        if dark:
            gradient.setColorAt(0, QColor("#0A0A0F"))
            gradient.setColorAt(.52, QColor("#0D0D14"))
            gradient.setColorAt(1, QColor("#0F0F16"))
        else:
            gradient.setColorAt(0, QColor("#F0EEF6"))
            gradient.setColorAt(.58, QColor("#ECEAF3"))
            gradient.setColorAt(1, QColor("#E5E2EF"))
        painter.fillRect(rect, gradient)

        glows = (
            (QPointF(rect.width() * .08, rect.height() * .05), .66,
             QColor(139, 92, 246, 32 if dark else 24)),
            (QPointF(rect.width() * .92, rect.height() * .12), .58,
             QColor(56, 189, 248, 23 if dark else 20)),
            (QPointF(rect.width() * .54, rect.height() * .98), .7,
             QColor(139, 92, 246, 18 if dark else 17)),
        )
        radius = max(rect.width(), rect.height())
        for center, scale, color in glows:
            glow = QRadialGradient(center, radius * scale)
            glow.setColorAt(0, color)
            glow.setColorAt(1, QColor(color.red(), color.green(), color.blue(), 0))
            painter.fillRect(rect, glow)
        painter.end()


class GlassButton(QPushButton):
    """Custom-painted glass button with direction-aware native icon/text layout."""

    def __init__(self, text="", parent=None):
        super().__init__(text, parent)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover)
        self.setMouseTracking(True)
        self._hover = 0.0
        self._animation = QPropertyAnimation(self, b"hoverAmount", self)
        self._animation.setDuration(150)
        self._animation.setEasingCurve(QEasingCurve.Type.OutCubic)

    def _get_hover(self):
        return self._hover

    def _set_hover(self, value):
        self._hover = value
        self.update()

    hoverAmount = Property(float, _get_hover, _set_hover)

    def enterEvent(self, event):
        self._animate_hover(1.0)
        super().enterEvent(event)

    def leaveEvent(self, event):
        self._animate_hover(0.0)
        super().leaveEvent(event)

    def _animate_hover(self, target):
        self._animation.stop()
        self._animation.setStartValue(self._hover)
        self._animation.setEndValue(target)
        self._animation.start()

    def label_geometry(self):
        """Return text/icon rectangles with explicit, predictable RTL ordering."""
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        pad = 13 if self.objectName() == "navButton" else 14
        area = self.rect().adjusted(pad, 0, -pad, 0)
        has_icon = not self.icon().isNull()
        has_text = bool(self.text())
        icon_size = self.iconSize()
        icon_width = min(icon_size.width(), area.width()) if has_icon else 0
        icon_height = min(icon_size.height(), max(1, self.height() - 8)) if has_icon else 0
        gap = 8 if has_icon and has_text else 0
        metrics = QFontMetrics(self.font())
        natural_text_width = metrics.horizontalAdvance(self.text()) if has_text else 0
        text_width = min(natural_text_width, max(0, area.width() - icon_width - gap))
        group_width = text_width + icon_width + gap
        start_x = area.right() - group_width + 1 if rtl else area.left()
        center_y = self.height() // 2
        text_rect = QRect(start_x, center_y - metrics.height() // 2, text_width, metrics.height()) if has_text else QRect()
        icon_x = start_x + text_width + gap if rtl else start_x
        icon_rect = QRect(icon_x, center_y - icon_height // 2, icon_width, icon_height) if has_icon else QRect()
        if has_icon and has_text and not rtl:
            text_rect.moveLeft(start_x + icon_width + gap)
        return icon_rect, text_rect

    def paintEvent(self, event):
        del event
        dark = getattr(self.window(), "theme", "dark") == "dark"
        primary = self.objectName() == "primaryButton"
        navigation = self.objectName() == "navButton"
        rect = QRect(self.rect()).adjusted(1, 1, -1, -1)
        if self.isDown():
            rect = rect.adjusted(1, 1, -1, -1)
        radius = 14 if navigation else 13
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        path = QPainterPath(); path.addRoundedRect(rect, radius, radius)

        if primary:
            start = QColor("#8B5CF6" if dark else "#7054CC")
            end = QColor("#38BDF8" if dark else "#348FAE")
            if self.isDown():
                start = QColor("#7C3AED" if dark else "#6043BA")
                end = QColor("#0284C7" if dark else "#28758F")
            gradient = QLinearGradient(rect.topLeft(), rect.topRight())
            gradient.setColorAt(0, start); gradient.setColorAt(1, end)
            border = QColor(255, 255, 255, 120 if dark else 180)
        elif navigation:
            selected = self.isChecked()
            if dark:
                start = QColor(139, 92, 246, 56 if selected else 20 + int(self._hover * 18))
                end = QColor(56, 189, 248, 30 if selected else 12 + int(self._hover * 8))
            else:
                start = QColor(112, 84, 204, 37 if selected else 14 + int(self._hover * 12))
                end = QColor(112, 84, 204, 17 if selected else 8 + int(self._hover * 6))
            gradient = QLinearGradient(rect.topLeft(), rect.bottomRight())
            gradient.setColorAt(0, start); gradient.setColorAt(1, end)
            border = QColor(167, 139, 250, int((58 if selected else 0) + self._hover * 38))
        else:
            top = QColor(255, 255, 255, (34 if dark else 238) + int(self._hover * (20 if dark else 0)))
            bottom = QColor(139, 92, 246, (34 if dark else 26) if self.isDown()
                            else (20 if dark else 14) + int(self._hover * (14 if dark else 10)))
            gradient = QLinearGradient(rect.topLeft(), rect.bottomLeft())
            gradient.setColorAt(0, top); gradient.setColorAt(.18, QColor(top.red(), top.green(), top.blue(), top.alpha() // 2))
            gradient.setColorAt(1, bottom)
            border = QColor(255, 255, 255, (58 if dark else 53) + int(self._hover * 24))
            if self.isDown():
                border = QColor(167, 139, 250, 155)

        painter.fillPath(path, gradient)
        if primary and self._hover > 0:
            painter.fillPath(path, QColor(255, 255, 255, int(18 * self._hover)))
        painter.save(); painter.setClipPath(path)
        sheen = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        sheen.setColorAt(0, QColor(255, 255, 255, 44 if dark else 66))
        sheen.setColorAt(.2, QColor(255, 255, 255, 18 if dark else 34))
        sheen.setColorAt(.42, QColor(255, 255, 255, 0)); sheen.setColorAt(1, QColor(255, 255, 255, 0))
        painter.fillRect(rect, sheen); painter.restore()
        if self.hasFocus():
            border = QColor("#A78BFA" if dark else "#7054CC")
        painter.setBrush(Qt.BrushStyle.NoBrush); painter.setPen(QPen(border, 1.6 if self.hasFocus() else 1.0)); painter.drawPath(path)
        inset = rect.adjusted(1.4, 1.4, -1.4, -1.4)
        if inset.width() > 0 and inset.height() > 0:
            rim = QPainterPath(); rim.addRoundedRect(inset, max(2, radius - 1), max(2, radius - 1))
            painter.setPen(QPen(QColor(255, 255, 255, 26 if dark else 102), .6)); painter.drawPath(rim)
        painter.end()

        icon_rect, text_rect = self.label_geometry()
        if not icon_rect.isNull():
            pixmap = self.icon().pixmap(icon_rect.size(), QIcon.Mode.Normal if self.isEnabled() else QIcon.Mode.Disabled)
            painter = QPainter(self); painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
            painter.drawPixmap(icon_rect, pixmap); painter.end()
        if not text_rect.isNull():
            if primary:
                text_color = QColor("#FFFFFF")
            elif navigation and self.isChecked():
                text_color = QColor("#A78BFA" if dark else "#735CC4")
            else:
                text_color = QColor("#F5F5F7" if dark else "#252238")
            if not self.isEnabled():
                text_color.setAlpha(125)
            painter = QPainter(self); painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)
            painter.setFont(self.font()); painter.setPen(text_color)
            painter.drawText(text_rect, int(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft), self.text())
            painter.end()


class GlassMenuButton(QToolButton):
    """Floating glass menu trigger with a direction-aware animated disclosure."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._arrow_angle = 0.0
        self._arrow_animation = QPropertyAnimation(self, b"arrowAngle", self)
        self._arrow_animation.setDuration(190)
        self._arrow_animation.setEasingCurve(QEasingCurve.Type.OutBack)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover)
        self.setMinimumHeight(42)

    def _get_arrow_angle(self):
        return self._arrow_angle

    def _set_arrow_angle(self, angle):
        self._arrow_angle = angle
        self.update()

    arrowAngle = Property(float, _get_arrow_angle, _set_arrow_angle)

    def set_glass_menu(self, menu):
        self.setMenu(menu)
        menu.aboutToShow.connect(lambda: self._animate_arrow(180))
        menu.aboutToHide.connect(lambda: self._animate_arrow(0))

    def _animate_arrow(self, angle):
        self._arrow_animation.stop()
        self._arrow_animation.setStartValue(self._arrow_angle)
        self._arrow_animation.setEndValue(angle)
        self._arrow_animation.start()

    def arrow_geometry(self):
        """Arrow stays in the outer disclosure gutter in both directions."""
        rect = self.rect().adjusted(1, 1, -1, -1)
        arrow_size, pad = 9, 13
        x = rect.left() + pad if self.layoutDirection() == Qt.LayoutDirection.RightToLeft else rect.right() - pad - arrow_size + 1
        return QRect(x, rect.center().y() - arrow_size // 2, arrow_size, arrow_size)

    def paintEvent(self, event):
        del event
        dark = getattr(self.window(), "theme", "dark") == "dark"
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        rect = QRect(self.rect()).adjusted(1, 1, -1, -1)
        if self.isDown():
            rect = rect.adjusted(1, 1, -1, -1)
        radius = min(16, rect.height() / 2)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        path = QPainterPath(); path.addRoundedRect(rect, radius, radius)
        if dark:
            top = QColor(255, 255, 255, 54 if self.underMouse() else 34)
            bottom = QColor(139, 92, 246, 34 if self.isDown() else 20)
            rim = QColor(255, 255, 255, 82 if self.underMouse() else 58)
            text_color = QColor("#F5F5F7")
        else:
            top = QColor(255, 255, 255, 238)
            bottom = QColor(112, 84, 204, 26 if self.isDown() else 14)
            rim = QColor(112, 84, 204, 82 if self.underMouse() else 53)
            text_color = QColor("#252238")
        gradient = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        gradient.setColorAt(0, top); gradient.setColorAt(.22, QColor(top.red(), top.green(), top.blue(), top.alpha() // 2)); gradient.setColorAt(1, bottom)
        painter.fillPath(path, gradient)
        painter.save(); painter.setClipPath(path)
        sheen = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        sheen.setColorAt(0, QColor(255, 255, 255, 80 if not dark else 44))
        sheen.setColorAt(.3, QColor(255, 255, 255, 0)); sheen.setColorAt(1, QColor(139, 92, 246, 10))
        painter.fillRect(rect, sheen); painter.restore()
        painter.setBrush(Qt.BrushStyle.NoBrush); painter.setPen(QPen(rim, 1)); painter.drawPath(path)

        pad, icon_size, gap, arrow_size = 13, self.iconSize(), 8, 9
        metrics = QFontMetrics(self.font())
        text_width = metrics.horizontalAdvance(self.text())
        icon_width = icon_size.width() if not self.icon().isNull() else 0
        content_gap = gap if icon_width and self.text() else 0
        arrow_rect = self.arrow_geometry()
        y = rect.center().y()
        if rtl:
            arrow_x = arrow_rect.left()
            content_left = arrow_rect.right() + 13
            content_right = rect.right() - pad
            group_width = text_width + content_gap + icon_width
            text_x = content_left + max(0, (content_right - content_left + 1 - group_width) // 2)
            icon_x = text_x + text_width + content_gap
        else:
            arrow_x = arrow_rect.left()
            content_left = rect.left() + pad
            content_right = arrow_rect.left() - 13
            group_width = icon_width + content_gap + text_width
            icon_x = content_left + max(0, (content_right - content_left + 1 - group_width) // 2)
            text_x = icon_x + icon_width + content_gap
        if not self.icon().isNull():
            pixmap = self.icon().pixmap(icon_size, QIcon.Mode.Normal if self.isEnabled() else QIcon.Mode.Disabled)
            painter.drawPixmap(QRect(icon_x, y - icon_size.height() // 2, icon_size.width(), icon_size.height()), pixmap)
        painter.setFont(self.font()); painter.setPen(text_color)
        painter.drawText(QRect(text_x, 0, text_width + 2, self.height()), int(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft), self.text())
        painter.save(); painter.translate(arrow_x + arrow_size / 2, y); painter.rotate(self._arrow_angle)
        chevron = QPainterPath(); chevron.moveTo(-arrow_size / 2, -2); chevron.lineTo(0, 2); chevron.lineTo(arrow_size / 2, -2)
        painter.setPen(QPen(QColor("#A78BFA" if dark else "#7054CC"), 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)); painter.drawPath(chevron); painter.restore(); painter.end()


class GlassMenu(QMenu):
    """Translucent, shadowed popup with a short spring-like reveal."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self._shadow = QGraphicsDropShadowEffect(self)
        self._shadow.setBlurRadius(30); self._shadow.setOffset(0, 12); self._shadow.setColor(QColor(0, 0, 0, 105))
        self.setGraphicsEffect(self._shadow)
        self._reveal = QPropertyAnimation(self, b"windowOpacity", self)
        self._reveal.setDuration(150); self._reveal.setEasingCurve(QEasingCurve.Type.OutCubic)

    def showEvent(self, event):
        super().showEvent(event)
        self._reveal.stop(); self.setWindowOpacity(.68)
        self._reveal.setStartValue(.68); self._reveal.setEndValue(1.0); self._reveal.start()


class GlassComboBox(QComboBox):
    """Glass selector with a stable native popup and explicit RTL-aware layout."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMaxVisibleItems(8)
        self.setMinimumHeight(42)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover)
        self.setMouseTracking(True)
        self.setItemDelegate(GlassComboDelegate(self))

    def enterEvent(self, event):
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        del event
        dark = getattr(self.window(), "theme", "dark") == "dark"
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        rect = self.rect().adjusted(1, 1, -1, -1)
        radius = min(15, rect.height() / 2)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        path = QPainterPath()
        path.addRoundedRect(rect, radius, radius)

        if dark:
            top = QColor(255, 255, 255, 54 if self.underMouse() or self.isEnabled() and self.hasFocus() else 34)
            bottom = QColor(139, 92, 246, 28 if self.isEnabled() else 12)
            rim = QColor(167, 139, 250, 118 if self.hasFocus() else 82 if self.underMouse() else 58)
            foreground = QColor("#F5F5F7")
            muted = QColor("#C4C1CE")
        else:
            top = QColor(255, 255, 255, 244)
            bottom = QColor(112, 84, 204, 22 if self.isEnabled() else 10)
            rim = QColor(112, 84, 204, 135 if self.hasFocus() else 82 if self.underMouse() else 53)
            foreground = QColor("#252238")
            muted = QColor("#625E73")

        gradient = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        gradient.setColorAt(0, top)
        gradient.setColorAt(.22, QColor(top.red(), top.green(), top.blue(), top.alpha() // 2))
        gradient.setColorAt(1, bottom)
        painter.fillPath(path, gradient)
        painter.save()
        painter.setClipPath(path)
        sheen = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        sheen.setColorAt(0, QColor(255, 255, 255, 66 if dark else 116))
        sheen.setColorAt(.2, QColor(255, 255, 255, 18 if dark else 34))
        sheen.setColorAt(1, QColor(255, 255, 255, 0))
        painter.fillRect(rect, sheen)
        painter.restore()
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(rim, 1.0))
        painter.drawPath(path)

        center_y = rect.center().y()
        gutter = 36
        separator_x = rect.left() + gutter if rtl else rect.right() - gutter
        painter.setPen(QPen(QColor(255, 255, 255, 24 if dark else 92), .8))
        painter.drawLine(separator_x, rect.top() + 9, separator_x, rect.bottom() - 9)
        arrow_x = rect.left() + 13 if rtl else rect.right() - 17
        arrow = QPainterPath()
        arrow.moveTo(arrow_x, center_y - 2)
        arrow.lineTo(arrow_x + 4, center_y + 2)
        arrow.lineTo(arrow_x + 8, center_y - 2)
        painter.setPen(QPen(muted, 1.6, Qt.PenStyle.SolidLine,
                            Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.drawPath(arrow)

        pad, gap, icon_width = 14, 9, 18
        icon = self.itemIcon(self.currentIndex()) if self.currentIndex() >= 0 else QIcon()
        has_icon = not icon.isNull()
        if rtl:
            icon_x = rect.right() - pad - icon_width if has_icon else rect.right()
            text_right = icon_x - gap if has_icon else rect.right() - pad
            text_left = separator_x + 11
        else:
            icon_x = rect.left() + pad if has_icon else rect.left()
            text_left = icon_x + icon_width + gap if has_icon else rect.left() + pad
            text_right = separator_x - 11
        if has_icon:
            icon.paint(painter, QRect(icon_x, center_y - 9, icon_width, 18),
                       Qt.AlignmentFlag.AlignCenter,
                       QIcon.Mode.Disabled if not self.isEnabled() else QIcon.Mode.Normal)
        text_rect = QRect(text_left, rect.top(), max(0, text_right - text_left), rect.height())
        painter.setFont(self.font())
        painter.setPen(foreground if self.isEnabled() else muted)
        metrics = QFontMetrics(self.font())
        text = metrics.elidedText(self.currentText(), Qt.TextElideMode.ElideRight,
                                  max(0, text_rect.width()))
        alignment = Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignAbsolute
        alignment |= Qt.AlignmentFlag.AlignRight if rtl else Qt.AlignmentFlag.AlignLeft
        painter.drawText(text_rect, int(alignment), text)
        painter.end()

    def showPopup(self):
        # Keep Qt's native popup window intact. Applying translucency, a graphics
        # effect, or window-opacity animation to its private container can clip
        # the list or render black corners on macOS. The glass treatment belongs
        # to the item view stylesheet; native focus, keyboard, and outside-click
        # dismissal remain reliable.
        super().showPopup()


class GlassColorPicker(QToolButton):
    """Compact color well with a space-efficient, keyboard-friendly swatch grid."""

    colorChanged = Signal(str)

    def __init__(self, colors, initial_color, parent=None):
        super().__init__(parent)
        self._colors = list(colors)
        self._color = initial_color
        self.setObjectName("colorPicker")
        self.setAttribute(Qt.WidgetAttribute.WA_Hover)
        self.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        self.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonIconOnly)
        self.setIconSize(QSize(24, 16))
        self.setMinimumHeight(42)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        self.menu = QMenu(self)
        grid_host = QWidget(self.menu)
        grid = QGridLayout(grid_host)
        grid.setContentsMargins(9, 9, 9, 9)
        grid.setHorizontalSpacing(7)
        grid.setVerticalSpacing(7)
        action = QWidgetAction(self.menu)
        action.setDefaultWidget(grid_host)
        self.menu.addAction(action)
        self.setMenu(self.menu)
        for index, color in enumerate(self._colors):
            swatch = QToolButton(grid_host)
            swatch.setObjectName("colorSwatch")
            swatch.setFixedSize(38, 24)
            swatch.setAccessibleName(color)
            swatch.setToolTip(color)
            swatch.setStyleSheet(
                "QToolButton { background:%s; border:1px solid rgba(255,255,255,150); "
                "border-radius:7px; padding:0; } QToolButton:hover { border:2px solid white; }"
                % color
            )
            swatch.clicked.connect(lambda checked=False, value=color: self.set_color(value))
            grid.addWidget(swatch, index // 3, index % 3)
        self.set_color(initial_color, emit=False)

    def currentData(self):
        return self._color

    def set_color(self, color, emit=True):
        if color not in self._colors:
            return
        self._color = color
        self.setToolTip(color)
        self.setAccessibleName(color)
        self.update()
        if emit:
            self.colorChanged.emit(color)

    def paintEvent(self, event):
        del event
        dark = getattr(self.window(), "theme", "dark") == "dark"
        rtl = self.layoutDirection() == Qt.LayoutDirection.RightToLeft
        rect = self.rect().adjusted(1, 1, -1, -1)
        if self.isDown():
            rect = rect.adjusted(1, 1, -1, -1)
        radius = min(13, rect.height() / 2)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        path = QPainterPath()
        path.addRoundedRect(rect, radius, radius)
        if dark:
            top = QColor(255, 255, 255, 54 if self.underMouse() else 34)
            bottom = QColor(139, 92, 246, 34 if self.isDown() else 20)
            rim = QColor(255, 255, 255, 82 if self.underMouse() else 58)
            foreground = QColor("#F5F5F7")
        else:
            top = QColor(255, 255, 255, 238)
            bottom = QColor(112, 84, 204, 26 if self.isDown() else 14)
            rim = QColor(112, 84, 204, 82 if self.underMouse() else 53)
            foreground = QColor("#252238")
        gradient = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        gradient.setColorAt(0, top)
        gradient.setColorAt(.24, QColor(top.red(), top.green(), top.blue(), top.alpha() // 2))
        gradient.setColorAt(1, bottom)
        painter.fillPath(path, gradient)
        painter.save()
        painter.setClipPath(path)
        sheen = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        sheen.setColorAt(0, QColor(255, 255, 255, 66 if dark else 116))
        sheen.setColorAt(.2, QColor(255, 255, 255, 18 if dark else 34))
        sheen.setColorAt(1, QColor(255, 255, 255, 0))
        painter.fillRect(rect, sheen)
        painter.restore()
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(rim, 1.0))
        painter.drawPath(path)

        center_y = rect.center().y()
        swatch_size = QSize(26, 16)
        outer_pad = 13
        swatch_x = rect.right() - outer_pad - swatch_size.width() if rtl else rect.left() + outer_pad
        swatch = QRect(swatch_x, center_y - swatch_size.height() // 2,
                       swatch_size.width(), swatch_size.height())
        painter.setPen(QPen(QColor(255, 255, 255, 205), 1.0))
        painter.setBrush(QColor(self._color))
        painter.drawRoundedRect(swatch, 4, 4)

        arrow_x = rect.left() + 11 if rtl else rect.right() - 15
        arrow = QPainterPath()
        arrow.moveTo(arrow_x, center_y - 2)
        arrow.lineTo(arrow_x + 4, center_y + 2)
        arrow.lineTo(arrow_x + 8, center_y - 2)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(foreground, 1.5, Qt.PenStyle.SolidLine,
                            Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin))
        painter.drawPath(arrow)
        text_left = rect.left() + (27 if rtl else outer_pad + swatch_size.width() + 12)
        text_right = rect.right() - (outer_pad + swatch_size.width() + 12 if rtl else 27)
        text_rect = QRect(text_left, rect.top(), max(0, text_right - text_left), rect.height())
        painter.setPen(foreground)
        painter.drawText(text_rect, int(Qt.AlignmentFlag.AlignVCenter |
                                        (Qt.AlignmentFlag.AlignRight if rtl else Qt.AlignmentFlag.AlignLeft) |
                                        Qt.AlignmentFlag.AlignAbsolute), self._color)
        painter.end()


class GlassComboDelegate(QStyledItemDelegate):
    """Paint calm, rounded popup rows instead of the platform's harsh highlight."""

    def paint(self, painter, option, index):
        style = QStyleOptionViewItem(option)
        self.initStyleOption(style, index)
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        row = style.rect.adjusted(4, 2, -4, -2)
        hovered = bool(style.state & QStyle.StateFlag.State_MouseOver)
        selected = bool(style.state & QStyle.StateFlag.State_Selected) or hovered
        dark = getattr(self.parent().window(), "theme", "dark") == "dark"
        if selected:
            tint = QColor(139, 92, 246, 43 if dark else 32)
            painter.setBrush(tint)
            painter.setPen(QPen(QColor(167, 139, 250, 52 if dark else 54), .7))
            painter.drawRoundedRect(row, 9, 9)

        rtl = style.direction == Qt.LayoutDirection.RightToLeft
        pad, gap, icon_width = 9, 8, 18
        icon = index.data(Qt.ItemDataRole.DecorationRole)
        has_icon = isinstance(icon, QIcon) and not icon.isNull()
        icon_width = icon_width if has_icon else 0
        text_rect = row.adjusted(pad, 0, -pad, 0)
        if has_icon:
            icon_x = row.right() - pad - icon_width if rtl else row.left() + pad
            icon_rect = QRect(icon_x, row.center().y() - 8, icon_width, 16)
            icon.paint(painter, icon_rect, Qt.AlignmentFlag.AlignCenter,
                       QIcon.Mode.Normal, QIcon.State.On if selected else QIcon.State.Off)
            if rtl:
                text_rect.setRight(icon_rect.left() - gap)
            else:
                text_rect.setLeft(icon_rect.right() + gap)

        foreground = index.data(Qt.ItemDataRole.ForegroundRole)
        if isinstance(foreground, QColor):
            text_color = foreground
        elif selected:
            text_color = QColor("#D8C9FF" if dark else "#5B43A5")
        else:
            text_color = QColor("#F5F5F7" if dark else "#252238")
        painter.setFont(style.font)
        painter.setPen(text_color)
        alignment = Qt.AlignmentFlag.AlignVCenter | (Qt.AlignmentFlag.AlignRight if rtl else Qt.AlignmentFlag.AlignLeft)
        painter.drawText(text_rect, int(alignment), style.text)
        painter.restore()

    def sizeHint(self, option, index):
        hint = super().sizeHint(option, index)
        hint.setHeight(36)
        return hint


class GlassPanel(QFrame):
    """Layered tinted glass with a specular rim and animated hover lift."""

    _RADII = {"sidebar": 26, "glassCard": 22, "metricCard": 18, "datasetCard": 16}

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFrameShape(QFrame.Shape.NoFrame)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover)
        self.setMouseTracking(True)
        self._glow = 0.0
        self._hover_animation = QPropertyAnimation(self, b"glow", self)
        self._hover_animation.setDuration(180)
        self._hover_animation.setEasingCurve(QEasingCurve.Type.OutCubic)
        self._shadow_effect = None
        self._tracked_children = set()

    def configure_shadow(self, effect):
        self._shadow_effect = effect
        self._update_shadow()

    def register_hover_children(self):
        """Track descendants so cards respond when controls cover their surface."""
        for child in self.findChildren(QWidget):
            key = id(child)
            if key not in self._tracked_children:
                child.installEventFilter(self)
                self._tracked_children.add(key)

    def eventFilter(self, watched, event):
        if event.type() in (QEvent.Type.Enter, QEvent.Type.HoverEnter):
            self._animate_glow(1.0)
        elif event.type() in (QEvent.Type.Leave, QEvent.Type.HoverLeave):
            QTimer.singleShot(70, self._sync_hover)
        return super().eventFilter(watched, event)

    def enterEvent(self, event):
        self._animate_glow(1.0)
        super().enterEvent(event)

    def leaveEvent(self, event):
        QTimer.singleShot(70, self._sync_hover)
        super().leaveEvent(event)

    def _sync_hover(self):
        hovered = QApplication.widgetAt(QCursor.pos())
        self._animate_glow(1.0 if hovered is self or (hovered and self.isAncestorOf(hovered)) else 0.0)

    def _animate_glow(self, value):
        self._hover_animation.stop()
        self._hover_animation.setStartValue(self._glow)
        self._hover_animation.setEndValue(value)
        self._hover_animation.start()

    def _get_glow(self):
        return self._glow

    def _set_glow(self, value):
        self._glow = value
        self._update_shadow()
        self.update()

    glow = Property(float, _get_glow, _set_glow)

    def _update_shadow(self):
        if self._shadow_effect is None:
            return
        self._shadow_effect.setBlurRadius(24 + 11 * self._glow)
        self._shadow_effect.setOffset(QPointF(0, 8 - 2 * self._glow))

    def paintEvent(self, event):
        del event
        mode = getattr(self.window(), "theme", "dark")
        dark = mode == "dark"
        role = self.objectName()
        radius = self._RADII.get(role, 18)
        rect = self.rect().adjusted(.7, .7, -.7, -.7)
        if rect.width() <= 0 or rect.height() <= 0:
            return

        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
        path = QPainterPath()
        path.addRoundedRect(rect, radius, radius)

        if dark:
            top = QColor(35, 31, 49, 238 if role == "sidebar" else 229)
            bottom = QColor(15, 15, 23, 239 if role == "sidebar" else 226)
            rim_base = QColor(255, 255, 255, 52)
            rim_glow = QColor(167, 139, 250, 70)
            inner_rim = QColor(255, 255, 255, 15)
        else:
            top = QColor(255, 254, 255, 238 if role == "sidebar" else 229)
            bottom = QColor(246, 244, 251, 231 if role != "datasetCard" else 216)
            rim_base = QColor(255, 255, 255, 229)
            rim_glow = QColor(112, 84, 204, 61)
            inner_rim = QColor(255, 255, 255, 161)
        if role == "datasetCard":
            top.setAlpha(max(0, top.alpha() - 12))
            bottom.setAlpha(max(0, bottom.alpha() - 9))

        base = QLinearGradient(rect.topLeft(), rect.bottomRight())
        base.setColorAt(0, top)
        base.setColorAt(.45, QColor(top.red(), top.green(), top.blue(), int(top.alpha() * .94)))
        base.setColorAt(1, bottom)
        painter.fillPath(path, base)

        # Soft, clipped ambient tints create visible depth without obscuring text.
        painter.save()
        painter.setClipPath(path)
        glow = QRadialGradient(rect.topLeft(), max(rect.width(), rect.height()) * .78)
        glow.setColorAt(0, QColor(139, 92, 246, int((36 if dark else 24) + self._glow * 16)))
        glow.setColorAt(1, QColor(139, 92, 246, 0))
        painter.fillRect(rect, glow)
        reflection = QLinearGradient(rect.topLeft(), rect.bottomLeft())
        reflection.setColorAt(0, QColor(255, 255, 255, 24 if dark else 76))
        reflection.setColorAt(.12, QColor(255, 255, 255, 6 if dark else 19))
        reflection.setColorAt(.34, QColor(255, 255, 255, 0))
        painter.fillRect(rect, reflection)
        painter.restore()

        border = QLinearGradient(rect.topLeft(), rect.bottomRight())
        border.setColorAt(0, rim_base)
        border.setColorAt(.45, rim_glow)
        border.setColorAt(1, QColor(rim_base.red(), rim_base.green(), rim_base.blue(), max(12, rim_base.alpha() // 2)))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.setPen(QPen(border, 1.0))
        painter.drawPath(path)

        inset = rect.adjusted(1.5, 1.5, -1.5, -1.5)
        if inset.width() > 0 and inset.height() > 0:
            inner = QPainterPath()
            inner.addRoundedRect(inset, max(2, radius - 1.3), max(2, radius - 1.3))
            painter.setPen(QPen(inner_rim, .65))
            painter.drawPath(inner)

        # A fine top highlight is the glass's specular edge.
        highlight = QLinearGradient(rect.topLeft(), rect.topRight())
        peak_alpha = int((46 if dark else 112) + self._glow * 72)
        highlight.setColorAt(0, QColor(255, 255, 255, 0))
        highlight.setColorAt(.18, QColor(255, 255, 255, peak_alpha // 2))
        highlight.setColorAt(.5, QColor(255, 255, 255, peak_alpha))
        highlight.setColorAt(.82, QColor(167, 139, 250, peak_alpha // 2))
        highlight.setColorAt(1, QColor(255, 255, 255, 0))
        painter.setPen(QPen(highlight, 1.0))
        painter.drawLine(QPointF(rect.left() + radius, rect.top() + .6), QPointF(rect.right() - radius, rect.top() + .6))
        painter.end()
