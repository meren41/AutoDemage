from PyQt6.QtCore import Qt, QTimer, QSize
from PyQt6.QtGui import QPixmap, QPainter, QColor, QFont, QIcon
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit,
    QScrollArea, QWidget, QFrame, QSizePolicy, QListWidget, QListWidgetItem,
    QDialogButtonBox
)

from services.mock_data import (
    get_conversation, add_message, generate_mock_reply
)


class ReportPickerDialog(QDialog):
    def __init__(self, report_payloads, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Gönderilecek Raporu Seçin")
        self.setObjectName("ReportPickerDialog")
        self.setModal(True)
        self.resize(520, 440)
        self.selected_payload = None

        lay = QVBoxLayout(self)
        lay.setContentsMargins(20, 20, 20, 20)
        lay.setSpacing(12)

        title = QLabel("Kayıtlı Analiz Raporları")
        title.setObjectName("PickerTitle")
        hint = QLabel("Tamirciye göndermek istediğiniz raporu seçin.")
        hint.setObjectName("PickerHint")
        hint.setWordWrap(True)

        self.list_widget = QListWidget()
        self.list_widget.setObjectName("ReportPickerList")
        self.list_widget.setCursor(Qt.CursorShape.PointingHandCursor)
        for i, p in enumerate(report_payloads):
            date = p.get("date", "")
            title_text = p.get("title", "Analiz Raporu")
            price = p.get("price_hint", "")
            label = f"{title_text}"
            if date:
                label = f"[{date}]  {label}"
            if price:
                label += f"    •  {price}"
            item = QListWidgetItem(label)
            item.setData(Qt.ItemDataRole.UserRole, i)
            self.list_widget.addItem(item)
        if report_payloads:
            self.list_widget.setCurrentRow(0)
        self.list_widget.itemDoubleClicked.connect(lambda _it: self._accept())

        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | QDialogButtonBox.StandardButton.Cancel
        )
        buttons.button(QDialogButtonBox.StandardButton.Ok).setText("Gönder")
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setText("İptal")
        buttons.accepted.connect(self._accept)
        buttons.rejected.connect(self.reject)

        lay.addWidget(title)
        lay.addWidget(hint)
        lay.addWidget(self.list_widget, 1)
        lay.addWidget(buttons)

        self._payloads = report_payloads

    def _accept(self):
        item = self.list_widget.currentItem()
        if item is None:
            self.reject()
            return
        idx = item.data(Qt.ItemDataRole.UserRole)
        if idx is None or idx < 0 or idx >= len(self._payloads):
            self.reject()
            return
        self.selected_payload = self._payloads[idx]
        self.accept()


def _make_avatar(color_hex, initial, size=44):
    pm = QPixmap(size, size)
    pm.fill(Qt.GlobalColor.transparent)
    p = QPainter(pm)
    p.setRenderHint(QPainter.RenderHint.Antialiasing)
    p.setBrush(QColor(color_hex))
    p.setPen(Qt.PenStyle.NoPen)
    p.drawEllipse(0, 0, size, size)
    p.setPen(QColor("#ffffff"))
    f = QFont("Segoe UI", int(size * 0.42), QFont.Weight.Bold)
    p.setFont(f)
    p.drawText(pm.rect(), Qt.AlignmentFlag.AlignCenter, initial)
    p.end()
    return pm


class _MessageBubble(QFrame):
    def __init__(self, message, is_user, parent=None):
        super().__init__(parent)
        self.setObjectName("UserBubble" if is_user else "MechanicBubble")
        self.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(14, 9, 14, 8)
        lay.setSpacing(4)

        attachment = message.get("attachment")
        if attachment:
            at_label = QLabel(f"📎  {attachment['title']}")
            at_label.setObjectName("AttachmentChip")
            at_label.setWordWrap(True)
            lay.addWidget(at_label)
            if attachment.get("summary"):
                sm = QLabel(attachment["summary"])
                sm.setObjectName("AttachmentSummary")
                sm.setWordWrap(True)
                lay.addWidget(sm)

        if message.get("text"):
            txt = QLabel(message["text"])
            txt.setWordWrap(True)
            txt.setObjectName("BubbleText")
            txt.setMaximumWidth(460)
            lay.addWidget(txt)

        time_lbl = QLabel(message.get("time", ""))
        time_lbl.setObjectName("BubbleTime")
        time_lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
        lay.addWidget(time_lbl)


