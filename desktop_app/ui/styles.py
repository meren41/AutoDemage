APP_STYLE = """
QWidget {
    background-color: #0b1020;
    color: #e6ecff;
    font-family: "Segoe UI", "Inter", Arial, sans-serif;
    font-size: 13px;
}

QLabel {
    background: transparent;
    border: none;
}

QLabel#SidebarWordmark {
    font-family: "Segoe UI", "Inter", "Montserrat", Arial, sans-serif;
    font-size: 28px;
    font-weight: 900;
    letter-spacing: 1px;
    color: #ffffff;
    padding: 6px 0;
}

QMainWindow {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:1,
        stop:0 #0a0f20,
        stop:0.55 #0d1530,
        stop:1 #141a3a
    );
}

QFrame#Sidebar {
    background: qlineargradient(
        x1:0, y1:0, x2:0, y2:1,
        stop:0 #0d142a,
        stop:1 #0a1124
    );
    border: none;
    border-right: 1px solid rgba(255,255,255,0.05);
}

QFrame#BrandBadge {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:1,
        stop:0 #4f6bff,
        stop:1 #8b5cf6
    );
    border-radius: 14px;
    border: none;
}

QLabel#BrandLetter {
    color: white;
    font-size: 22px;
    font-weight: 800;
    background: transparent;
}

QFrame#Divider {
    background: rgba(255,255,255,0.06);
    max-height: 1px;
    min-height: 1px;
    border: none;
}

QFrame#Card {
    background: rgba(17, 24, 49, 0.78);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 20px;
}

QLabel#BrandTitle {
    font-size: 20px;
    font-weight: 800;
    color: #ffffff;
    letter-spacing: 0.3px;
    background: transparent;
}

QLabel#BrandSubtitle {
    font-size: 11px;
    color: #8795c2;
    letter-spacing: 0.6px;
    background: transparent;
}

QLabel#SidebarGroup {
    color: #6f7ea8;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.2px;
    background: transparent;
    padding: 4px 8px;
}

QLabel#PageTitle {
    font-size: 26px;
    font-weight: 800;
    color: #ffffff;
    background: transparent;
    letter-spacing: 0.2px;
}

QLabel#SectionTitle {
    font-size: 17px;
    font-weight: 700;
    color: #ffffff;
    background: transparent;
}

QLabel#Muted {
    color: #8795c2;
    font-size: 12px;
    background: transparent;
}

QLabel#ResultKey {
    color: #7a8bb8;
    font-size: 12px;
    font-weight: 500;
    background: transparent;
}

QLabel#ResultValue {
    font-size: 14px;
    font-weight: 600;
    color: #ffffff;
    background: transparent;
}

QLabel#StatusPill {
    background-color: rgba(148, 163, 184, 0.16);
    color: #cbd5ff;
    border: 1px solid rgba(148, 163, 184, 0.22);
    border-radius: 999px;
    padding: 8px 16px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.3px;
}

QPushButton {
    background-color: rgba(255,255,255,0.04);
    color: #e6ecff;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 11px 16px;
}

QPushButton:hover {
    background-color: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.14);
}

QPushButton#PrimaryButton {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 #4f6bff,
        stop:1 #7c5cff
    );
    color: white;
    border: none;
    font-weight: 700;
    font-size: 13px;
    border-radius: 14px;
    padding: 13px 20px;
}

QPushButton#PrimaryButton:hover {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 #3b55e8,
        stop:1 #6c49f0
    );
}

QPushButton#PrimaryButton:pressed {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 #2f45cc,
        stop:1 #5a3be0
    );
}

QPushButton#GhostButton {
    background: rgba(255,255,255,0.04);
    color: #c7d0ee;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 14px;
    padding: 13px 20px;
    font-weight: 600;
}

QPushButton#GhostButton:hover {
    background: rgba(255,255,255,0.08);
    color: #ffffff;
}

QFrame#VehicleBar {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(79, 107, 255, 0.06),
        stop:1 rgba(139, 92, 246, 0.04));
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px;
}

QFrame#TogglePillGroup {
    background: rgba(0,0,0,0.18);
    border: 1px solid rgba(255,255,255,0.05);
    border-radius: 12px;
}

QPushButton#TogglePill {
    background: transparent;
    color: #8795c2;
    border: 1px solid transparent;
    border-radius: 9px;
    padding: 7px 16px;
    font-size: 12px;
    font-weight: 600;
}

QPushButton#TogglePill:hover {
    color: #e6ecff;
    background: rgba(255,255,255,0.04);
}

QPushButton#TogglePill:checked {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #4f6bff,
        stop:1 #8b5cf6);
    color: #ffffff;
    border: 1px solid rgba(139, 92, 246, 0.45);
}

QFrame#VBarDivider {
    background: rgba(255,255,255,0.07);
    max-width: 1px;
}

QLabel#OwnCarDot {
    color: #8b5cf6;
    font-size: 14px;
    background: transparent;
}

QLabel#OwnCarInfo {
    color: #e6ecff;
    font-size: 13px;
    font-weight: 600;
    background: transparent;
}

QLabel#OwnCarHintInline {
    color: #d4b650;
    font-size: 12px;
    font-style: italic;
    background: transparent;
}

QComboBox#VBarCombo {
    background: rgba(255,255,255,0.04);
    color: #e6ecff;
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 9px;
    padding: 6px 12px;
    font-size: 12px;
    min-height: 18px;
}

QComboBox#VBarCombo:focus, QComboBox#VBarCombo:on {
    border: 1px solid rgba(124, 140, 255, 0.55);
    background: rgba(255,255,255,0.06);
}

QComboBox#VBarCombo::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 22px;
    border: none;
    background: transparent;
}

QComboBox#VBarCombo::down-arrow {
    image: none;
    width: 0px;
    height: 0px;
    border-left: 4px solid transparent;
    border-right: 4px solid transparent;
    border-top: 5px solid #8795c2;
    margin-right: 8px;
}

QPushButton#MenuButton {
    text-align: left;
    padding: 12px 16px;
    border-radius: 12px;
    background: transparent;
    color: #a8b4dc;
    border: 1px solid transparent;
    font-weight: 500;
    font-size: 13px;
}

QPushButton#MenuButton:hover {
    background: rgba(255,255,255,0.04);
    color: #e6ecff;
}

QPushButton#MenuButtonActive {
    text-align: left;
    padding: 12px 16px;
    border-radius: 12px;
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(79, 107, 255, 0.22),
        stop:1 rgba(124, 92, 255, 0.14)
    );
    color: #ffffff;
    border: 1px solid rgba(124, 140, 255, 0.28);
    font-weight: 700;
    font-size: 13px;
}

QPushButton#LinkButton {
    background: transparent;
    color: #a8b4dc;
    border: none;
    padding: 6px;
    font-weight: 500;
    font-size: 12px;
}

QPushButton#LinkButton:hover {
    color: #ffffff;
    background: transparent;
    border: none;
}

QPushButton#MarketLinkButton {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(79, 107, 255, 0.18),
        stop:1 rgba(139, 92, 246, 0.18));
    color: #e6ecff;
    border: 1px solid rgba(139, 92, 246, 0.35);
    border-radius: 8px;
    padding: 5px 14px;
    font-weight: 600;
    font-size: 12px;
    min-height: 22px;
}

QPushButton#MarketLinkButton:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #4f6bff,
        stop:1 #8b5cf6);
    color: #ffffff;
    border: 1px solid rgba(139, 92, 246, 0.6);
}

QPushButton#MarketLinkButton:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #3f57e0,
        stop:1 #7c4ee0);
}

/* ===== Orijinal Parça & Boya (OEM Bayi Linkleri) ===== */
QPushButton#OemChip {
    background: rgba(139, 92, 246, 0.10);
    color: #d6deff;
    border: 1px solid rgba(139, 92, 246, 0.28);
    border-radius: 10px;
    padding: 9px 14px;
    font-size: 12px;
    font-weight: 600;
    text-align: left;
}
QPushButton#OemChip:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(79, 107, 255, 0.28),
        stop:1 rgba(139, 92, 246, 0.28));
    color: #ffffff;
    border: 1px solid rgba(139, 92, 246, 0.55);
}
QPushButton#OemChip:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 #3f57e0,
        stop:1 #7c4ee0);
    color: #ffffff;
}
QPushButton#OemChip:disabled {
    background: rgba(255,255,255,0.03);
    color: #5b6a96;
    border: 1px solid rgba(255,255,255,0.06);
}

QLineEdit {
    background: rgba(255,255,255,0.04);
    color: #e6ecff;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 12px;
    padding: 12px 14px;
    font-size: 13px;
    selection-background-color: rgba(124, 140, 255, 0.35);
}

QLineEdit:focus {
    border: 1px solid rgba(124, 140, 255, 0.55);
    background: rgba(255,255,255,0.06);
}

QComboBox {
    background: rgba(255,255,255,0.04);
    color: #e6ecff;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 12px;
    padding: 10px 14px;
    font-size: 13px;
}

QComboBox:focus, QComboBox:on {
    border: 1px solid rgba(124, 140, 255, 0.55);
    background: rgba(255,255,255,0.06);
}

QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 28px;
    border: none;
    background: transparent;
}

QComboBox::down-arrow {
    image: none;
    width: 0px;
    height: 0px;
    border-left: 5px solid transparent;
    border-right: 5px solid transparent;
    border-top: 6px solid #8795c2;
    margin-right: 10px;
}

QComboBox QAbstractItemView {
    background: #161a2e;
    color: #e6ecff;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 10px;
    padding: 6px;
    outline: 0;
    selection-background-color: rgba(124, 140, 255, 0.25);
    selection-color: #ffffff;
}

QComboBox QAbstractItemView::item {
    padding: 8px 10px;
    border-radius: 8px;
    min-height: 26px;
}

QComboBox QAbstractItemView::item:hover {
    background: rgba(124, 140, 255, 0.18);
}

QLabel#FormLabel {
    color: #8795c2;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.8px;
    background: transparent;
}

QLabel#UserGreeting {
    color: #e6ecff;
    font-size: 13px;
    font-weight: 600;
    background: transparent;
}

QListWidget {
    background-color: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px;
    padding: 8px;
}

QListWidget::item {
    padding: 10px 12px;
    border-radius: 8px;
}

QListWidget::item:hover {
    background: rgba(255,255,255,0.04);
}

QListWidget#HistoryList {
    background-color: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px;
    padding: 10px;
}
QListWidget#HistoryList::item {
    padding: 12px 14px;
    margin: 4px 0;
    border-radius: 12px;
    color: #e6ecff;
    font-size: 13px;
}
QListWidget#HistoryList::item:hover {
    background: rgba(139, 92, 246, 0.10);
}
QListWidget#HistoryList::item:selected {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(79, 107, 255, 0.25),
        stop:1 rgba(139, 92, 246, 0.25));
    color: #ffffff;
}

QTableWidget {
    background-color: rgba(255,255,255,0.02);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 14px;
    gridline-color: rgba(255,255,255,0.04);
    padding: 6px;
}

QTableWidget::item {
    padding: 8px;
}

QHeaderView::section {
    background-color: transparent;
    color: #8795c2;
    padding: 10px 12px;
    border: none;
    border-bottom: 1px solid rgba(255,255,255,0.06);
    font-weight: 700;
    font-size: 11px;
    letter-spacing: 0.6px;
}

QScrollArea {
    border: none;
    background: transparent;
}

QLabel#ImagePlaceholder {
    background: qlineargradient(
        x1:0, y1:0, x2:1, y2:1,
        stop:0 rgba(79, 107, 255, 0.05),
        stop:1 rgba(124, 92, 255, 0.04)
    );
    border: 2px dashed rgba(145, 178, 255, 0.22);
    border-radius: 18px;
    color: #8795c2;
    font-size: 13px;
    font-weight: 500;
}

/* ===== Location Card ===== */
QFrame#LocationCard {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(79, 107, 255, 0.10),
        stop:1 rgba(139, 92, 246, 0.10));
    border: 1px solid rgba(139, 92, 246, 0.22);
    border-radius: 14px;
}
QLabel#LocationPin { font-size: 20px; }
QLabel#LocationTitle { color: #a8b4dc; font-size: 11px; font-weight: 600; letter-spacing: 0.5px; }
QLabel#LocationValue { color: #e6ecff; font-size: 15px; font-weight: 600; }
QPushButton#LocationRefreshBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4f6bff, stop:1 #8b5cf6);
    color: #ffffff; border: none; border-radius: 10px;
    padding: 9px 18px; font-weight: 600; font-size: 12px; min-height: 26px;
}
QPushButton#LocationRefreshBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5f7bff, stop:1 #9b6cf6);
}
QPushButton#LocationRefreshBtn:disabled {
    background: rgba(255,255,255,0.06); color: #7c88b5;
}

/* ===== Mechanic Card ===== */
QScrollArea#MechanicsScroll { background: transparent; border: none; }
QScrollArea#MechanicsScroll > QWidget > QWidget { background: transparent; }
QFrame#MechanicCard {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px;
}
QFrame#MechanicCard:hover {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(139, 92, 246, 0.35);
}
QLabel#MechanicName { color: #e6ecff; font-size: 15px; font-weight: 700; }
QLabel#MechanicRating { color: #fbbf24; font-size: 12px; font-weight: 600; }
QLabel#MechanicOnline { color: #4ade80; font-size: 11px; font-weight: 600; }
QLabel#MechanicOffline { color: #94a3b8; font-size: 11px; font-weight: 600; }
QLabel#MechanicMeta { color: #a8b4dc; font-size: 12px; }
QLabel#MechanicAddress { color: #c5cde8; font-size: 12px; }
QLabel#MechanicBrands { color: #8ea0d5; font-size: 11px; font-style: italic; }
QPushButton#ChatOpenBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #10b981, stop:1 #059669);
    color: #ffffff; border: none; border-radius: 10px;
    padding: 10px 20px; font-weight: 600; font-size: 13px; min-height: 30px; min-width: 120px;
}
QPushButton#ChatOpenBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #34d399, stop:1 #10b981);
}

/* ===== Chat Dialog ===== */
QDialog#ChatDialog { background: #0b1020; }
QFrame#ChatHeader {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #1a2142, stop:1 #232a56);
    border-bottom: 1px solid rgba(255,255,255,0.08);
}
QLabel#ChatName { color: #ffffff; font-size: 15px; font-weight: 700; }
QLabel#ChatStatusOnline { color: #4ade80; font-size: 11px; font-weight: 600; }
QLabel#ChatStatusOffline { color: #94a3b8; font-size: 11px; font-weight: 600; }
QScrollArea#ChatScroll { background: #0b1020; border: none; }
QWidget#ChatBackground { background: #0b1020; }

QFrame#UserBubble {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4f6bff, stop:1 #8b5cf6);
    border-radius: 14px;
    border-bottom-right-radius: 4px;
}
QFrame#MechanicBubble {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 14px;
    border-bottom-left-radius: 4px;
}
QFrame#UserBubble QLabel#BubbleText,
QFrame#MechanicBubble QLabel#BubbleText { color: #ffffff; font-size: 13px; }
QFrame#UserBubble QLabel#BubbleTime { color: rgba(255,255,255,0.75); font-size: 10px; }
QFrame#MechanicBubble QLabel#BubbleTime { color: #8ea0d5; font-size: 10px; }
QFrame#UserBubble QLabel#AttachmentChip,
QFrame#MechanicBubble QLabel#AttachmentChip {
    background: rgba(0,0,0,0.25); color: #ffffff;
    border-radius: 8px; padding: 6px 10px;
    font-size: 12px; font-weight: 600;
}
QFrame#UserBubble QLabel#AttachmentSummary,
QFrame#MechanicBubble QLabel#AttachmentSummary {
    color: rgba(255,255,255,0.9); font-size: 11px;
    padding: 4px 4px 0 4px;
}
QLabel#TypingIndicator {
    color: #8ea0d5; font-size: 11px; font-style: italic;
    padding: 4px 12px; background: rgba(255,255,255,0.04);
    border-radius: 10px;
}

QFrame#ChatInputBar {
    background: #121830;
    border-top: 1px solid rgba(255,255,255,0.08);
}
QLineEdit#ChatInput {
    background: rgba(255,255,255,0.06); color: #e6ecff;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 18px; padding: 8px 14px; font-size: 13px; min-height: 26px;
}
QLineEdit#ChatInput:focus { border: 1px solid rgba(139, 92, 246, 0.55); }
QPushButton#ChatAttachBtn {
    background: rgba(16, 185, 129, 0.15); color: #34d399;
    border: 1px solid rgba(16, 185, 129, 0.35); border-radius: 18px;
    padding: 7px 14px; font-size: 12px; font-weight: 600;
}
QPushButton#ChatAttachBtn:hover {
    background: rgba(16, 185, 129, 0.28); color: #ffffff;
}
QPushButton#ChatAttachBtn:disabled {
    background: rgba(255,255,255,0.04); color: #6b7599;
    border: 1px solid rgba(255,255,255,0.08);
}
QPushButton#ChatSendBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4f6bff, stop:1 #8b5cf6);
    color: #ffffff; border: none; border-radius: 21px;
    font-size: 16px; font-weight: 700;
}
QPushButton#ChatSendBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5f7bff, stop:1 #9b6cf6);
}

/* ===== Mesajlarım (Conversation List) ===== */
QFrame#StatPill {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 14px;
}
QLabel#StatPillValue {
    color: #ffffff;
    font-size: 18px;
    font-weight: 800;
}
QLabel#StatPillLabel {
    color: #8795c2;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 0.2px;
}
QFrame#ConversationCard {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
}
QFrame#ConversationCard:hover {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(139, 92, 246, 0.35);
}
QFrame#ConversationCardUnread {
    background: rgba(79, 107, 255, 0.08);
    border: 1px solid rgba(79, 107, 255, 0.32);
    border-radius: 16px;
}
QFrame#ConversationCardUnread:hover {
    background: rgba(79, 107, 255, 0.13);
    border: 1px solid rgba(139, 92, 246, 0.5);
}
QLabel#ConversationName {
    color: #ffffff;
    font-size: 14px;
    font-weight: 700;
}
QLabel#ConversationSeparator {
    color: #4b5a86;
    font-size: 11px;
}
QLabel#ConversationSpecialty {
    color: #8ea0d5;
    font-size: 11px;
    font-weight: 600;
}
QLabel#ConversationTime {
    color: #7a8bb8;
    font-size: 11px;
    font-weight: 600;
}
QLabel#ConversationPreviewIcon {
    color: #6f7ea8;
    font-size: 12px;
}
QLabel#ConversationPreview {
    color: #a8b4dc;
    font-size: 12px;
}
QLabel#ConversationBadge {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #ef4444, stop:1 #f59e0b);
    color: #ffffff;
    border-radius: 12px;
    font-size: 11px;
    font-weight: 800;
}
QLabel#ConversationChevron {
    color: #4b5a86;
    font-size: 22px;
    font-weight: 400;
}
QLabel#ConvoStatusOnline {
    background: #34d399;
    border: 2px solid #0d1530;
    border-radius: 7px;
}
QLabel#ConvoStatusOffline {
    background: #5b6a96;
    border: 2px solid #0d1530;
    border-radius: 7px;
}
QFrame#MessagesEmptyState {
    background: transparent;
}
QLabel#MessagesEmptyIcon {
    color: #8b5cf6;
    font-size: 34px;
    background: rgba(139, 92, 246, 0.12);
    border-radius: 30px;
    min-width: 60px;
    max-width: 60px;
    min-height: 60px;
    max-height: 60px;
    qproperty-alignment: AlignCenter;
}
QLabel#MessagesEmptyTitle {
    color: #ffffff;
    font-size: 15px;
    font-weight: 700;
}

/* ===== Notification Bell ===== */
QPushButton#NotificationBtn {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 20px;
    font-size: 16px;
    padding: 0px;
}
QPushButton#NotificationBtn:hover {
    background: rgba(255,255,255,0.09);
    border: 1px solid rgba(139, 92, 246, 0.4);
}
QLabel#NotificationBadge {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #ef4444, stop:1 #f59e0b);
    border: 2px solid #0d1530;
    border-radius: 6px;
}

/* ===== Tamirhane Gelen Kutusu (Inbox Chat) ===== */
QFrame#InboxOwnBubble {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4f6bff, stop:1 #8b5cf6);
    border-radius: 16px;
    border-bottom-right-radius: 4px;
}
QFrame#InboxCustomerBubble {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 16px;
    border-bottom-left-radius: 4px;
}
QFrame#InboxOwnBubble QLabel#InboxBubbleMeta { color: rgba(255,255,255,0.78); font-size: 10px; font-weight: 700; letter-spacing: 0.3px; }
QFrame#InboxCustomerBubble QLabel#InboxBubbleMeta { color: #8ea0d5; font-size: 10px; font-weight: 700; letter-spacing: 0.3px; }
QFrame#InboxOwnBubble QLabel#InboxBubbleText,
QFrame#InboxCustomerBubble QLabel#InboxBubbleText { color: #ffffff; font-size: 13px; }
QFrame#InboxOwnBubble QLabel#InboxAttachmentChip,
QFrame#InboxCustomerBubble QLabel#InboxAttachmentChip {
    background: rgba(0,0,0,0.22); color: #ffffff;
    border-radius: 9px; padding: 6px 10px;
    font-size: 12px; font-weight: 700;
}
QFrame#InboxOwnBubble QLabel#InboxAttachmentSummary,
QFrame#InboxCustomerBubble QLabel#InboxAttachmentSummary {
    color: rgba(255,255,255,0.85); font-size: 11px; padding: 2px 2px 0 2px;
}
QPushButton#InboxReportLink {
    background: rgba(0,0,0,0.18);
    color: #ffffff;
    border: 1px solid rgba(255,255,255,0.22);
    border-radius: 9px;
    padding: 7px 12px;
    font-size: 11px;
    font-weight: 700;
    text-align: left;
    margin-top: 2px;
}
QPushButton#InboxReportLink:hover {
    background: rgba(0,0,0,0.30);
    border: 1px solid rgba(255,255,255,0.4);
}

QFrame#WorkshopReplyBar {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 18px;
}
QLineEdit#WorkshopReplyInput {
    background: rgba(255,255,255,0.05);
    color: #e6ecff;
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 18px;
    padding: 10px 16px;
    font-size: 13px;
    min-height: 26px;
    selection-background-color: rgba(124, 140, 255, 0.35);
}
QLineEdit#WorkshopReplyInput:focus {
    border: 1px solid rgba(139, 92, 246, 0.55);
    background: rgba(255,255,255,0.08);
}
QPushButton#WorkshopReplyBtn {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4f6bff, stop:1 #8b5cf6);
    color: #ffffff;
    border: none;
    border-radius: 21px;
    font-size: 16px;
    font-weight: 700;
}
QPushButton#WorkshopReplyBtn:hover {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #5f7bff, stop:1 #9b6cf6);
}
QPushButton#WorkshopReplyBtn:pressed {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #3f57e0, stop:1 #7c4ee0);
}

/* ===== Report Picker Dialog ===== */
QDialog#ReportPickerDialog {
    background: #0d1430;
}
QLabel#PickerTitle {
    color: #e6ecff; font-size: 16px; font-weight: 700;
}
QLabel#PickerHint {
    color: #8ea0d5; font-size: 12px;
}
QListWidget#ReportPickerList {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 6px;
    color: #e6ecff;
    font-size: 13px;
}
QListWidget#ReportPickerList::item {
    padding: 10px 12px;
    border-radius: 8px;
    margin: 2px 0;
}
QListWidget#ReportPickerList::item:hover {
    background: rgba(139, 92, 246, 0.12);
}
QListWidget#ReportPickerList::item:selected {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
        stop:0 rgba(79, 107, 255, 0.35),
        stop:1 rgba(139, 92, 246, 0.35));
    color: #ffffff;
}
"""