class ChatDialog(QDialog):
    def __init__(self, mechanic, report_payloads=None, parent=None):
        super().__init__(parent)
        self.mechanic = mechanic
        self.report_payloads = list(report_payloads or [])
        self.last_sent_payload = None
        self.setWindowTitle(f"Sohbet — {mechanic['name']}")
        self.setModal(False)
        self.resize(560, 720)
        self.setObjectName("ChatDialog")

        root = QVBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        root.addWidget(self._build_header())
        root.addWidget(self._build_messages_area(), 1)
        root.addWidget(self._build_input_bar())

        self._refresh_messages()
        if not get_conversation(mechanic["id"]):
            QTimer.singleShot(400, self._send_mechanic_greeting)

    def _build_header(self):
        header = QFrame()
        header.setObjectName("ChatHeader")
        lay = QHBoxLayout(header)
        lay.setContentsMargins(16, 12, 16, 12)
        lay.setSpacing(12)

        initial = self.mechanic["name"][:1].upper()
        avatar = QLabel()
        avatar.setPixmap(_make_avatar(self.mechanic["color"], initial, 44))
        avatar.setFixedSize(44, 44)

        info = QVBoxLayout()
        info.setSpacing(2)
        name = QLabel(self.mechanic["name"])
        name.setObjectName("ChatName")
        status_text = "● Çevrimiçi" if self.mechanic.get("online") else "● Çevrimdışı"
        status = QLabel(f"{status_text}  •  {self.mechanic.get('specialty','')}")
        status.setObjectName("ChatStatusOnline" if self.mechanic.get("online") else "ChatStatusOffline")
        info.addWidget(name)
        info.addWidget(status)

        lay.addWidget(avatar)
        lay.addLayout(info, 1)
        return header

    def _build_messages_area(self):
        self.scroll = QScrollArea()
        self.scroll.setObjectName("ChatScroll")
        self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        container = QWidget()
        container.setObjectName("ChatBackground")
        self.msg_layout = QVBoxLayout(container)
        self.msg_layout.setContentsMargins(16, 16, 16, 16)
        self.msg_layout.setSpacing(10)
        self.msg_layout.addStretch(1)

        self.scroll.setWidget(container)
        return self.scroll

    def _build_input_bar(self):
        bar = QFrame()
        bar.setObjectName("ChatInputBar")
        lay = QHBoxLayout(bar)
        lay.setContentsMargins(12, 10, 12, 12)
        lay.setSpacing(8)

        self.btn_attach = QPushButton("📎 Rapor Gönder")
        self.btn_attach.setObjectName("ChatAttachBtn")
        self.btn_attach.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_attach.clicked.connect(self._send_report)
        if not self.report_payloads:
            self.btn_attach.setEnabled(False)
            self.btn_attach.setToolTip("Kayıtlı analiz raporu yok. Önce bir analiz yapıp kaydedin.")

        self.input = QLineEdit()
        self.input.setObjectName("ChatInput")
        self.input.setPlaceholderText("Mesajınızı yazın...")
        self.input.returnPressed.connect(self._send_text)

        self.btn_send = QPushButton("➤")
        self.btn_send.setObjectName("ChatSendBtn")
        self.btn_send.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_send.setFixedSize(42, 42)
        self.btn_send.clicked.connect(self._send_text)

        lay.addWidget(self.btn_attach)
        lay.addWidget(self.input, 1)
        lay.addWidget(self.btn_send)
        return bar

    def _append_bubble(self, message):
        is_user = message.get("sender") == "user"
        bubble = _MessageBubble(message, is_user)
        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        if is_user:
            row.addStretch(1)
            row.addWidget(bubble)
        else:
            row.addWidget(bubble)
            row.addStretch(1)
        wrapper = QWidget()
        wrapper.setLayout(row)
        insert_at = self.msg_layout.count() - 1
        self.msg_layout.insertWidget(insert_at, wrapper)
        QTimer.singleShot(50, lambda: self.scroll.verticalScrollBar().setValue(
            self.scroll.verticalScrollBar().maximum()
        ))

    def _refresh_messages(self):
        while self.msg_layout.count() > 1:
            item = self.msg_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()
        for msg in get_conversation(self.mechanic["id"]):
            self._append_bubble(msg)

    def _send_mechanic_greeting(self):
        from services.mock_data import add_message
        msg = add_message(self.mechanic["id"], "mechanic", generate_mock_reply(
            self.mechanic["id"], "", has_attachment=False
        ))
        self._append_bubble(msg)

    def _send_text(self):
        text = self.input.text().strip()
        if not text:
            return
        self.input.clear()
        msg = add_message(self.mechanic["id"], "user", text)
        self._append_bubble(msg)
        self._schedule_mock_reply(text, has_attachment=False)

    def _send_report(self):
        if not self.report_payloads:
            return
        if len(self.report_payloads) == 1:
            payload = self.report_payloads[0]
        else:
            picker = ReportPickerDialog(self.report_payloads, parent=self)
            if picker.exec() != QDialog.DialogCode.Accepted or picker.selected_payload is None:
                return
            payload = picker.selected_payload

        self.last_sent_payload = payload
        summary = payload.get("summary", "")
        title = payload.get("title", "Analiz Raporu")
        msg = add_message(
            self.mechanic["id"],
            "user",
            "Analiz raporumu gönderiyorum. Fiyat alabilir miyim?",
            attachment={"title": title, "summary": summary},
        )
        self._append_bubble(msg)
        self._schedule_mock_reply("", has_attachment=True)

    def _schedule_mock_reply(self, user_text, has_attachment):
        self._show_typing_indicator()
        QTimer.singleShot(1400, lambda: self._deliver_mock_reply(user_text, has_attachment))

    def _show_typing_indicator(self):
        self._typing_widget = QLabel("yazıyor…")
        self._typing_widget.setObjectName("TypingIndicator")
        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.addWidget(self._typing_widget)
        row.addStretch(1)
        w = QWidget()
        w.setLayout(row)
        self._typing_holder = w
        insert_at = self.msg_layout.count() - 1
        self.msg_layout.insertWidget(insert_at, w)
        QTimer.singleShot(60, lambda: self.scroll.verticalScrollBar().setValue(
            self.scroll.verticalScrollBar().maximum()
        ))

    def _deliver_mock_reply(self, user_text, has_attachment):
        if hasattr(self, "_typing_holder") and self._typing_holder is not None:
            self._typing_holder.deleteLater()
            self._typing_holder = None

        price_hint = None
        hint_source = self.last_sent_payload or (self.report_payloads[0] if self.report_payloads else None)
        if hint_source and (has_attachment or "fiyat" in user_text.lower() or "anlaş" in user_text.lower()):
            price_hint = hint_source.get("price_hint")

        reply_text = generate_mock_reply(
            self.mechanic["id"], user_text,
            has_attachment=has_attachment, price_hint=price_hint,
        )
        msg = add_message(self.mechanic["id"], "mechanic", reply_text)
        self._append_bubble(msg)
