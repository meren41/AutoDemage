import datetime
import os
import re
from services.damage_detector import DamageDetector

from PyQt6.QtCore import Qt, QSize, QUrl, QTimer
from PyQt6.QtGui import QPixmap, QPainter, QPainterPath, QIcon, QColor, QFont, QDesktopServices
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QPushButton,
    QFileDialog, QFrame, QStackedWidget, QListWidget, QListWidgetItem,
    QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox, QGridLayout,
    QDialog, QLineEdit, QComboBox, QButtonGroup, QScrollArea, QSizePolicy,
    QApplication, QSpinBox
)


CAR_BRANDS = [
    ("BMW", "#1c69d4"),
    ("Mercedes-Benz", "#262626"),
    ("Audi", "#bb0a30"),
    ("Volkswagen", "#151f5d"),
    ("Porsche", "#d5001c"),
    ("Ford", "#003478"),
    ("Toyota", "#eb0a1e"),
    ("Honda", "#cc0000"),
    ("Hyundai", "#002c5f"),
    ("Kia", "#0b1f3a"),
    ("Nissan", "#c3002f"),
    ("Mazda", "#101f4b"),
    ("Volvo", "#2a2a2a"),
    ("Tesla", "#e31937"),
    ("Renault", "#2b2b2b"),
    ("Peugeot", "#0050a0"),
    ("Citroën", "#a30000"),
    ("Opel", "#2f2f2f"),
    ("Fiat", "#a61e22"),
    ("Škoda", "#4ba82e"),
    ("SEAT", "#d9272e"),
    ("Dacia", "#50534a"),
    ("Togg", "#0a2e4f"),
]

YEAR_OPTIONS = [str(y) for y in range(datetime.datetime.now().year, 1989, -1)]

BRAND_MODELS = {
    "BMW": [
        "1 Serisi", "2 Serisi", "2 Serisi Active Tourer", "2 Serisi Gran Coupé",
        "3 Serisi", "3 Serisi Touring", "3 Serisi GT", "4 Serisi Coupé", "4 Serisi Cabrio", "4 Serisi Gran Coupé",
        "5 Serisi", "5 Serisi Touring", "5 Serisi GT", "6 Serisi Coupé", "6 Serisi Cabrio", "6 Serisi Gran Coupé", "6 Serisi GT",
        "7 Serisi", "8 Serisi Coupé", "8 Serisi Cabrio", "8 Serisi Gran Coupé",
        "X1", "X2", "X3", "X4", "X5", "X6", "X7", "XM",
        "Z3", "Z4", "i3", "i4", "i5", "i7", "i8", "iX", "iX1", "iX2", "iX3",
        "M2", "M3", "M4", "M5", "M6", "M8", "X3 M", "X4 M", "X5 M", "X6 M",
    ],
    "Mercedes-Benz": [
        "A-Serisi Hatchback", "A-Serisi Sedan", "B-Serisi",
        "C-Serisi Sedan", "C-Serisi Coupé", "C-Serisi Cabrio", "C-Serisi T-Model",
        "CLA Coupé", "CLA Shooting Brake",
        "E-Serisi Sedan", "E-Serisi Coupé", "E-Serisi Cabrio", "E-Serisi T-Model", "E-Serisi All-Terrain",
        "CLS", "S-Serisi", "S-Serisi Coupé", "S-Serisi Cabrio", "Maybach S-Serisi",
        "SL", "SLC", "SLK", "AMG GT", "AMG GT 4 Kapılı",
        "GLA", "GLB", "GLC", "GLC Coupé", "GLE", "GLE Coupé", "GLS", "G-Serisi",
        "EQA", "EQB", "EQC", "EQE", "EQE SUV", "EQS", "EQS SUV", "EQV",
        "V-Serisi", "Vito", "Sprinter", "Citan",
    ],
    "Audi": [
        "A1", "A1 Sportback", "A1 allstreet",
        "A3", "A3 Sportback", "A3 Sedan", "A3 Cabrio",
        "A4", "A4 Avant", "A4 allroad",
        "A5 Coupé", "A5 Sportback", "A5 Cabrio",
        "A6", "A6 Avant", "A6 allroad", "A7 Sportback",
        "A8", "A8 L",
        "Q2", "Q3", "Q3 Sportback", "Q4 e-tron", "Q4 Sportback e-tron",
        "Q5", "Q5 Sportback", "Q7", "Q8", "Q8 e-tron", "Q8 Sportback e-tron",
        "e-tron GT", "RS3", "RS4", "RS5", "RS6", "RS7", "RSQ3", "RSQ8",
        "S3", "S4", "S5", "S6", "S7", "S8", "SQ5", "SQ7", "SQ8",
        "TT", "TTS", "TT RS", "R8",
    ],
    "Volkswagen": [
        "up!", "Polo", "Polo GTI",
        "Golf", "Golf Variant", "Golf GTI", "Golf R", "e-Golf",
        "Jetta", "Bora", "Passat", "Passat Variant", "Arteon", "Arteon Shooting Brake", "CC",
        "Scirocco", "Beetle", "New Beetle", "Eos", "Phaeton",
        "T-Cross", "Taigo", "T-Roc", "T-Roc Cabrio",
        "Tiguan", "Tiguan Allspace", "Touareg", "Atlas", "Atlas Cross Sport", "Teramont",
        "Touran", "Sharan", "Caddy", "Caddy Maxi", "Transporter", "Multivan", "California", "Crafter", "Amarok",
        "ID.3", "ID.4", "ID.5", "ID.6", "ID.7", "ID. Buzz",
    ],
    "Porsche": [
        "911 Carrera", "911 Carrera S", "911 Targa", "911 Turbo", "911 GT3", "911 GT3 RS", "911 GT2 RS", "911 Dakar",
        "718 Cayman", "718 Cayman S", "718 Cayman GT4", "718 Boxster", "718 Boxster S", "718 Spyder",
        "Cayenne", "Cayenne Coupé", "Cayenne Turbo",
        "Macan", "Macan S", "Macan GTS", "Macan Turbo",
        "Panamera", "Panamera Sport Turismo", "Panamera Turbo",
        "Taycan", "Taycan Cross Turismo", "Taycan Sport Turismo", "Taycan Turbo S",
    ],
    "Ford": [
        "Ka", "Ka+", "Fiesta", "Fiesta ST", "Fusion",
        "Focus", "Focus Wagon", "Focus ST", "Focus RS", "Focus Active",
        "Mondeo", "Mondeo Wagon", "Taurus", "Galaxy", "S-Max", "C-Max", "Grand C-Max", "B-Max",
        "EcoSport", "Puma", "Kuga", "Edge", "Escape", "Explorer", "Bronco", "Bronco Sport", "Expedition",
        "Mustang", "Mustang Mach-E", "GT",
        "Ranger", "Ranger Raptor", "F-150", "F-150 Lightning", "Maverick",
        "Transit", "Transit Custom", "Transit Courier", "Transit Connect",
        "Tourneo Custom", "Tourneo Courier", "Tourneo Connect",
    ],
    "Toyota": [
        "Aygo", "Aygo X", "Yaris", "Yaris Cross", "Yaris GR",
        "Corolla", "Corolla Hatchback", "Corolla Touring Sports", "Corolla Cross", "Auris", "Auris Touring Sports",
        "Avensis", "Camry", "Prius", "Prius+", "Mirai",
        "C-HR", "bZ4X", "RAV4", "Highlander", "Fortuner", "4Runner", "Land Cruiser", "Land Cruiser Prado", "Sequoia",
        "Hilux", "Tacoma", "Tundra",
        "Proace", "Proace City", "Proace Verso", "Proace City Verso",
        "Supra", "GR86", "GR Yaris", "GR Corolla",
    ],
    "Honda": [
        "Jazz", "Jazz Crosstar", "Fit", "City",
        "Civic", "Civic Type R", "Civic Tourer", "Accord", "Insight", "Legend",
        "HR-V", "ZR-V", "CR-V", "CR-V Hybrid", "Pilot", "Passport", "Ridgeline",
        "e", "e:Ny1", "Clarity", "NSX", "S2000",
    ],
    "Hyundai": [
        "i10", "i20", "i20 N", "i20 Active", "i30", "i30 Fastback", "i30 Wagon", "i30 N", "i40",
        "Accent", "Accent Blue", "Accent Era", "Elantra", "Sonata", "Azera", "Grandeur", "Genesis",
        "Getz", "Matrix", "ix20", "ix35", "Veloster", "Veloster N",
        "Bayon", "Kona", "Kona N", "Kona Electric", "Tucson", "Santa Fe", "Palisade",
        "IONIQ", "IONIQ 5", "IONIQ 5 N", "IONIQ 6",
        "H-1", "H350", "Staria",
    ],
    "Kia": [
        "Picanto", "Rio", "Rio X-Line", "Stonic", "Soul", "Soul EV",
        "Ceed", "Ceed SW", "ProCeed", "XCeed", "Forte", "K3", "K5", "Optima", "Stinger", "Cadenza",
        "Niro", "Niro EV", "Sportage", "Sorento", "Telluride", "Mohave",
        "EV6", "EV6 GT", "EV9",
        "Carens", "Carnival", "Sedona",
    ],
    "Nissan": [
        "Micra", "Note", "Tiida", "Almera", "Sunny", "Sentra", "Pulsar",
        "Leaf", "Ariya", "Juke", "Kicks",
        "Qashqai", "X-Trail", "Rogue", "Rogue Sport", "Murano", "Pathfinder", "Terrano", "Patrol", "Armada",
        "370Z", "400Z", "Z", "GT-R",
        "Navara", "Frontier", "NP300", "Titan",
        "NV200", "NV300", "NV400", "Interstar", "Primastar", "Townstar",
    ],
    "Mazda": [
        "Mazda2", "Mazda2 Hybrid", "Mazda3", "Mazda3 Sedan", "Mazda5", "Mazda6", "Mazda6 Wagon",
        "MX-5", "MX-5 RF", "MX-30", "RX-8",
        "CX-3", "CX-30", "CX-5", "CX-50", "CX-60", "CX-70", "CX-80", "CX-90",
        "BT-50", "Tribute",
    ],
    "Volvo": [
        "S40", "S60", "S80", "S90",
        "V40", "V50", "V60", "V60 Cross Country", "V70", "V90", "V90 Cross Country",
        "XC40", "XC40 Recharge", "XC60", "XC70", "XC90",
        "C30", "C40 Recharge", "C70",
        "EX30", "EX40", "EX90", "EC40",
    ],
    "Tesla": [
        "Model S", "Model S Plaid", "Model 3", "Model 3 Performance",
        "Model X", "Model X Plaid", "Model Y", "Model Y Performance",
        "Cybertruck", "Roadster", "Semi",
    ],
    "Renault": [
        "Twingo", "Clio", "Clio Estate", "Clio RS", "Symbol", "Thalia", "Taliant", "Fluence",
        "Megane", "Megane Sedan", "Megane Estate", "Megane Coupé", "Megane RS", "Megane E-Tech", "Laguna", "Talisman",
        "Captur", "Kadjar", "Koleos", "Arkana", "Austral", "Espace", "Scénic", "Grand Scénic", "Rafale",
        "Zoe", "Twizy", "Kangoo", "Kangoo Express", "Trafic", "Master", "Dokker",
        "Latitude", "Safrane",
    ],
    "Peugeot": [
        "108", "208", "208 GTi", "e-208", "301", "308", "308 SW", "308 GTi",
        "408", "408 Hybrid", "508", "508 SW", "508 PSE", "607",
        "1007", "2008", "e-2008", "3008", "3008 Hybrid", "4008", "5008", "Traveller",
        "Partner", "Partner Tepee", "Rifter", "RCZ",
        "Bipper", "Expert", "Boxer",
    ],
    "Citroën": [
        "C1", "C2", "C3", "C3 Aircross", "C3 Picasso", "C4", "C4 Cactus", "C4 Picasso", "C4 Spacetourer",
        "C4 X", "C5", "C5 Aircross", "C5 X", "C6", "C8", "DS3", "DS4", "DS5",
        "ë-C3", "ë-C4", "ë-C4 X",
        "Berlingo", "Berlingo Van", "SpaceTourer", "Jumpy", "Jumper", "Nemo",
    ],
    "Opel": [
        "Adam", "Karl", "Agila", "Corsa", "Corsa-e", "Astra", "Astra Sports Tourer", "Astra OPC",
        "Vectra", "Insignia", "Insignia Sports Tourer", "Insignia Country Tourer", "Signum", "Omega",
        "Meriva", "Zafira", "Zafira Tourer", "Zafira Life", "Antara",
        "Mokka", "Mokka-e", "Crossland", "Grandland", "Grandland Hybrid", "Frontera",
        "Combo", "Combo Life", "Vivaro", "Movano", "GT", "Manta",
    ],
    "Fiat": [
        "Panda", "Panda Cross", "500", "500e", "500X", "500L", "500L Living", "500C", "600", "600e",
        "Punto", "Grande Punto", "Punto Evo", "Linea", "Siena", "Albea",
        "Tipo", "Tipo Cross", "Egea", "Egea Cross", "Egea Station Wagon", "Bravo", "Stilo", "Marea",
        "Doblo", "Doblo Cargo", "Fiorino", "Qubo", "Ulysse", "Multipla", "Idea",
        "Ducato", "Scudo", "Talento", "Strada", "Fullback",
        "124 Spider", "Barchetta", "Coupé",
    ],
    "Škoda": [
        "Citigo", "Citigo-e iV", "Fabia", "Fabia Combi", "Rapid", "Rapid Spaceback",
        "Scala", "Octavia", "Octavia Combi", "Octavia RS", "Superb", "Superb Combi",
        "Roomster", "Yeti",
        "Kamiq", "Karoq", "Kodiaq", "Enyaq iV", "Enyaq Coupé iV",
    ],
    "SEAT": [
        "Mii", "Mii electric", "Ibiza", "Ibiza SC", "Ibiza ST", "Cordoba",
        "Leon", "Leon SC", "Leon ST", "Leon Cupra", "Toledo", "Exeo", "Altea", "Altea XL",
        "Arona", "Ateca", "Tarraco", "Alhambra",
    ],
    "Dacia": [
        "Sandero", "Sandero Stepway", "Logan", "Logan MCV", "Logan Pick-Up",
        "Duster", "Duster Pick-Up", "Dokker", "Dokker Van", "Lodgy",
        "Jogger", "Spring", "Bigster",
    ],
    "Togg": [
        "T10X", "T10X V1", "T10X V2", "T10F", "T10F Fastback",
    ],
}


def make_rounded_pixmap(source_path, size, radius=None):
    if not source_path:
        return None
    source = QPixmap(source_path)
    if source.isNull():
        return None

    scaled = source.scaled(
        size, size,
        Qt.AspectRatioMode.KeepAspectRatioByExpanding,
        Qt.TransformationMode.SmoothTransformation,
    )

    result = QPixmap(size, size)
    result.fill(Qt.GlobalColor.transparent)

    painter = QPainter(result)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setRenderHint(QPainter.RenderHint.SmoothPixmapTransform)
    path = QPainterPath()
    r = radius if radius is not None else size / 2
    path.addRoundedRect(0.0, 0.0, float(size), float(size), float(r), float(r))
    painter.setClipPath(path)

    x_offset = (scaled.width() - size) // 2
    y_offset = (scaled.height() - size) // 2
    painter.drawPixmap(-x_offset, -y_offset, scaled)
    painter.end()

    return result


def _brand_slug(name):
    s = name.lower()
    replacements = {"ş": "s", "ç": "c", "ğ": "g", "ı": "i", "ö": "o", "ü": "u", "š": "s", "ë": "e"}
    for src, dst in replacements.items():
        s = s.replace(src, dst)
    s = re.sub(r"[^a-z0-9]+", "_", s)
    return s.strip("_")


def _generate_brand_icon(letter, hex_color, size=28):
    pixmap = QPixmap(size, size)
    pixmap.fill(Qt.GlobalColor.transparent)

    painter = QPainter(pixmap)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.setRenderHint(QPainter.RenderHint.TextAntialiasing)

    painter.setPen(Qt.PenStyle.NoPen)
    painter.setBrush(QColor(hex_color))
    painter.drawEllipse(0, 0, size, size)

    painter.setPen(QColor("#ffffff"))
    font = QFont("Segoe UI", int(size * 0.48))
    font.setBold(True)
    painter.setFont(font)
    painter.drawText(pixmap.rect(), Qt.AlignmentFlag.AlignCenter, letter.upper())
    painter.end()

    return QIcon(pixmap)


def load_brand_icon(name, hex_color, size=28):
    logos_dir = os.path.join(os.path.dirname(__file__), "..", "assets", "car_logos")
    asset_path = os.path.normpath(os.path.join(logos_dir, f"{_brand_slug(name)}.png"))
    if os.path.exists(asset_path):
        pixmap = QPixmap(asset_path)
        if not pixmap.isNull():
            return QIcon(pixmap.scaled(
                size, size,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            ))
    return _generate_brand_icon(name[:1], hex_color, size)


def get_brand_color(name):
    for brand_name, color in CAR_BRANDS:
        if brand_name == name:
            return color
    return "#4f6bff"


def _app_logo_path():
    return os.path.normpath(os.path.join(
        os.path.dirname(__file__), "..", "assets", "app_logo.png"
    ))


def make_app_logo_label(max_width, max_height=None):
    path = _app_logo_path()
    if not os.path.exists(path):
        return None
    pm = QPixmap(path)
    if pm.isNull():
        return None
    w = max_width
    h = max_height if max_height is not None else max_width
    scaled = pm.scaled(
        w, h,
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation,
    )
    lbl = QLabel()
    lbl.setPixmap(scaled)
    lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
    lbl.setObjectName("AppLogo")
    return lbl


from ui.styles import APP_STYLE
from ui.chat_dialog import ChatDialog, _make_avatar
from services.mock_data import (
    get_mock_analysis_result,
    get_mock_repairers,
    get_marketplace_prices_for_parts,
    get_brand_tier_label,
    get_oem_links_for_parts,
    register_user,
    register_mechanic,
    login_user,
    get_user_location,
    set_user_location,
    detect_user_location_ip,
    geocode_address,
    get_nearby_mechanics,
    get_mechanic_by_id,
    get_mechanic_inbox,
    update_mechanic_profile,
    add_message,
    get_user_conversations,
    mark_conversation_read,
    has_unread_messages,
)


MENU_ITEMS = [
    ("\u2756", "Hasar Analizi"),
    ("\u25CE", "En Yakın Tamirciler"),
    ("✉", "Mesajlarım"),
    ("\u25A3", "Parça Fiyat Karşılaştırma"),
    ("\u29C9", "Geçmiş Hasar Kayıtları"),
    ("\u2692", "Tamirhanem"),
]


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Akıllı Otomotiv Hasar Tespit ve Maliyet Tahmin Sistemi")
        self.resize(1450, 900)
        self.setStyleSheet(APP_STYLE)
        self.current_image_path = None
        self.last_analysis = None
        self.last_vehicle = None
        self.saved_analysis = None
        self.history_entries = []
        self.current_user = None
        self.detector = DamageDetector()
        self.last_annotated_image_path = None

        self.init_ui()

        self.notif_timer = QTimer(self)
        self.notif_timer.setInterval(4000)
        self.notif_timer.timeout.connect(self.refresh_notification_badge)
        self.notif_timer.start()

    def init_ui(self):
        self.outer_stack = QStackedWidget()
        self.setCentralWidget(self.outer_stack)

        self.auth_view = self.build_auth_view()
        self.app_view = self.build_app_view()

        self.outer_stack.addWidget(self.auth_view)
        self.outer_stack.addWidget(self.app_view)
        self.outer_stack.setCurrentIndex(0)

    def build_app_view(self):
        root = QWidget()
        main_layout = QHBoxLayout(root)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        self.sidebar = self.build_sidebar()
        self.content_area = self.build_content_area()

        main_layout.addWidget(self.sidebar, 0)
        main_layout.addWidget(self.content_area, 1)
        return root

    def build_sidebar(self):
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(260)

        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(20, 26, 20, 22)
        layout.setSpacing(10)

        wordmark = QLabel(
            '<span style="color:#e1c864;">A</span>'
            '<span style="color:#ffffff;">uto </span>'
            '<span style="color:#e1c864;">D</span>'
            '<span style="color:#ffffff;">emage</span>'
        )
        wordmark.setObjectName("SidebarWordmark")
        wordmark.setTextFormat(Qt.TextFormat.RichText)
        wordmark.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(wordmark)
        layout.addSpacing(20)

        group_label = QLabel("MENÜ")
        group_label.setObjectName("SidebarGroup")
        layout.addWidget(group_label)

        self.menu_buttons = []
        for index, (icon, label) in enumerate(MENU_ITEMS):
            btn = QPushButton(f"  {icon}   {label}")
            btn.setObjectName("MenuButtonActive" if index == 0 else "MenuButton")
            btn.setCursor(Qt.CursorShape.PointingHandCursor)
            btn.clicked.connect(lambda _=False, i=index: self.switch_page(i))
            layout.addWidget(btn)
            self.menu_buttons.append(btn)

        (self.btn_analysis, self.btn_repairers, self.btn_messages, self.btn_market,
         self.btn_history, self.btn_workshop) = self.menu_buttons
        self.btn_workshop.setVisible(False)

        layout.addStretch()

        divider = QFrame()
        divider.setObjectName("Divider")
        layout.addWidget(divider)
        layout.addSpacing(10)

        footer = QLabel("YOLOv8 hasar tespit modeli aktif.")
        footer.setObjectName("Muted")
        footer.setWordWrap(True)
        layout.addWidget(footer)

        return sidebar

    def build_content_area(self):
        wrapper = QWidget()
        wrapper_layout = QVBoxLayout(wrapper)
        wrapper_layout.setContentsMargins(0, 0, 0, 0)
        wrapper_layout.setSpacing(0)

        user_strip = self.build_user_strip()

        self.pages = QStackedWidget()

        self.analysis_page = self.build_analysis_page()
        self.repairers_page = self.build_repairers_page()
        self.messages_page = self.build_messages_page()
        self.market_page = self.build_marketplace_page()
        self.history_page = self.build_history_page()
        self.workshop_page = self.build_mechanic_workshop_page()

        self.pages.addWidget(self.analysis_page)
        self.pages.addWidget(self.repairers_page)
        self.pages.addWidget(self.messages_page)
        self.pages.addWidget(self.market_page)
        self.pages.addWidget(self.history_page)
        self.pages.addWidget(self.workshop_page)

        wrapper_layout.addWidget(user_strip)
        wrapper_layout.addWidget(self.pages)

        return wrapper

    def build_user_strip(self):
        strip = QWidget()
        strip.setFixedHeight(68)
        layout = QHBoxLayout(strip)
        layout.setContentsMargins(36, 18, 36, 0)
        layout.setSpacing(12)

        layout.addStretch()

        self.notif_wrap = QWidget()
        self.notif_wrap.setFixedSize(40, 40)

        self.notif_btn = QPushButton("🔔", self.notif_wrap)
        self.notif_btn.setObjectName("NotificationBtn")
        self.notif_btn.setGeometry(0, 0, 40, 40)
        self.notif_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.notif_btn.setToolTip("Mesajlarım")
        self.notif_btn.clicked.connect(self.open_messages_shortcut)

        self.notif_badge = QLabel("", self.notif_wrap)
        self.notif_badge.setObjectName("NotificationBadge")
        self.notif_badge.setFixedSize(11, 11)
        self.notif_badge.move(26, 3)
        self.notif_badge.setVisible(False)

        layout.addWidget(self.notif_wrap)
        layout.addSpacing(2)

        self.user_avatar = QLabel()
        self.user_avatar.setObjectName("UserAvatar")
        self.user_avatar.setFixedSize(40, 40)
        self.user_avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.user_greeting = QLabel("Hoşgeldin")
        self.user_greeting.setObjectName("UserGreeting")

        self.profile_button = QPushButton("Profil")
        self.profile_button.setObjectName("GhostButton")
        self.profile_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.profile_button.clicked.connect(self.open_profile_dialog)

        self.logout_button = QPushButton("Çıkış Yap")
        self.logout_button.setObjectName("GhostButton")
        self.logout_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.logout_button.clicked.connect(self.handle_logout)

        layout.addWidget(self.user_avatar)
        layout.addWidget(self.user_greeting)
        layout.addSpacing(6)
        layout.addWidget(self.profile_button)
        layout.addWidget(self.logout_button)

        return strip

    def refresh_user_strip(self):
        user = self.current_user or {}
        first_name = user.get("first_name", "")
        last_name = user.get("last_name", "")
        full_name = f"{first_name} {last_name}".strip() or "Kullanıcı"
        self.user_greeting.setText(f"Hoşgeldin, {full_name}")

        photo = user.get("photo_path") or ""
        rounded = make_rounded_pixmap(photo, 40)
        if rounded is not None:
            self.user_avatar.setPixmap(rounded)
            self.user_avatar.setText("")
            self.user_avatar.setStyleSheet("")
        else:
            initial = (first_name[:1] or "K").upper()
            self.user_avatar.setPixmap(QPixmap())
            self.user_avatar.setText(initial)
            self.user_avatar.setStyleSheet(
                "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, "
                "stop:0 #4f6bff, stop:1 #8b5cf6); "
                "color: white; font-weight: 800; font-size: 16px; "
                "border-radius: 20px;"
            )

    def build_page_header(self, title_text):
        header = QVBoxLayout()
        header.setSpacing(4)
        title = QLabel(title_text)
        title.setObjectName("PageTitle")
        header.addWidget(title)
        return header

    def build_analysis_page(self):
        page = QWidget()
        page_layout = QVBoxLayout(page)
        page_layout.setContentsMargins(36, 34, 36, 28)
        page_layout.setSpacing(18)

        page_layout.addLayout(self.build_page_header("Hasar Analizi"))
        page_layout.addWidget(self._build_vehicle_card())

        body = QHBoxLayout()
        body.setSpacing(22)

        left_card = QFrame()
        left_card.setObjectName("Card")
        left_layout = QVBoxLayout(left_card)
        left_layout.setContentsMargins(24, 22, 24, 22)
        left_layout.setSpacing(16)

        left_title = QLabel("Araç Görseli Yükle")
        left_title.setObjectName("SectionTitle")

        left_desc = QLabel("Kazalı aracın görselini yükleyin ve analizi başlatın.")
        left_desc.setObjectName("Muted")
        left_desc.setWordWrap(True)

        self.image_label = QLabel("Görsel henüz yüklenmedi\n\nBurada araç görseli önizlenecek")
        self.image_label.setObjectName("ImagePlaceholder")
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setMinimumHeight(360)

        self.upload_button = QPushButton("Görsel Seç")
        self.upload_button.setObjectName("GhostButton")
        self.upload_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.upload_button.clicked.connect(self.select_image)

        self.analyze_button = QPushButton("Analizi Başlat")
        self.analyze_button.setObjectName("PrimaryButton")
        self.analyze_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.analyze_button.clicked.connect(self.run_mock_analysis)

        button_row = QHBoxLayout()
        button_row.setSpacing(12)
        button_row.addWidget(self.upload_button, 1)
        button_row.addWidget(self.analyze_button, 2)

        left_layout.addWidget(left_title)
        left_layout.addWidget(left_desc)
        left_layout.addWidget(self.image_label, 1)
        left_layout.addLayout(button_row)

        right_card = QFrame()
        right_card.setObjectName("Card")
        right_layout = QVBoxLayout(right_card)
        right_layout.setContentsMargins(24, 22, 24, 22)
        right_layout.setSpacing(18)

        right_header = QHBoxLayout()
        right_title = QLabel("Tahmini Hasar Kaydı")
        right_title.setObjectName("SectionTitle")
        self.status_pill = QLabel("Bekleniyor")
        self.status_pill.setObjectName("StatusPill")
        self.status_pill.setAlignment(Qt.AlignmentFlag.AlignCenter)
        right_header.addWidget(right_title)
        right_header.addStretch()
        right_header.addWidget(self.status_pill)

        self.result_status = QLabel("Henüz analiz yapılmadı")
        self.result_status.setObjectName("ResultValue")
        self.result_status.setWordWrap(True)

        self.result_level = QLabel("-")
        self.result_level.setObjectName("ResultValue")

        self.result_cost = QLabel("-")
        self.result_cost.setObjectName("ResultValue")

        self.result_parts = QLabel("-")
        self.result_parts.setObjectName("ResultValue")
        self.result_parts.setWordWrap(True)

        self.result_confidence = QLabel("-")
        self.result_confidence.setObjectName("ResultValue")

        self.result_note = QLabel("-")
        self.result_note.setObjectName("Muted")
        self.result_note.setWordWrap(True)

        grid = QGridLayout()
        grid.setHorizontalSpacing(24)
        grid.setVerticalSpacing(18)
        grid.setColumnStretch(0, 0)
        grid.setColumnStretch(1, 1)

        labels = [
            ("Hasar Durumu", self.result_status),
            ("Hasar Seviyesi", self.result_level),
            ("Tahmini Maliyet", self.result_cost),
            ("Hasarlı Parçalar", self.result_parts),
            ("Model Güveni", self.result_confidence),
            ("Açıklama", self.result_note),
        ]

        for row, (key, value_widget) in enumerate(labels):
            key_label = QLabel(key)
            key_label.setObjectName("ResultKey")
            key_label.setMinimumWidth(130)
            key_label.setAlignment(Qt.AlignmentFlag.AlignTop)
            grid.addWidget(key_label, row, 0)
            grid.addWidget(value_widget, row, 1)

        self.save_button = QPushButton("Analizi Kaydet")
        self.save_button.setObjectName("PrimaryButton")
        self.save_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.save_button.clicked.connect(self.save_analysis)
        self.save_button.hide()

        right_layout.addLayout(right_header)
        right_layout.addLayout(grid)
        right_layout.addStretch()
        right_layout.addWidget(self.save_button)

        body.addWidget(left_card, 3)
        body.addWidget(right_card, 2)

        page_layout.addLayout(body, 1)
        return page

    def _build_vehicle_card(self):
        card = QFrame()
        card.setObjectName("VehicleBar")
        card_layout = QHBoxLayout(card)
        card_layout.setContentsMargins(14, 8, 14, 8)
        card_layout.setSpacing(14)

        toggle_wrap = QFrame()
        toggle_wrap.setObjectName("TogglePillGroup")
        toggle_layout = QHBoxLayout(toggle_wrap)
        toggle_layout.setContentsMargins(4, 4, 4, 4)
        toggle_layout.setSpacing(2)

        self.my_car_toggle = QPushButton("Kendi Aracım")
        self.my_car_toggle.setObjectName("TogglePill")
        self.my_car_toggle.setCheckable(True)
        self.my_car_toggle.setChecked(True)
        self.my_car_toggle.setCursor(Qt.CursorShape.PointingHandCursor)

        self.other_car_toggle = QPushButton("Başka Araç")
        self.other_car_toggle.setObjectName("TogglePill")
        self.other_car_toggle.setCheckable(True)
        self.other_car_toggle.setCursor(Qt.CursorShape.PointingHandCursor)

        self.vehicle_mode_group = QButtonGroup(self)
        self.vehicle_mode_group.setExclusive(True)
        self.vehicle_mode_group.addButton(self.my_car_toggle, 0)
        self.vehicle_mode_group.addButton(self.other_car_toggle, 1)
        self.vehicle_mode_group.idClicked.connect(self._on_vehicle_mode_changed)

        toggle_layout.addWidget(self.my_car_toggle)
        toggle_layout.addWidget(self.other_car_toggle)

        divider = QFrame()
        divider.setObjectName("VBarDivider")
        divider.setFixedWidth(1)

        self.vehicle_stack = QStackedWidget()

        own_page = QWidget()
        own_layout = QHBoxLayout(own_page)
        own_layout.setContentsMargins(0, 0, 0, 0)
        own_layout.setSpacing(10)

        self.own_car_icon = QLabel("●")
        self.own_car_icon.setObjectName("OwnCarDot")
        self.own_car_info = QLabel("-")
        self.own_car_info.setObjectName("OwnCarInfo")
        self.own_car_hint = QLabel("Profilde araç tanımlı değil — profili düzenleyin veya 'Başka Araç' seçin")
        self.own_car_hint.setObjectName("OwnCarHintInline")
        self.own_car_hint.hide()
        own_layout.addWidget(self.own_car_icon)
        own_layout.addWidget(self.own_car_info)
        own_layout.addWidget(self.own_car_hint)
        own_layout.addStretch()

        other_page = QWidget()
        other_layout = QHBoxLayout(other_page)
        other_layout.setContentsMargins(0, 0, 0, 0)
        other_layout.setSpacing(8)

        self.mw_brand_combo = QComboBox()
        self.mw_brand_combo.setObjectName("VBarCombo")
        self.mw_brand_combo.setIconSize(QSize(26, 26))
        self.mw_brand_combo.addItem("Marka")
        for name, color in CAR_BRANDS:
            self.mw_brand_combo.addItem(load_brand_icon(name, color, 26), name)
        self.mw_brand_combo.currentIndexChanged.connect(self._on_mw_brand_changed)

        self.mw_model_combo = QComboBox()
        self.mw_model_combo.setObjectName("VBarCombo")
        self.mw_model_combo.addItem("Model")
        self.mw_model_combo.setEnabled(False)

        self.mw_year_combo = QComboBox()
        self.mw_year_combo.setObjectName("VBarCombo")
        self.mw_year_combo.addItem("Yıl")
        for year in YEAR_OPTIONS:
            self.mw_year_combo.addItem(year)

        other_layout.addWidget(self.mw_brand_combo, 3)
        other_layout.addWidget(self.mw_model_combo, 3)
        other_layout.addWidget(self.mw_year_combo, 2)

        self.vehicle_stack.addWidget(own_page)
        self.vehicle_stack.addWidget(other_page)

        card_layout.addWidget(toggle_wrap)
        card_layout.addWidget(divider)
        card_layout.addWidget(self.vehicle_stack, 1)
        return card

    def _on_vehicle_mode_changed(self, mode_id):
        self.vehicle_stack.setCurrentIndex(mode_id)
        if mode_id == 0:
            self._refresh_own_car_display()

    def _on_mw_brand_changed(self, _index):
        brand = self.mw_brand_combo.currentText() if self.mw_brand_combo.currentIndex() > 0 else ""
        self.mw_model_combo.blockSignals(True)
        self.mw_model_combo.clear()
        models = BRAND_MODELS.get(brand, [])
        if not brand:
            self.mw_model_combo.addItem("Önce marka seçin")
            self.mw_model_combo.setEnabled(False)
        elif not models:
            self.mw_model_combo.addItem("Model bulunamadı")
            self.mw_model_combo.setEnabled(False)
        else:
            self.mw_model_combo.addItem("Model seçin")
            for m in models:
                self.mw_model_combo.addItem(m)
            self.mw_model_combo.setEnabled(True)
        self.mw_model_combo.blockSignals(False)

    def _refresh_own_car_display(self):
        user = self.current_user or {}
        brand = user.get("car_brand", "")
        model = user.get("car_model", "")
        year = user.get("year", "")
        plate = user.get("plate", "")

        if brand and model:
            parts = [f"{brand} {model}"]
            if year:
                parts.append(year)
            if plate:
                parts.append(plate)
            self.own_car_info.setText("  •  ".join(parts))
            self.own_car_info.show()
            self.own_car_icon.show()
            self.own_car_hint.hide()
        else:
            self.own_car_info.hide()
            self.own_car_icon.hide()
            self.own_car_hint.show()

    def _collect_vehicle_info(self):
        if self.vehicle_mode_group.checkedId() == 0:
            user = self.current_user or {}
            brand = user.get("car_brand", "")
            model = user.get("car_model", "")
            year = user.get("year", "")
            if not brand or not model:
                QMessageBox.information(
                    self, "Araç Bilgisi",
                    "Profilinizde kendi aracınızın marka/modeli tanımlı değil. Profili güncelleyin veya 'Başka Araç' seçin."
                )
                return None
            return {"source": "own", "brand": brand, "model": model, "year": year}

        brand = self.mw_brand_combo.currentText() if self.mw_brand_combo.currentIndex() > 0 else ""
        model = self.mw_model_combo.currentText() if (self.mw_model_combo.isEnabled() and self.mw_model_combo.currentIndex() > 0) else ""
        year = self.mw_year_combo.currentText() if self.mw_year_combo.currentIndex() > 0 else ""
        if not brand or not model:
            QMessageBox.information(
                self, "Araç Bilgisi",
                "Lütfen başka aracın marka ve modelini seçin."
            )
            return None
        return {"source": "other", "brand": brand, "model": model, "year": year}

    def build_repairers_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(36, 34, 36, 28)
        layout.setSpacing(18)

        layout.addLayout(self.build_page_header("En Yakın Tamirciler"))

        loc_card = QFrame()
        loc_card.setObjectName("LocationCard")
        loc_layout = QHBoxLayout(loc_card)
        loc_layout.setContentsMargins(20, 14, 20, 14)
        loc_layout.setSpacing(14)

        pin = QLabel("📍")
        pin.setObjectName("LocationPin")

        loc_text_layout = QVBoxLayout()
        loc_text_layout.setSpacing(2)
        self.loc_title_label = QLabel("Konumunuz")
        self.loc_title_label.setObjectName("LocationTitle")
        self.loc_value_label = QLabel("")
        self.loc_value_label.setObjectName("LocationValue")
        loc_text_layout.addWidget(self.loc_title_label)
        loc_text_layout.addWidget(self.loc_value_label)

        self.loc_custom_btn = QPushButton("📍  Farklı Konumla Ara")
        self.loc_custom_btn.setObjectName("LocationRefreshBtn")
        self.loc_custom_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.loc_custom_btn.clicked.connect(self.search_by_custom_location)

        self.loc_profile_btn = QPushButton("🏠  Profildeki Konum")
        self.loc_profile_btn.setObjectName("LocationRefreshBtn")
        self.loc_profile_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.loc_profile_btn.clicked.connect(self.use_profile_location)

        self.loc_refresh_btn = QPushButton("⟳  Konumumu Güncelle")
        self.loc_refresh_btn.setObjectName("LocationRefreshBtn")
        self.loc_refresh_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.loc_refresh_btn.clicked.connect(self.refresh_location)

        loc_layout.addWidget(pin)
        loc_layout.addLayout(loc_text_layout, 1)
        loc_layout.addWidget(self.loc_profile_btn)
        loc_layout.addWidget(self.loc_custom_btn)
        loc_layout.addWidget(self.loc_refresh_btn)

        layout.addWidget(loc_card)

        self.mechanics_scroll = QScrollArea()
        self.mechanics_scroll.setObjectName("MechanicsScroll")
        self.mechanics_scroll.setWidgetResizable(True)
        self.mechanics_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self.mechanics_container = QWidget()
        self.mechanics_layout = QVBoxLayout(self.mechanics_container)
        self.mechanics_layout.setContentsMargins(0, 0, 0, 0)
        self.mechanics_layout.setSpacing(12)
        self.mechanics_layout.addStretch(1)

        self.mechanics_scroll.setWidget(self.mechanics_container)
        layout.addWidget(self.mechanics_scroll, 1)

        self._populate_mechanics()
        self._update_location_label()
        return page

    def _update_location_label(self):
        loc = get_user_location()
        parts = [p for p in [loc.get("district"), loc.get("city")] if p]
        self.loc_value_label.setText(", ".join(parts) or "Bilinmiyor")

    def refresh_location(self):
        self.loc_refresh_btn.setEnabled(False)
        self.loc_refresh_btn.setText("⟳  Tespit ediliyor...")
        QApplication.processEvents()
        detected = detect_user_location_ip()
        self.loc_refresh_btn.setEnabled(True)
        self.loc_refresh_btn.setText("⟳  Konumumu Güncelle")
        if detected:
            self._update_location_label()
            self._populate_mechanics()
        else:
            QMessageBox.information(
                self, "Konum Tespiti",
                "Konum otomatik tespit edilemedi. Varsayılan konum (İstanbul) kullanılıyor.",
            )

    def use_profile_location(self):
        if not self.current_user:
            return
        lat = self.current_user.get("home_lat")
        lon = self.current_user.get("home_lon")

        if lat is None or lon is None:
            home_address = self.current_user.get("home_address", "")
            home_city = self.current_user.get("home_city", "")
            home_district = self.current_user.get("home_district", "")
            if not (home_address or home_city or home_district):
                QMessageBox.information(
                    self, "Profildeki Konum",
                    "Profilinizde kayıtlı bir adres yok. Profil → Konum Bilgisi bölümünden adres girin.",
                )
                return

            self.loc_profile_btn.setEnabled(False)
            self.loc_profile_btn.setText("🏠  Aranıyor...")
            QApplication.processEvents()
            geo = geocode_address(home_address, city=home_city, district=home_district)
            self.loc_profile_btn.setEnabled(True)
            self.loc_profile_btn.setText("🏠  Profildeki Konum")
            if not geo:
                QMessageBox.warning(
                    self, "Konum Bulunamadı",
                    "Profilinizdeki adres koordinatlara çevrilemedi. "
                    "Profil → Konum Bilgisi bölümünden daha açıklayıcı bir adres girin "
                    "(örn. İl + İlçe en az dolu olmalı).",
                )
                return
            lat, lon = geo["lat"], geo["lon"]
            self.current_user["home_lat"] = lat
            self.current_user["home_lon"] = lon
            email = self.current_user.get("email")
            if email:
                try:
                    from database.crud import update_user_by_email
                    update_user_by_email(email, {"home_lat": lat, "home_lon": lon})
                except Exception:
                    pass

        set_user_location(
            self.current_user.get("home_city") or "",
            self.current_user.get("home_district") or "",
            float(lat), float(lon),
        )
        self._update_location_label()
        self._populate_mechanics()

    def search_by_custom_location(self):
        dialog = CustomLocationDialog(self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        if not any(values.values()):
            return
        self.loc_custom_btn.setEnabled(False)
        self.loc_custom_btn.setText("📍  Aranıyor...")
        QApplication.processEvents()
        geo = geocode_address(
            values.get("address", ""),
            city=values.get("city", ""),
            district=values.get("district", ""),
        )
        self.loc_custom_btn.setEnabled(True)
        self.loc_custom_btn.setText("📍  Farklı Konumla Ara")
        if not geo:
            QMessageBox.warning(
                self, "Konum Bulunamadı",
                "Girdiğiniz adres için koordinat bulunamadı. Daha açıklayıcı bir adres deneyin.",
            )
            return
        set_user_location(
            values.get("city") or geo.get("city") or "",
            values.get("district") or geo.get("district") or "",
            float(geo["lat"]), float(geo["lon"]),
        )
        self._update_location_label()
        self._populate_mechanics()

    def _populate_mechanics(self):
        while self.mechanics_layout.count() > 1:
            item = self.mechanics_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()
        for mech in get_nearby_mechanics():
            card = self._build_mechanic_card(mech)
            insert_at = self.mechanics_layout.count() - 1
            self.mechanics_layout.insertWidget(insert_at, card)

    def _build_mechanic_card(self, mech):
        card = QFrame()
        card.setObjectName("MechanicCard")
        row = QHBoxLayout(card)
        row.setContentsMargins(18, 16, 18, 16)
        row.setSpacing(16)

        avatar = QLabel()
        avatar.setPixmap(_make_avatar(mech["color"], mech["name"][:1].upper(), 56))
        avatar.setFixedSize(56, 56)

        info = QVBoxLayout()
        info.setSpacing(4)

        top_row = QHBoxLayout()
        top_row.setSpacing(10)
        name = QLabel(mech["name"])
        name.setObjectName("MechanicName")
        rating = QLabel(f"★ {mech['rating']:.1f}  ({mech['reviews']})")
        rating.setObjectName("MechanicRating")
        status_dot = QLabel("● Çevrimiçi" if mech.get("online") else "● Çevrimdışı")
        status_dot.setObjectName("MechanicOnline" if mech.get("online") else "MechanicOffline")
        top_row.addWidget(name)
        top_row.addWidget(rating)
        top_row.addWidget(status_dot)
        top_row.addStretch(1)

        meta = QLabel(
            f"{mech['specialty']}  •  {mech['experience_years']} yıl deneyim  •  {mech['distance']}"
        )
        meta.setObjectName("MechanicMeta")

        addr = QLabel(f"📍  {mech['address']}")
        addr.setObjectName("MechanicAddress")
        addr.setWordWrap(True)

        brands = QLabel("Uzmanlık: " + ", ".join(mech.get("brands", [])[:5]))
        brands.setObjectName("MechanicBrands")
        brands.setWordWrap(True)

        info.addLayout(top_row)
        info.addWidget(meta)
        info.addWidget(addr)
        info.addWidget(brands)

        actions = QVBoxLayout()
        actions.setSpacing(8)
        actions.addStretch(1)
        chat_btn = QPushButton("💬  Sohbet Et")
        chat_btn.setObjectName("ChatOpenBtn")
        chat_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        chat_btn.clicked.connect(lambda _checked, mid=mech["id"]: self.open_chat_with(mid))
        actions.addWidget(chat_btn)
        actions.addStretch(1)

        row.addWidget(avatar)
        row.addLayout(info, 1)
        row.addLayout(actions)
        return card

    def open_chat_with(self, mechanic_id):
        mech = get_mechanic_by_id(mechanic_id)
        if not mech:
            return
        dlg = ChatDialog(mech, report_payloads=self._build_report_payloads(), parent=self)
        dlg.finished.connect(lambda _r, mid=mechanic_id: self._on_chat_dialog_closed(mid))
        dlg.show()
        mark_conversation_read(mechanic_id)
        self.refresh_notification_badge()
        if hasattr(self, "messages_page"):
            self.refresh_messages_page()

    def _on_chat_dialog_closed(self, mechanic_id):
        mark_conversation_read(mechanic_id)
        self.refresh_notification_badge()
        if hasattr(self, "messages_page"):
            self.refresh_messages_page()

    def open_messages_shortcut(self):
        if not self.menu_buttons:
            return
        is_mechanic = (self.current_user or {}).get("user_type") == "mechanic"
        target = self.btn_workshop if is_mechanic else self.btn_messages
        try:
            index = self.menu_buttons.index(target)
        except ValueError:
            return
        self.switch_page(index)

    def refresh_notification_badge(self):
        if not hasattr(self, "notif_badge"):
            return
        is_mechanic = (self.current_user or {}).get("user_type") == "mechanic"
        unread = (not is_mechanic) and self.current_user is not None and has_unread_messages()
        self.notif_badge.setVisible(bool(unread))

    def _entry_to_payload(self, entry):
        a = entry.get("analysis") or {}
        v = entry.get("vehicle") or {}
        parts = a.get("damaged_parts") or []
        parts_str = ", ".join(parts) if parts else "—"
        price_hint = a.get("estimated_cost") or a.get("total_cost") or ""
        title = f"Hasar Analizi — {v.get('brand','')} {v.get('model','')} ({v.get('year','')})".strip()
        summary = (
            f"Hasar seviyesi: {a.get('damage_level','-')}\n"
            f"Hasarlı parçalar: {parts_str}\n"
            f"Tahmini onarım: {price_hint}"
        )
        return {
            "title": title,
            "summary": summary,
            "price_hint": price_hint,
            "date": entry.get("date", ""),
            "entry": entry,
        }

    def _build_report_payloads(self):
        entries = getattr(self, "history_entries", []) or []
        return [self._entry_to_payload(e) for e in entries]

    def build_messages_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(36, 34, 36, 28)
        layout.setSpacing(20)

        header_row = QHBoxLayout()
        header_row.setSpacing(16)
        title_box = QVBoxLayout()
        title_box.setSpacing(4)
        title = QLabel("Mesajlarım")
        title.setObjectName("PageTitle")
        subtitle = QLabel("Tamircilerle yürüttüğünüz sohbetler ve paylaştığınız analiz raporları tek yerde.")
        subtitle.setObjectName("Muted")
        subtitle.setWordWrap(True)
        title_box.addWidget(title)
        title_box.addWidget(subtitle)
        header_row.addLayout(title_box, 1)

        new_chat_btn = QPushButton("✎  Yeni Sohbet Başlat")
        new_chat_btn.setObjectName("PrimaryButton")
        new_chat_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        new_chat_btn.clicked.connect(self._goto_repairers_page)
        header_row.addWidget(new_chat_btn, 0, Qt.AlignmentFlag.AlignVCenter)
        layout.addLayout(header_row)

        stats_row = QHBoxLayout()
        stats_row.setSpacing(12)
        self.msg_stat_total = self._build_stat_pill("Toplam Sohbet", "0")
        self.msg_stat_unread = self._build_stat_pill("Okunmamış Mesaj", "0")
        self.msg_stat_online = self._build_stat_pill("Çevrimiçi Tamirci", "0")
        stats_row.addWidget(self.msg_stat_total)
        stats_row.addWidget(self.msg_stat_unread)
        stats_row.addWidget(self.msg_stat_online)
        stats_row.addStretch(1)
        layout.addLayout(stats_row)

        card = QFrame()
        card.setObjectName("Card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 22, 24, 22)
        card_layout.setSpacing(14)

        list_header_row = QHBoxLayout()
        list_title = QLabel("Sohbetlerim")
        list_title.setObjectName("SectionTitle")
        self.messages_desc = QLabel()
        self.messages_desc.setObjectName("Muted")
        refresh_btn = QPushButton("⟳  Yenile")
        refresh_btn.setObjectName("GhostButton")
        refresh_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        refresh_btn.clicked.connect(self.refresh_messages_page)
        title_col = QVBoxLayout()
        title_col.setSpacing(2)
        title_col.addWidget(list_title)
        title_col.addWidget(self.messages_desc)
        list_header_row.addLayout(title_col)
        list_header_row.addStretch()
        list_header_row.addWidget(refresh_btn)
        card_layout.addLayout(list_header_row)

        divider = QFrame()
        divider.setObjectName("Divider")
        divider.setFixedHeight(1)
        card_layout.addWidget(divider)

        self.messages_scroll = QScrollArea()
        self.messages_scroll.setWidgetResizable(True)
        self.messages_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.messages_host = QWidget()
        self.messages_list_layout = QVBoxLayout(self.messages_host)
        self.messages_list_layout.setContentsMargins(0, 2, 0, 2)
        self.messages_list_layout.setSpacing(10)
        self.messages_list_layout.addStretch(1)
        self.messages_scroll.setWidget(self.messages_host)
        card_layout.addWidget(self.messages_scroll, 1)

        layout.addWidget(card, 1)
        return page

    def _goto_repairers_page(self):
        if not self.menu_buttons:
            return
        try:
            index = self.menu_buttons.index(self.btn_repairers)
        except ValueError:
            return
        self.switch_page(index)

    def _build_stat_pill(self, label_text, value_text):
        pill = QFrame()
        pill.setObjectName("StatPill")
        h = QHBoxLayout(pill)
        h.setContentsMargins(18, 12, 18, 12)
        h.setSpacing(10)
        value = QLabel(value_text)
        value.setObjectName("StatPillValue")
        text_col = QVBoxLayout()
        text_col.setSpacing(0)
        label = QLabel(label_text)
        label.setObjectName("StatPillLabel")
        text_col.addWidget(value)
        text_col.addWidget(label)
        h.addLayout(text_col)
        pill._value_label = value
        return pill

    def refresh_messages_page(self):
        if not hasattr(self, "messages_list_layout"):
            return
        while self.messages_list_layout.count() > 1:
            item = self.messages_list_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

        conversations = get_user_conversations()

        if hasattr(self, "msg_stat_total"):
            self.msg_stat_total._value_label.setText(str(len(conversations)))
        if hasattr(self, "msg_stat_unread"):
            total_unread = sum(c["unread"] for c in conversations)
            self.msg_stat_unread._value_label.setText(str(total_unread))
        if hasattr(self, "msg_stat_online"):
            online_count = sum(1 for c in conversations if c["mechanic"].get("online"))
            self.msg_stat_online._value_label.setText(str(online_count))

        if not conversations:
            self.messages_desc.setText(
                "Henüz bir tamirciyle sohbetiniz yok — 'En Yakın Tamirciler' sayfasından "
                "bir tamirciyle iletişime geçip mesaj veya analiz raporu gönderebilirsiniz."
            )
            empty = self._build_messages_empty_state()
            self.messages_list_layout.insertWidget(self.messages_list_layout.count() - 1, empty)
            self.refresh_notification_badge()
            return

        total_unread = sum(c["unread"] for c in conversations)
        if total_unread:
            self.messages_desc.setText(
                f"{len(conversations)} aktif sohbet  •  {total_unread} okunmamış mesaj"
            )
        else:
            self.messages_desc.setText(f"{len(conversations)} aktif sohbet  •  tüm mesajlar okundu")

        for convo in conversations:
            row = self._build_conversation_row(convo)
            self.messages_list_layout.insertWidget(self.messages_list_layout.count() - 1, row)

        self.refresh_notification_badge()

    def _build_messages_empty_state(self):
        wrap = QFrame()
        wrap.setObjectName("MessagesEmptyState")
        v = QVBoxLayout(wrap)
        v.setContentsMargins(28, 36, 28, 36)
        v.setSpacing(10)
        v.setAlignment(Qt.AlignmentFlag.AlignCenter)

        icon = QLabel("✉")
        icon.setObjectName("MessagesEmptyIcon")
        icon.setAlignment(Qt.AlignmentFlag.AlignCenter)

        title = QLabel("Henüz bir sohbetiniz yok")
        title.setObjectName("MessagesEmptyTitle")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        hint = QLabel(
            "Bir tamirciyle iletişime geçtiğinizde sohbetleriniz ve paylaştığınız\n"
            "analiz raporları burada görünecek."
        )
        hint.setObjectName("Muted")
        hint.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hint.setWordWrap(True)

        cta = QPushButton("En Yakın Tamircileri Gör")
        cta.setObjectName("PrimaryButton")
        cta.setCursor(Qt.CursorShape.PointingHandCursor)
        cta.clicked.connect(self._goto_repairers_page)

        v.addWidget(icon)
        v.addWidget(title)
        v.addWidget(hint)
        v.addWidget(cta, 0, Qt.AlignmentFlag.AlignCenter)
        return wrap

    def _build_conversation_row(self, convo):
        mech = convo["mechanic"]
        last = convo["last_message"]
        unread = convo["unread"]
        is_online = bool(mech.get("online"))

        card = QFrame()
        card.setObjectName("ConversationCardUnread" if unread > 0 else "ConversationCard")
        card.setCursor(Qt.CursorShape.PointingHandCursor)
        h = QHBoxLayout(card)
        h.setContentsMargins(16, 14, 18, 14)
        h.setSpacing(16)

        avatar_wrap = QWidget()
        avatar_wrap.setFixedSize(52, 52)
        initial = (mech.get("name") or "?")[:1].upper()
        avatar = QLabel(avatar_wrap)
        avatar.setPixmap(_make_avatar(mech.get("color", "#4f6bff"), initial, 50))
        avatar.setFixedSize(50, 50)
        avatar.move(0, 0)
        status_dot = QLabel(avatar_wrap)
        status_dot.setObjectName("ConvoStatusOnline" if is_online else "ConvoStatusOffline")
        status_dot.setFixedSize(14, 14)
        status_dot.move(38, 38)
        h.addWidget(avatar_wrap)

        info = QVBoxLayout()
        info.setSpacing(5)

        name_row = QHBoxLayout()
        name_row.setSpacing(8)
        name = QLabel(mech.get("name", ""))
        name.setObjectName("ConversationName")
        name_row.addWidget(name)
        if mech.get("specialty"):
            sep = QLabel("•")
            sep.setObjectName("ConversationSeparator")
            spec = QLabel(mech["specialty"])
            spec.setObjectName("ConversationSpecialty")
            name_row.addWidget(sep)
            name_row.addWidget(spec)
        name_row.addStretch()
        info.addLayout(name_row)

        prefix = "Siz: " if last.get("sender") == "user" else ""
        att = last.get("attachment")
        if last.get("text"):
            preview_text = last["text"]
        elif att:
            preview_text = f"📎 {att.get('title', 'Analiz Raporu')}"
        else:
            preview_text = ""
        preview_row = QHBoxLayout()
        preview_row.setSpacing(6)
        preview_icon = QLabel("↩" if last.get("sender") == "user" else "💬")
        preview_icon.setObjectName("ConversationPreviewIcon")
        preview = QLabel()
        preview.setObjectName("ConversationPreview")
        fm = preview.fontMetrics()
        preview.setText(fm.elidedText(f"{prefix}{preview_text}", Qt.TextElideMode.ElideRight, 400))
        preview_row.addWidget(preview_icon)
        preview_row.addWidget(preview, 1)
        info.addLayout(preview_row)

        h.addLayout(info, 1)

        right_col = QVBoxLayout()
        right_col.setSpacing(8)
        time_lbl = QLabel(last.get("time", ""))
        time_lbl.setObjectName("ConversationTime")
        time_lbl.setAlignment(Qt.AlignmentFlag.AlignRight)
        right_col.addWidget(time_lbl, 0, Qt.AlignmentFlag.AlignRight)
        if unread > 0:
            badge = QLabel(str(unread))
            badge.setObjectName("ConversationBadge")
            badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
            badge.setFixedSize(24, 24)
            right_col.addWidget(badge, 0, Qt.AlignmentFlag.AlignRight)
        else:
            right_col.addStretch(1)
        h.addLayout(right_col)

        chevron = QLabel("›")
        chevron.setObjectName("ConversationChevron")
        h.addWidget(chevron, 0, Qt.AlignmentFlag.AlignVCenter)

        card.mousePressEvent = lambda _ev, mid=mech.get("id"): self.open_chat_with(mid)
        return card

    def build_marketplace_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(36, 34, 36, 28)
        layout.setSpacing(22)

        layout.addLayout(self.build_page_header("Parça Fiyat Karşılaştırma"))

        body = QHBoxLayout()
        body.setSpacing(20)

        left_card = QFrame()
        left_card.setObjectName("Card")
        left_layout = QVBoxLayout(left_card)
        left_layout.setContentsMargins(20, 20, 20, 20)
        left_layout.setSpacing(10)

        left_title = QLabel("Kayıtlı Analizler")
        left_title.setObjectName("SectionTitle")

        left_hint = QLabel("Fiyat karşılaştırmasını görmek için bir kayda tıklayın.")
        left_hint.setObjectName("Muted")
        left_hint.setWordWrap(True)

        self.market_history_list = QListWidget()
        self.market_history_list.setCursor(Qt.CursorShape.PointingHandCursor)
        self.market_history_list.itemClicked.connect(self.select_marketplace_entry)

        left_layout.addWidget(left_title)
        left_layout.addWidget(left_hint)
        left_layout.addWidget(self.market_history_list, 1)

        right_card = QFrame()
        right_card.setObjectName("Card")
        right_layout = QVBoxLayout(right_card)
        right_layout.setContentsMargins(24, 22, 24, 22)
        right_layout.setSpacing(14)

        self.market_right_title = QLabel("Fiyat Karşılaştırması")
        self.market_right_title.setObjectName("SectionTitle")

        self.market_desc = QLabel()
        self.market_desc.setObjectName("Muted")
        self.market_desc.setWordWrap(True)

        self.market_table = QTableWidget()
        self.market_table.setColumnCount(4)
        self.market_table.setHorizontalHeaderLabels(["PARÇA", "FİYAT", "PLATFORM", "ÜRÜNÜ AÇ"])
        header = self.market_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
        self.market_table.verticalHeader().setVisible(False)
        self.market_table.setShowGrid(False)
        self.market_table.verticalHeader().setDefaultSectionSize(46)
        self.market_table.setMinimumHeight(360)
        self.market_table.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)

        self.market_note = QLabel(
            "ℹ  Fiyatlar Türkiye aftermarket piyasasındaki ortalama satış fiyatlarını yansıtır. "
            "Güncel fiyat ve stok için \"Aç ↗\" butonuyla ilgili satıcının sayfasına gidin. "
            "Bir parçayı taşımayan platformlar otomatik olarak gizlenir."
        )
        self.market_note.setObjectName("Muted")
        self.market_note.setWordWrap(True)

        oem_divider = QFrame()
        oem_divider.setObjectName("Divider")
        oem_divider.setFixedHeight(1)

        self.oem_title = QLabel("Orijinal Parça & Boya — Yetkili Bayi")
        self.oem_title.setObjectName("SectionTitle")

        self.oem_desc = QLabel()
        self.oem_desc.setObjectName("Muted")
        self.oem_desc.setWordWrap(True)

        self.oem_host = QWidget()
        self.oem_grid_layout = QGridLayout(self.oem_host)
        self.oem_grid_layout.setContentsMargins(0, 4, 0, 0)
        self.oem_grid_layout.setHorizontalSpacing(10)
        self.oem_grid_layout.setVerticalSpacing(10)

        right_layout.addWidget(self.market_right_title)
        right_layout.addWidget(self.market_desc)
        right_layout.addWidget(self.market_table, 4)
        right_layout.addWidget(self.market_note)
        right_layout.addWidget(oem_divider)
        right_layout.addWidget(self.oem_title)
        right_layout.addWidget(self.oem_desc)
        right_layout.addWidget(self.oem_host)

        body.addWidget(left_card, 1)
        body.addWidget(right_card, 2)

        layout.addLayout(body, 1)

        self.refresh_marketplace_page()
        return page

    def _clear_oem_links(self):
        if not hasattr(self, "oem_grid_layout"):
            return
        while self.oem_grid_layout.count():
            item = self.oem_grid_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

    def _build_oem_chip(self, oem_item):
        icon = "🎨" if oem_item["part"] == "Orijinal Boya" else "🔧"
        chip = QPushButton(f"{icon}   {oem_item['label']}    ↗")
        chip.setObjectName("OemChip")
        chip.setCursor(Qt.CursorShape.PointingHandCursor)
        chip.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        url = oem_item.get("url", "")
        if url:
            chip.setToolTip(url)
            chip.clicked.connect(lambda _checked, u=url: QDesktopServices.openUrl(QUrl(u)))
        else:
            chip.setEnabled(False)
        return chip

    def refresh_marketplace_page(self):
        self.market_history_list.clear()

        if not self.history_entries:
            self.market_desc.setText(
                "Henüz kayıtlı analiz yok. Bir hasar analizi yapıp kaydettiğinizde sol tarafta listelenecek ve tıkladığınızda hasarlı parçalar için fiyat karşılaştırması burada gösterilecek."
            )
            self.market_table.setRowCount(0)
            self._clear_oem_links()
            self.oem_desc.setText("Bir analiz kaydı seçtiğinizde, aracınızın markasına göre yetkili bayideki orijinal parça ve boya arama linkleri burada listelenecek.")
            return

        for entry in self.history_entries:
            a = entry["analysis"]
            v = entry.get("vehicle") or {}
            parts_count = len(a.get("damaged_parts") or [])
            parts_info = f"{parts_count} parça" if parts_count else "parça yok"
            vehicle_label = f"{v.get('brand', '')} {v.get('model', '')}".strip() or "Araç bilgisi yok"
            text = f"{entry['date']}\n{vehicle_label}\n{a['damage_level']}  •  {parts_info}"
            list_item = QListWidgetItem(text)
            list_item.setData(Qt.ItemDataRole.UserRole, entry)
            self.market_history_list.addItem(list_item)

        self.market_history_list.setCurrentRow(0)
        self._show_marketplace_entry(self.history_entries[0])

    def select_marketplace_entry(self, item):
        entry = item.data(Qt.ItemDataRole.UserRole)
        if not entry:
            return
        self._show_marketplace_entry(entry)

    def _show_marketplace_entry(self, entry):
        analysis = entry["analysis"]
        parts = analysis.get("damaged_parts") or []
        level = analysis.get("damage_level", "-")
        vehicle = entry.get("vehicle") or {}
        brand = vehicle.get("brand", "")
        model = vehicle.get("model", "")
        year = vehicle.get("year", "")

        vehicle_label = f"{brand} {model}".strip()
        if year:
            vehicle_label += f" ({year})"
        if not vehicle_label:
            vehicle_label = "Araç bilgisi yok"

        if not parts:
            self.market_desc.setText(
                f"Araç: {vehicle_label}  •  Kayıt: {entry['date']}  •  Hasar seviyesi: {level}  •  "
                "Bu analizde belirgin hasarlı parça tespit edilmemiş."
            )
            self.market_table.setRowCount(0)
            self._clear_oem_links()
            self.oem_desc.setText("Bu analizde hasarlı parça tespit edilmediği için orijinal parça/boya önerisi gösterilemiyor.")
            return

        tier = get_brand_tier_label(brand)
        tier_tr = {"luxury": "Lüks segment", "premium": "Premium segment", "standard": "Standart segment", "economy": "Ekonomik segment"}.get(tier, "Standart segment")

        self.market_desc.setText(
            f"Araç: {vehicle_label}  •  {tier_tr}  •  Kayıt: {entry['date']}  •  Hasar seviyesi: {level}  •  "
            f"{len(parts)} hasarlı parça için {brand or 'araç'} marka/modeline göre fiyat önerisi"
        )

        items = get_marketplace_prices_for_parts(parts, brand=brand, model=model)
        self.market_table.setRowCount(len(items))
        for row, price_item in enumerate(items):
            self.market_table.setItem(row, 0, QTableWidgetItem(price_item["part"]))
            self.market_table.setItem(row, 1, QTableWidgetItem(price_item["price"]))
            self.market_table.setItem(row, 2, QTableWidgetItem(price_item["platform"]))

            url = price_item.get("url", "")
            if url:
                link_btn = QPushButton("Aç ↗")
                link_btn.setObjectName("MarketLinkButton")
                link_btn.setCursor(Qt.CursorShape.PointingHandCursor)
                link_btn.setToolTip(url)
                link_btn.clicked.connect(lambda _checked, u=url: QDesktopServices.openUrl(QUrl(u)))
                self.market_table.setCellWidget(row, 3, link_btn)
            else:
                self.market_table.setItem(row, 3, QTableWidgetItem("-"))

        self._clear_oem_links()
        oem_items = get_oem_links_for_parts(parts, brand=brand, model=model)
        if brand:
            self.oem_desc.setText(
                f"{brand} yetkili bayisindeki orijinal parça ve boya/renk kodu aramasını açmak için bir etikete tıklayın — "
                f"sizi {brand}'in resmi sitesine odaklı bir aramaya yönlendirir."
            )
        else:
            self.oem_desc.setText(
                "Orijinal parça/boya önerisi sunabilmemiz için bu kayıtta araç markası bilgisi bulunmuyor."
            )
        cols = 2
        for i, oem_item in enumerate(oem_items):
            chip = self._build_oem_chip(oem_item)
            self.oem_grid_layout.addWidget(chip, i // cols, i % cols)

    def build_history_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(36, 34, 36, 28)
        layout.setSpacing(22)

        layout.addLayout(self.build_page_header("Geçmiş Hasar Kayıtları"))

        card = QFrame()
        card.setObjectName("Card")
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(24, 22, 24, 22)
        card_layout.setSpacing(14)

        self.history_desc = QLabel()
        self.history_desc.setObjectName("Muted")
        self.history_desc.setWordWrap(True)

        self.history_list = QListWidget()
        self.history_list.setObjectName("HistoryList")
        self.history_list.setCursor(Qt.CursorShape.PointingHandCursor)
        self.history_list.setIconSize(QSize(64, 64))
        self.history_list.itemClicked.connect(self.open_history_detail)

        actions_row = QHBoxLayout()
        actions_row.setSpacing(10)
        self.delete_history_button = QPushButton("Seçili Kaydı Sil")
        self.delete_history_button.setObjectName("GhostButton")
        self.delete_history_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.delete_history_button.clicked.connect(self.delete_selected_history_entry)
        actions_row.addStretch()
        actions_row.addWidget(self.delete_history_button)

        card_layout.addWidget(self.history_desc)
        card_layout.addWidget(self.history_list)
        card_layout.addLayout(actions_row)

        layout.addWidget(card, 1)

        self.refresh_history_page()
        return page

    def refresh_history_page(self):
        self.history_list.clear()

        if not self.history_entries:
            self.history_desc.setText(
                "Henüz kayıtlı analiz yok. Bir hasar analizi yapıp kaydettiğinizde görseliyle birlikte burada listelenecek."
            )
            return

        self.history_desc.setText(
            f"{len(self.history_entries)} kayıt  •  Analiz detayını görmek için bir kayda tıklayın."
        )

        for entry in self.history_entries:
            a = entry["analysis"]
            v = entry.get("vehicle") or {}
            parts_count = len(a.get("damaged_parts") or [])
            parts_info = f"{parts_count} parça" if parts_count else "parça yok"
            brand = v.get("brand", "")
            vehicle_label = f"{brand} {v.get('model', '')}".strip() or "Araç bilgisi yok"
            text = f"{entry['date']}   •   {vehicle_label}   •   {a['damage_level']}   •   {a['estimated_cost']}   •   {parts_info}"
            item = QListWidgetItem(text)
            item.setData(Qt.ItemDataRole.UserRole, entry)
            if brand:
                item.setIcon(load_brand_icon(brand, get_brand_color(brand), 64))
            item.setSizeHint(QSize(0, 80))
            self.history_list.addItem(item)

    def open_history_detail(self, item):
        entry = item.data(Qt.ItemDataRole.UserRole)
        if not entry:
            return
        dialog = HistoryDetailDialog(entry, self)
        dialog.exec()

    def delete_selected_history_entry(self):
        item = self.history_list.currentItem()
        if item is None:
            QMessageBox.information(
                self, "Kayıt Sil",
                "Lütfen önce silmek istediğiniz kaydı seçin."
            )
            return
        entry = item.data(Qt.ItemDataRole.UserRole)
        if entry is None or entry not in self.history_entries:
            return

        v = entry.get("vehicle") or {}
        vehicle_label = f"{v.get('brand','')} {v.get('model','')}".strip() or "Kayıt"
        confirm = QMessageBox.question(
            self, "Kayıt Sil",
            f"{entry.get('date','')} tarihli '{vehicle_label}' kaydını silmek istiyor musunuz?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if confirm != QMessageBox.StandardButton.Yes:
            return

        self.history_entries.remove(entry)
        db_id = entry.get("db_id")
        if db_id:
            try:
                from database.crud import delete_analysis_report
                delete_analysis_report(db_id)
            except Exception:
                pass
        self.refresh_history_page()
        self.refresh_marketplace_page()

    def _load_history_from_db(self):
        """Giriş yapan kullanıcının kayıtlı analizlerini SQLite'tan yükler."""
        self.history_entries = []
        email = (self.current_user or {}).get("email")
        if not email:
            return
        try:
            from database.crud import list_analysis_reports
            self.history_entries = list_analysis_reports(email) or []
        except Exception:
            self.history_entries = []

    def build_mechanic_workshop_page(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(36, 34, 36, 28)
        layout.setSpacing(22)

        layout.addLayout(self.build_page_header("Tamirhanem"))

        summary_card = QFrame()
        summary_card.setObjectName("Card")
        summary_layout = QVBoxLayout(summary_card)
        summary_layout.setContentsMargins(24, 20, 24, 20)
        summary_layout.setSpacing(6)

        summary_header = QHBoxLayout()
        self.workshop_title = QLabel("Tamirhane Bilgileri")
        self.workshop_title.setObjectName("SectionTitle")
        edit_profile_btn = QPushButton("Tamirhane Profil Bilgilerini Düzenle")
        edit_profile_btn.setObjectName("GhostButton")
        edit_profile_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        edit_profile_btn.clicked.connect(self.open_mechanic_profile_dialog)
        summary_header.addWidget(self.workshop_title)
        summary_header.addStretch()
        summary_header.addWidget(edit_profile_btn)
        summary_layout.addLayout(summary_header)

        self.workshop_subtitle = QLabel()
        self.workshop_subtitle.setObjectName("Muted")
        self.workshop_subtitle.setWordWrap(True)
        summary_layout.addWidget(self.workshop_subtitle)

        layout.addWidget(summary_card)

        inbox_card = QFrame()
        inbox_card.setObjectName("Card")
        inbox_layout = QVBoxLayout(inbox_card)
        inbox_layout.setContentsMargins(24, 22, 24, 22)
        inbox_layout.setSpacing(14)

        header_row = QHBoxLayout()
        inbox_title = QLabel("Gelen Kutusu")
        inbox_title.setObjectName("SectionTitle")
        refresh_btn = QPushButton("Yenile")
        refresh_btn.setObjectName("GhostButton")
        refresh_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        refresh_btn.clicked.connect(self.refresh_mechanic_workshop_page)
        header_row.addWidget(inbox_title)
        header_row.addStretch()
        header_row.addWidget(refresh_btn)
        inbox_layout.addLayout(header_row)

        self.workshop_desc = QLabel()
        self.workshop_desc.setObjectName("Muted")
        self.workshop_desc.setWordWrap(True)
        inbox_layout.addWidget(self.workshop_desc)

        self.workshop_scroll = QScrollArea()
        self.workshop_scroll.setWidgetResizable(True)
        self.workshop_scroll.setFrameShape(QFrame.Shape.NoFrame)
        self.workshop_messages_host = QWidget()
        self.workshop_messages_layout = QVBoxLayout(self.workshop_messages_host)
        self.workshop_messages_layout.setContentsMargins(0, 0, 0, 0)
        self.workshop_messages_layout.setSpacing(10)
        self.workshop_messages_layout.addStretch(1)
        self.workshop_scroll.setWidget(self.workshop_messages_host)
        inbox_layout.addWidget(self.workshop_scroll, 1)

        reply_bar = QFrame()
        reply_bar.setObjectName("WorkshopReplyBar")
        reply_lay = QHBoxLayout(reply_bar)
        reply_lay.setContentsMargins(8, 8, 8, 8)
        reply_lay.setSpacing(8)

        self.workshop_reply_input = QLineEdit()
        self.workshop_reply_input.setObjectName("WorkshopReplyInput")
        self.workshop_reply_input.setPlaceholderText("Müşteriye yanıt yazın...")
        self.workshop_reply_input.returnPressed.connect(self.send_mechanic_reply)

        self.workshop_reply_btn = QPushButton("➤")
        self.workshop_reply_btn.setObjectName("WorkshopReplyBtn")
        self.workshop_reply_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.workshop_reply_btn.setFixedSize(42, 42)
        self.workshop_reply_btn.clicked.connect(self.send_mechanic_reply)

        reply_lay.addWidget(self.workshop_reply_input, 1)
        reply_lay.addWidget(self.workshop_reply_btn)
        inbox_layout.addWidget(reply_bar)

        layout.addWidget(inbox_card, 1)
        return page

    def send_mechanic_reply(self):
        user = self.current_user or {}
        mechanic_id = user.get("mechanic_id")
        if not mechanic_id:
            return
        text = self.workshop_reply_input.text().strip()
        if not text:
            return
        self.workshop_reply_input.clear()
        add_message(mechanic_id, "mechanic", text)
        self.refresh_mechanic_workshop_page()
        QTimer.singleShot(50, lambda: self.workshop_scroll.verticalScrollBar().setValue(
            self.workshop_scroll.verticalScrollBar().maximum()
        ))

    def refresh_mechanic_workshop_page(self):
        user = self.current_user or {}
        if user.get("user_type") != "mechanic":
            return

        mechanic_record = get_mechanic_by_id(user.get("mechanic_id")) or {}
        company = user.get("company_name", "")
        city = user.get("city", "")
        district = user.get("district", "")
        postal = user.get("postal_code", "")
        address = user.get("company_address", "")
        company_phone = user.get("company_phone") or user.get("phone", "")
        email = user.get("email", "")
        full_name = f"{user.get('first_name','')} {user.get('last_name','')}".strip()
        specialty = user.get("specialty") or mechanic_record.get("specialty", "")
        experience = user.get("experience_years")
        if experience is None:
            experience = mechanic_record.get("experience_years", 0)
        brands = user.get("brands") or mechanic_record.get("brands", [])
        if isinstance(brands, list):
            brands_text = ", ".join(brands)
        else:
            brands_text = str(brands)

        self.workshop_title.setText(company or "Tamirhane")
        details = []
        if full_name:
            details.append(f"Yetkili: {full_name}")
        if company_phone:
            details.append(f"Şirket Tel: {company_phone}")
        if email:
            details.append(email)
        loc_parts = [p for p in (address, f"{district}/{city}".strip("/"), postal) if p]
        if loc_parts:
            details.append(" • ".join(loc_parts))
        if specialty:
            details.append(f"Uzmanlık: {specialty}")
        try:
            exp_int = int(experience)
        except (TypeError, ValueError):
            exp_int = 0
        if exp_int > 0:
            details.append(f"Deneyim: {exp_int} yıl")
        if brands_text:
            details.append(f"Markalar: {brands_text}")
        self.workshop_subtitle.setText("   •   ".join(details) or "Tamirhane bilgisi yok.")

        while self.workshop_messages_layout.count() > 1:
            item = self.workshop_messages_layout.takeAt(0)
            w = item.widget()
            if w is not None:
                w.deleteLater()

        mechanic_id = user.get("mechanic_id")
        inbox = get_mechanic_inbox(mechanic_id) if mechanic_id else {"messages": [], "reports": []}
        messages = inbox["messages"]

        if not messages:
            self.workshop_desc.setText(
                "Henüz mesaj yok. Müşteriler size 'En Yakın Tamirciler' listesinden ulaşıp mesaj ve analiz raporu gönderebilir."
            )
            return

        reports = inbox["reports"]
        self.workshop_desc.setText(
            f"{len(messages)} mesaj  •  {len(reports)} analiz raporu"
        )

        for msg in messages:
            bubble = self._build_workshop_message_row(msg)
            self.workshop_messages_layout.insertWidget(
                self.workshop_messages_layout.count() - 1, bubble
            )

    def _build_workshop_message_row(self, msg):
        is_own = msg.get("sender") == "mechanic"

        bubble = QFrame()
        bubble.setObjectName("InboxOwnBubble" if is_own else "InboxCustomerBubble")
        bubble.setSizePolicy(QSizePolicy.Policy.Maximum, QSizePolicy.Policy.Minimum)
        v = QVBoxLayout(bubble)
        v.setContentsMargins(14, 9, 14, 8)
        v.setSpacing(4)

        who = "Siz" if is_own else "Müşteri"
        meta = QLabel(f"{who}  •  {msg.get('time','')}")
        meta.setObjectName("InboxBubbleMeta")
        v.addWidget(meta)

        att = msg.get("attachment")
        if att:
            title = att.get("title", "Analiz Raporu")
            summary = att.get("summary", "")
            entry = att.get("entry")
            chip = QLabel(f"📎  {title}")
            chip.setObjectName("InboxAttachmentChip")
            chip.setWordWrap(True)
            v.addWidget(chip)
            if summary:
                sm = QLabel(summary)
                sm.setObjectName("InboxAttachmentSummary")
                sm.setWordWrap(True)
                v.addWidget(sm)
            if entry:
                open_btn = QPushButton("▸  Raporu görüntüle")
                open_btn.setObjectName("InboxReportLink")
                open_btn.setCursor(Qt.CursorShape.PointingHandCursor)
                open_btn.clicked.connect(lambda _=False, e=entry: self._open_received_report(e))
                v.addWidget(open_btn)

        text = msg.get("text") or ""
        if text:
            body = QLabel(text)
            body.setWordWrap(True)
            body.setObjectName("InboxBubbleText")
            body.setMaximumWidth(440)
            v.addWidget(body)

        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        if is_own:
            row.addStretch(1)
            row.addWidget(bubble)
        else:
            row.addWidget(bubble)
            row.addStretch(1)
        wrapper = QWidget()
        wrapper.setLayout(row)
        return wrapper

    def _open_received_report(self, entry):
        if not entry:
            return
        dialog = HistoryDetailDialog(entry, self)
        dialog.exec()

    def select_image(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Araç Görseli Seç",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)"
        )

        if not file_path:
            return

        self.current_image_path = file_path
        pixmap = QPixmap(file_path)

        if pixmap.isNull():
            QMessageBox.warning(self, "Hata", "Görsel açılamadı.")
            return

        scaled = pixmap.scaled(
            self.image_label.width() - 20,
            self.image_label.height() - 20,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        self.image_label.setPixmap(scaled)
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

    def run_mock_analysis(self):
        if not self.current_image_path:
            QMessageBox.information(self, "Bilgi", "Lütfen önce bir araç görseli seçin.")
            return

        vehicle = self._collect_vehicle_info()
        if vehicle is None:
            return

        import tempfile
        base, ext = os.path.splitext(os.path.basename(self.current_image_path))
        out_dir = os.path.join(tempfile.gettempdir(), "autodamage_annotated")
        os.makedirs(out_dir, exist_ok=True)
        output_path = os.path.join(out_dir, f"{base}_annotated{ext or '.jpg'}")

        self.analyze_button.setEnabled(False)
        self.status_pill.setText("Analiz Ediliyor...")
        QApplication.processEvents()

        try:
            result = self.detector.analyze(self.current_image_path, output_path)
        except FileNotFoundError as exc:
            self.analyze_button.setEnabled(True)
            self.status_pill.setText("Model Bulunamadı")
            QMessageBox.critical(
                self, "Model Bulunamadı",
                f"Eğitilmiş model dosyası bulunamadı.\n\n{exc}\n\n"
                "desktop_app/models/best.pt dosyasının mevcut olduğundan emin olun.",
            )
            return
        except Exception as exc:
            self.analyze_button.setEnabled(True)
            self.status_pill.setText("Analiz Hatası")
            QMessageBox.critical(
                self, "Analiz Hatası",
                f"Model analizi sırasında hata oluştu:\n\n{exc}",
            )
            return

        self.analyze_button.setEnabled(True)
        self.last_analysis = result
        self.last_vehicle = vehicle
        self.last_annotated_image_path = result.get("output_image_path")

        if self.last_annotated_image_path and os.path.exists(self.last_annotated_image_path):
            pix = QPixmap(self.last_annotated_image_path)
            if not pix.isNull():
                scaled = pix.scaled(
                    self.image_label.width() - 20,
                    self.image_label.height() - 20,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation,
                )
                self.image_label.setPixmap(scaled)
                self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.result_status.setText(result["damage_status"])
        self.result_level.setText(result["damage_level"])
        self.result_cost.setText(result["estimated_cost"])
        self.result_parts.setText(", ".join(result["damaged_parts"]) if result["damaged_parts"] else "Belirgin parça tespit edilmedi")
        self.result_confidence.setText(f"%{int(result['confidence'] * 100)}")
        self.result_note.setText(result["note"])

        self.status_pill.setText("Analiz Tamamlandı")

        self.save_button.setText("Analizi Kaydet")
        self.save_button.setEnabled(True)
        self.save_button.show()

    def save_analysis(self):
        if not self.last_analysis or not self.last_vehicle:
            return

        self.saved_analysis = self.last_analysis

        entry = {
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "image_path": self.last_annotated_image_path or self.current_image_path,
            "original_image_path": self.current_image_path,
            "analysis": self.last_analysis,
            "vehicle": self.last_vehicle,
        }

        email = (self.current_user or {}).get("email")
        if email:
            try:
                from database.crud import save_analysis_report
                db_id = save_analysis_report(email, entry)
                if db_id:
                    entry["db_id"] = db_id
            except Exception:
                pass

        self.history_entries.insert(0, entry)

        self.refresh_marketplace_page()
        self.refresh_history_page()

        self._persist_analysis_to_db(entry)

        self.save_button.setText("Kaydedildi ✓")
        self.save_button.setEnabled(False)

        parts = self.last_analysis.get("damaged_parts") or []
        vehicle_label = f"{self.last_vehicle['brand']} {self.last_vehicle['model']}"
        if self.last_vehicle.get("year"):
            vehicle_label += f" ({self.last_vehicle['year']})"

        if parts:
            QMessageBox.information(
                self,
                "Kaydedildi",
                f"Analiz görseliyle birlikte kaydedildi.\n\nAraç: {vehicle_label}\n"
                f"{len(parts)} hasarlı parça için marka bazlı fiyat önerisi hazırlandı."
            )
        else:
            QMessageBox.information(
                self,
                "Kaydedildi",
                f"Analiz görseliyle birlikte kaydedildi.\n\nAraç: {vehicle_label}\n"
                "Belirgin hasarlı parça tespit edilmediği için fiyat karşılaştırması yapılmayacak."
            )

    def _persist_analysis_to_db(self, entry):
        """Kaydedilen analiz kaydını PostgreSQL'deki dataset_analyses tablosuna
        iletir. Veritabanı kurulu değilse veya bağlantı başarısızsa sessizce
        geçilir — kullanıcı arayüzü etkilenmez."""
        try:
            from database.crud import save_dataset_analysis
        except Exception:
            return

        analysis = entry.get("analysis") or {}
        vehicle = entry.get("vehicle") or {}
        parts = analysis.get("damaged_parts") or []
        brand = vehicle.get("brand", "") or "Bilinmeyen"
        model = vehicle.get("model", "") or ""
        year = vehicle.get("year", "") or ""
        dataset_name = f"{brand} {model} {year}".strip() or "damage_analysis"

        try:
            save_dataset_analysis(
                dataset_name=dataset_name,
                num_classes=len(parts),
                total_images=1,
                imbalance_status=analysis.get("damage_level"),
                recommended_augmentations=analysis.get("damage_status"),
                selected_augmentations=parts,
                notes=analysis.get("note"),
            )
        except Exception:
            pass

    def switch_page(self, index):
        self.pages.setCurrentIndex(index)

        for i, btn in enumerate(self.menu_buttons):
            btn.setObjectName("MenuButtonActive" if i == index else "MenuButton")

        self.setStyleSheet(APP_STYLE)

    def build_auth_view(self):
        self.auth_stack = QStackedWidget()
        self.auth_stack.addWidget(self.build_login_page())
        self.auth_stack.addWidget(self.build_register_page())
        self.auth_stack.addWidget(self.build_mechanic_register_page())
        return self.auth_stack

    def _build_brand_header(self):
        logo_lbl = make_app_logo_label(max_width=260, max_height=220)
        if logo_lbl is not None:
            wrap = QVBoxLayout()
            wrap.setSpacing(0)
            wrap.addWidget(logo_lbl, alignment=Qt.AlignmentFlag.AlignCenter)
            return wrap

        brand_row = QHBoxLayout()
        brand_row.setSpacing(12)

        badge = QFrame()
        badge.setObjectName("BrandBadge")
        badge.setFixedSize(44, 44)
        badge_layout = QVBoxLayout(badge)
        badge_layout.setContentsMargins(0, 0, 0, 0)
        letter = QLabel("A")
        letter.setObjectName("BrandLetter")
        letter.setAlignment(Qt.AlignmentFlag.AlignCenter)
        badge_layout.addWidget(letter)

        brand_text = QVBoxLayout()
        brand_text.setSpacing(2)
        brand_title = QLabel("AutoDamage")
        brand_title.setObjectName("BrandTitle")
        brand_sub = QLabel("AI ASSISTANT")
        brand_sub.setObjectName("BrandSubtitle")
        brand_text.addWidget(brand_title)
        brand_text.addWidget(brand_sub)

        brand_row.addWidget(badge)
        brand_row.addLayout(brand_text)
        brand_row.addStretch()
        return brand_row

    def _form_field(self, label_text, placeholder, echo_mode=None):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(6)
        label = QLabel(label_text)
        label.setObjectName("FormLabel")
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        if echo_mode is not None:
            field.setEchoMode(echo_mode)
        wrapper.addWidget(label)
        wrapper.addWidget(field)
        return wrapper, field

    def build_login_page(self):
        page = QWidget()
        outer = QVBoxLayout(page)
        outer.setContentsMargins(24, 24, 24, 24)
        outer.setSpacing(0)
        outer.addStretch()

        row = QHBoxLayout()
        row.addStretch()

        card = QFrame()
        card.setObjectName("Card")
        card.setFixedWidth(440)
        form = QVBoxLayout(card)
        form.setContentsMargins(34, 32, 34, 28)
        form.setSpacing(14)

        title = QLabel("Giriş Yap")
        title.setObjectName("PageTitle")
        subtitle = QLabel("Hesabınızla giriş yapın.")
        subtitle.setObjectName("Muted")

        email_wrap, self.login_email = self._form_field("GMAIL", "ornek@gmail.com")
        phone_wrap, self.login_phone = self._form_field("TELEFON", "05XX XXX XX XX")
        self.login_phone.returnPressed.connect(self.handle_login)
        self.login_email.returnPressed.connect(self.handle_login)

        login_btn = QPushButton("Giriş Yap")
        login_btn.setObjectName("PrimaryButton")
        login_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        login_btn.clicked.connect(self.handle_login)

        switch_btn = QPushButton("Hesabın yok mu?  Kayıt Ol")
        switch_btn.setObjectName("LinkButton")
        switch_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        switch_btn.clicked.connect(lambda: self.auth_stack.setCurrentIndex(1))

        mechanic_btn = QPushButton("Tamirci olarak kayıt ol")
        mechanic_btn.setObjectName("LinkButton")
        mechanic_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        mechanic_btn.clicked.connect(lambda: self.auth_stack.setCurrentIndex(2))

        form.addLayout(self._build_brand_header())
        form.addSpacing(12)
        form.addWidget(title)
        form.addWidget(subtitle)
        form.addSpacing(10)
        form.addLayout(email_wrap)
        form.addLayout(phone_wrap)
        form.addSpacing(6)
        form.addWidget(login_btn)
        form.addWidget(switch_btn)
        form.addWidget(mechanic_btn)

        row.addWidget(card)
        row.addStretch()
        outer.addLayout(row)
        outer.addStretch()
        return page

    def build_register_page(self):
        page = QWidget()
        outer = QVBoxLayout(page)
        outer.setContentsMargins(24, 24, 24, 24)
        outer.setSpacing(0)
        outer.addStretch()

        row = QHBoxLayout()
        row.addStretch()

        card = QFrame()
        card.setObjectName("Card")
        card.setFixedWidth(460)
        form = QVBoxLayout(card)
        form.setContentsMargins(34, 32, 34, 28)
        form.setSpacing(12)

        title = QLabel("Kayıt Ol")
        title.setObjectName("PageTitle")
        subtitle = QLabel("Yeni bir hesap oluşturun.")
        subtitle.setObjectName("Muted")

        first_wrap, self.reg_first_name = self._form_field("İSİM", "Adınız")
        last_wrap, self.reg_last_name = self._form_field("SOYİSİM", "Soyadınız")
        phone_wrap, self.reg_phone = self._form_field("TELEFON NUMARASI", "05XX XXX XX XX")
        email_wrap, self.reg_email = self._form_field("GMAIL", "ornek@gmail.com")

        register_btn = QPushButton("Kayıt Ol")
        register_btn.setObjectName("PrimaryButton")
        register_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        register_btn.clicked.connect(self.handle_register)

        switch_btn = QPushButton("Zaten hesabın var mı?  Giriş Yap")
        switch_btn.setObjectName("LinkButton")
        switch_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        switch_btn.clicked.connect(lambda: self.auth_stack.setCurrentIndex(0))

        mechanic_btn = QPushButton("Tamirci olarak kayıt ol")
        mechanic_btn.setObjectName("LinkButton")
        mechanic_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        mechanic_btn.clicked.connect(lambda: self.auth_stack.setCurrentIndex(2))

        form.addLayout(self._build_brand_header())
        form.addSpacing(12)
        form.addWidget(title)
        form.addWidget(subtitle)
        form.addSpacing(8)
        form.addLayout(first_wrap)
        form.addLayout(last_wrap)
        form.addLayout(phone_wrap)
        form.addLayout(email_wrap)
        form.addSpacing(6)
        form.addWidget(register_btn)
        form.addWidget(switch_btn)
        form.addWidget(mechanic_btn)

        row.addWidget(card)
        row.addStretch()
        outer.addLayout(row)
        outer.addStretch()
        return page

    def build_mechanic_register_page(self):
        page = QWidget()
        outer = QVBoxLayout(page)
        outer.setContentsMargins(24, 18, 24, 18)
        outer.setSpacing(0)
        outer.addStretch()

        row = QHBoxLayout()
        row.addStretch()

        card = QFrame()
        card.setObjectName("Card")
        card.setFixedWidth(560)
        form = QVBoxLayout(card)
        form.setContentsMargins(30, 22, 30, 22)
        form.setSpacing(10)

        title = QLabel("Tamirci Kayıt")
        title.setObjectName("PageTitle")
        subtitle = QLabel("Tamirhane bilgilerinizle kayıt olun.")
        subtitle.setObjectName("Muted")

        first_wrap, self.mreg_first_name = self._form_field("İSİM", "Adınız")
        last_wrap, self.mreg_last_name = self._form_field("SOYİSİM", "Soyadınız")
        phone_wrap, self.mreg_phone = self._form_field("TELEFON NUMARASI", "05XX XXX XX XX")
        email_wrap, self.mreg_email = self._form_field("GMAIL", "ornek@gmail.com")
        company_wrap, self.mreg_company = self._form_field("ŞİRKET ADI", "Örn. Yıldız Oto Servis")
        city_wrap, self.mreg_city = self._form_field("İL", "İstanbul")
        district_wrap, self.mreg_district = self._form_field("İLÇE", "Beşiktaş")
        postal_wrap, self.mreg_postal = self._form_field("POSTA KODU", "34000")
        address_wrap, self.mreg_address = self._form_field("ŞİRKET ADRESİ", "Cadde, Sokak, No")

        row1 = QHBoxLayout()
        row1.setSpacing(12)
        row1.addLayout(first_wrap)
        row1.addLayout(last_wrap)

        row2 = QHBoxLayout()
        row2.setSpacing(12)
        row2.addLayout(phone_wrap)
        row2.addLayout(email_wrap)

        row3 = QHBoxLayout()
        row3.setSpacing(12)
        row3.addLayout(city_wrap)
        row3.addLayout(district_wrap)
        row3.addLayout(postal_wrap)

        register_btn = QPushButton("Tamirci Olarak Kayıt Ol")
        register_btn.setObjectName("PrimaryButton")
        register_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        register_btn.clicked.connect(self.handle_mechanic_register)

        back_btn = QPushButton("Geri: Giriş Yap")
        back_btn.setObjectName("LinkButton")
        back_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        back_btn.clicked.connect(lambda: self.auth_stack.setCurrentIndex(0))

        form.addLayout(self._build_brand_header())
        form.addSpacing(6)
        form.addWidget(title)
        form.addWidget(subtitle)
        form.addSpacing(6)
        form.addLayout(row1)
        form.addLayout(row2)
        form.addLayout(company_wrap)
        form.addLayout(row3)
        form.addLayout(address_wrap)
        form.addSpacing(4)
        form.addWidget(register_btn)
        form.addWidget(back_btn)

        row.addWidget(card)
        row.addStretch()
        outer.addLayout(row)
        outer.addStretch()
        return page

    def handle_login(self):
        email = (self.login_email.text() or "").strip().lower()
        phone = (self.login_phone.text() or "").strip()

        user, msg = login_user(email, phone)
        if user is None:
            QMessageBox.warning(self, "Giriş Başarısız", msg)
            return

        self.current_user = user
        self.login_email.clear()
        self.login_phone.clear()
        self._load_history_from_db()
        self.refresh_history_page()
        self.refresh_marketplace_page()
        self.refresh_user_strip()
        self._refresh_own_car_display()
        self._apply_role_visibility()
        self.outer_stack.setCurrentIndex(1)

    def handle_logout(self):
        if not self.current_user:
            return
        confirm = QMessageBox.question(
            self,
            "Çıkış Yap",
            "Hesabınızdan çıkış yapmak istediğinize emin misiniz?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if confirm != QMessageBox.StandardButton.Yes:
            return
        self.current_user = None
        self.history_entries = []
        self._reset_analysis_page_state()
        self.refresh_history_page()
        self.refresh_marketplace_page()
        self.refresh_user_strip()
        self._refresh_own_car_display()
        self._apply_role_visibility()
        self.switch_page(0)
        self.auth_stack.setCurrentIndex(0)
        self.outer_stack.setCurrentIndex(0)

    def _reset_analysis_page_state(self):
        """Hasar analizi sayfasındaki geçici UI durumunu sıfırlar
        (yüklenen görsel, son analiz sonucu vb.). Kaydedilmiş raporları
        (history_entries) etkilemez."""
        self.current_image_path = None
        self.last_analysis = None
        self.last_vehicle = None
        self.saved_analysis = None

        if hasattr(self, "image_label") and self.image_label is not None:
            self.image_label.setPixmap(QPixmap())
            self.image_label.setText(
                "Görsel henüz yüklenmedi\n\nBurada araç görseli önizlenecek"
            )
            self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        if hasattr(self, "result_status"):
            self.result_status.setText("Henüz analiz yapılmadı")
            self.result_level.setText("-")
            self.result_cost.setText("-")
            self.result_parts.setText("-")
            self.result_confidence.setText("-")
            self.result_note.setText("-")

        if hasattr(self, "status_pill"):
            self.status_pill.setText("Bekleniyor")

        if hasattr(self, "save_button"):
            self.save_button.setText("Analizi Kaydet")
            self.save_button.setEnabled(True)
            self.save_button.hide()

    def _apply_role_visibility(self):
        is_mechanic = (self.current_user or {}).get("user_type") == "mechanic"
        self.btn_workshop.setVisible(is_mechanic)
        self.btn_messages.setVisible(not is_mechanic)
        if hasattr(self, "notif_wrap"):
            self.notif_wrap.setVisible(not is_mechanic)
        if is_mechanic:
            self.refresh_mechanic_workshop_page()
        else:
            self.refresh_messages_page()
        self.refresh_notification_badge()

    def open_mechanic_profile_dialog(self):
        if not self.current_user or self.current_user.get("user_type") != "mechanic":
            return
        mechanic = get_mechanic_by_id(self.current_user.get("mechanic_id")) or {}
        dialog = MechanicProfileDialog(self.current_user, mechanic, self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        values = dialog.get_values()
        ok, msg = update_mechanic_profile(
            self.current_user.get("mechanic_id"),
            values["company_name"],
            values["company_phone"],
            values["city"],
            values["district"],
            values["postal_code"],
            values["company_address"],
            specialty=values["specialty"],
            experience_years=values["experience_years"],
            brands=values["brands"],
        )
        if not ok:
            QMessageBox.warning(self, "Tamirhane Profili", msg)
            return
        self.current_user.update(values)
        self.refresh_mechanic_workshop_page()
        QMessageBox.information(self, "Tamirhane Profili", msg)

    def open_profile_dialog(self):
        if not self.current_user:
            return
        dialog = ProfileDialog(self.current_user, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            updated = dialog.get_values()

            geo = None
            addr_inputs = {
                "address": updated.get("home_address", ""),
                "city": updated.get("home_city", ""),
                "district": updated.get("home_district", ""),
            }
            has_address_input = any(addr_inputs.values())
            if has_address_input:
                QApplication.setOverrideCursor(Qt.CursorShape.WaitCursor)
                try:
                    geo = geocode_address(
                        addr_inputs["address"],
                        city=addr_inputs["city"],
                        district=addr_inputs["district"],
                    )
                finally:
                    QApplication.restoreOverrideCursor()
            if geo:
                updated["home_lat"] = geo["lat"]
                updated["home_lon"] = geo["lon"]
                if geo.get("city") and not updated.get("home_city"):
                    updated["home_city"] = geo["city"]
                if geo.get("district") and not updated.get("home_district"):
                    updated["home_district"] = geo["district"]

            self.current_user.update(updated)
            email = self.current_user.get("email")
            if email:
                try:
                    from database.crud import update_user_by_email
                    update_user_by_email(email, updated)
                except Exception:
                    pass

            if updated.get("home_lat") is not None and updated.get("home_lon") is not None:
                set_user_location(
                    updated.get("home_city") or "",
                    updated.get("home_district") or "",
                    float(updated["home_lat"]), float(updated["home_lon"]),
                )
                if hasattr(self, "loc_value_label"):
                    self._update_location_label()
                if hasattr(self, "mechanics_layout"):
                    self._populate_mechanics()
                QMessageBox.information(
                    self, "Konum Kaydedildi",
                    f"Adresiniz kaydedildi ve konum güncellendi.\n\n"
                    f"Bulunan konum: {geo.get('district') or '-'} / {geo.get('city') or '-'}\n"
                    f"En yakın tamirciler bu konuma göre listelenecek.",
                )
            elif has_address_input:
                QMessageBox.warning(
                    self, "Konum Bulunamadı",
                    "Adres kaydedildi fakat koordinatlar bulunamadı.\n\n"
                    "• En azından İL ve İLÇE alanlarını eksiksiz doldurun\n"
                    "• İl/İlçe adlarını Türkçe karakterleriyle doğru yazın "
                    "(örn. \"İstanbul\", \"Beşiktaş\")\n"
                    "• Çok özel adresler bulunamayabilir; daha kısa tutun.",
                )

            self.refresh_user_strip()
            self._refresh_own_car_display()

    def handle_register(self):
        ok, msg = register_user(
            self.reg_first_name.text(),
            self.reg_last_name.text(),
            self.reg_phone.text(),
            self.reg_email.text(),
        )
        if not ok:
            QMessageBox.warning(self, "Kayıt", msg)
            return

        self.login_email.setText(self.reg_email.text().strip().lower())
        self.login_phone.setText(self.reg_phone.text().strip())

        self.reg_first_name.clear()
        self.reg_last_name.clear()
        self.reg_phone.clear()
        self.reg_email.clear()

        QMessageBox.information(self, "Kayıt", f"{msg}\nŞimdi giriş yapabilirsiniz.")
        self.auth_stack.setCurrentIndex(0)

    def handle_mechanic_register(self):
        ok, msg = register_mechanic(
            self.mreg_first_name.text(),
            self.mreg_last_name.text(),
            self.mreg_phone.text(),
            self.mreg_email.text(),
            self.mreg_company.text(),
            self.mreg_city.text(),
            self.mreg_district.text(),
            self.mreg_postal.text(),
            self.mreg_address.text(),
        )
        if not ok:
            QMessageBox.warning(self, "Tamirci Kayıt", msg)
            return

        self.login_email.setText(self.mreg_email.text().strip().lower())
        self.login_phone.setText(self.mreg_phone.text().strip())

        for w in (self.mreg_first_name, self.mreg_last_name, self.mreg_phone,
                  self.mreg_email, self.mreg_company, self.mreg_city,
                  self.mreg_district, self.mreg_postal, self.mreg_address):
            w.clear()

        QMessageBox.information(self, "Tamirci Kayıt",
                                f"{msg}\nŞimdi giriş yapabilirsiniz.")
        self.auth_stack.setCurrentIndex(0)


class HistoryDetailDialog(QDialog):
    def __init__(self, entry, parent=None):
        super().__init__(parent)
        analysis = entry["analysis"]
        self.setWindowTitle(f"Analiz Detayı • {entry['date']}")
        self.setStyleSheet(APP_STYLE)
        self.resize(960, 600)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(20)

        image_card = QFrame()
        image_card.setObjectName("Card")
        image_layout = QVBoxLayout(image_card)
        image_layout.setContentsMargins(18, 18, 18, 18)
        image_layout.setSpacing(10)

        image_title = QLabel("Araç Görseli")
        image_title.setObjectName("SectionTitle")

        self.image_label = QLabel()
        self.image_label.setObjectName("ImagePlaceholder")
        self.image_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.image_label.setMinimumSize(420, 420)

        image_path = entry.get("image_path")
        if image_path:
            pixmap = QPixmap(image_path)
            if not pixmap.isNull():
                scaled = pixmap.scaled(
                    440, 440,
                    Qt.AspectRatioMode.KeepAspectRatio,
                    Qt.TransformationMode.SmoothTransformation
                )
                self.image_label.setPixmap(scaled)
            else:
                self.image_label.setText("Görsel bulunamadı\n(dosya taşınmış veya silinmiş olabilir)")
        else:
            self.image_label.setText("Bu kayıt için görsel bulunmuyor")

        image_layout.addWidget(image_title)
        image_layout.addWidget(self.image_label, 1)

        details_card = QFrame()
        details_card.setObjectName("Card")
        details_layout = QVBoxLayout(details_card)
        details_layout.setContentsMargins(22, 22, 22, 22)
        details_layout.setSpacing(14)

        header_row = QHBoxLayout()
        details_title = QLabel("Analiz Detayı")
        details_title.setObjectName("SectionTitle")
        date_pill = QLabel(entry["date"])
        date_pill.setObjectName("StatusPill")
        date_pill.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_row.addWidget(details_title)
        header_row.addStretch()
        header_row.addWidget(date_pill)

        parts = analysis.get("damaged_parts") or []
        vehicle = entry.get("vehicle") or {}
        vehicle_parts = []
        if vehicle.get("brand") and vehicle.get("model"):
            vehicle_parts.append(f"{vehicle['brand']} {vehicle['model']}")
        if vehicle.get("year"):
            vehicle_parts.append(vehicle["year"])
        vehicle_text = "  •  ".join(vehicle_parts) if vehicle_parts else "Araç bilgisi yok"
        source_text = "Kendi aracım" if vehicle.get("source") == "own" else ("Başka araç" if vehicle.get("source") == "other" else "-")

        rows = [
            ("Araç", vehicle_text),
            ("Araç Kaynağı", source_text),
            ("Hasar Durumu", analysis.get("damage_status", "-")),
            ("Hasar Seviyesi", analysis.get("damage_level", "-")),
            ("Tahmini Maliyet", analysis.get("estimated_cost", "-")),
            ("Hasarlı Parçalar", ", ".join(parts) if parts else "Belirgin parça tespit edilmedi"),
            ("Model Güveni", f"%{int(analysis.get('confidence', 0) * 100)}"),
            ("Açıklama", analysis.get("note", "-")),
        ]

        grid = QGridLayout()
        grid.setHorizontalSpacing(24)
        grid.setVerticalSpacing(18)
        grid.setColumnStretch(0, 0)
        grid.setColumnStretch(1, 1)

        for row, (key, value) in enumerate(rows):
            key_label = QLabel(key)
            key_label.setObjectName("ResultKey")
            key_label.setMinimumWidth(130)
            key_label.setAlignment(Qt.AlignmentFlag.AlignTop)

            value_label = QLabel(value)
            value_label.setObjectName("ResultValue")
            value_label.setWordWrap(True)

            grid.addWidget(key_label, row, 0)
            grid.addWidget(value_label, row, 1)

        close_button = QPushButton("Kapat")
        close_button.setObjectName("GhostButton")
        close_button.setCursor(Qt.CursorShape.PointingHandCursor)
        close_button.clicked.connect(self.accept)

        details_layout.addLayout(header_row)
        details_layout.addLayout(grid)
        details_layout.addStretch()
        details_layout.addWidget(close_button)

        layout.addWidget(image_card, 1)
        layout.addWidget(details_card, 1)



class CustomLocationDialog(QDialog):
    """Küçük bir diyalog: kullanıcı farklı bir adres girerek o konuma göre
    en yakın tamircileri aratabilsin."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Farklı Konumla Ara")
        self.setStyleSheet(APP_STYLE)
        self.setFixedSize(460, 360)

        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 20)
        root.setSpacing(14)

        title = QLabel("Farklı Konumla Ara")
        title.setObjectName("PageTitle")
        hint = QLabel("Girdiğiniz adrese en yakın tamirciler listelenecektir.")
        hint.setObjectName("Muted")
        hint.setWordWrap(True)

        def _mk(label_text, placeholder):
            wrap = QVBoxLayout()
            wrap.setSpacing(6)
            lbl = QLabel(label_text)
            lbl.setObjectName("FormLabel")
            edt = QLineEdit()
            edt.setPlaceholderText(placeholder)
            wrap.addWidget(lbl)
            wrap.addWidget(edt)
            return wrap, edt

        city_wrap, self.city_input = _mk("İL", "İstanbul")
        district_wrap, self.district_input = _mk("İLÇE", "Kadıköy")
        address_wrap, self.address_input = _mk("ADRES", "Mahalle, Cadde, Sokak, No")

        row = QHBoxLayout()
        row.setSpacing(12)
        row.addLayout(city_wrap)
        row.addLayout(district_wrap)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(12)
        cancel_btn = QPushButton("Vazgeç")
        cancel_btn.setObjectName("GhostButton")
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.clicked.connect(self.reject)
        ok_btn = QPushButton("Ara")
        ok_btn.setObjectName("PrimaryButton")
        ok_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        ok_btn.clicked.connect(self.accept)
        btn_row.addWidget(cancel_btn, 1)
        btn_row.addWidget(ok_btn, 2)

        root.addWidget(title)
        root.addWidget(hint)
        root.addLayout(row)
        root.addLayout(address_wrap)
        root.addStretch()
        root.addLayout(btn_row)

    def get_values(self):
        return {
            "city": self.city_input.text().strip(),
            "district": self.district_input.text().strip(),
            "address": self.address_input.text().strip(),
        }


class ProfileDialog(QDialog):
    def __init__(self, user, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Profil Düzenle")
        self.setStyleSheet(APP_STYLE)
        self.setFixedSize(520, 720)

        self._photo_path = user.get("photo_path", "") or ""

        self.setFixedSize(520, 860)

        root = QVBoxLayout(self)
        root.setContentsMargins(28, 28, 28, 24)
        root.setSpacing(14)

        title = QLabel("Profil Düzenle")
        title.setObjectName("PageTitle")
        subtitle = QLabel(f"{user.get('first_name', '')} {user.get('last_name', '')} • {user.get('email', '')}")
        subtitle.setObjectName("Muted")

        photo_row = QHBoxLayout()
        photo_row.setSpacing(16)

        self.photo_label = QLabel()
        self.photo_label.setFixedSize(120, 120)
        self.photo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        photo_actions = QVBoxLayout()
        photo_actions.setSpacing(8)
        photo_caption = QLabel("PROFİL FOTOĞRAFI")
        photo_caption.setObjectName("FormLabel")
        self.photo_path_label = QLabel()
        self.photo_path_label.setObjectName("Muted")
        self.photo_path_label.setWordWrap(True)

        pick_btn = QPushButton("Fotoğraf Seç")
        pick_btn.setObjectName("GhostButton")
        pick_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        pick_btn.clicked.connect(self._pick_photo)

        clear_btn = QPushButton("Kaldır")
        clear_btn.setObjectName("LinkButton")
        clear_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        clear_btn.clicked.connect(self._clear_photo)

        photo_actions.addWidget(photo_caption)
        photo_actions.addWidget(self.photo_path_label)
        photo_actions.addWidget(pick_btn)
        photo_actions.addWidget(clear_btn)
        photo_actions.addStretch()

        photo_row.addWidget(self.photo_label)
        photo_row.addLayout(photo_actions, 1)

        plate_wrap, self.plate_input = self._field("ARAÇ PLAKASI", "34 ABC 123", user.get("plate", ""))
        brand_wrap, self.brand_combo = self._brand_combo("ARAÇ MARKASI", user.get("car_brand", ""))
        model_wrap, self.model_combo = self._model_combo("ARAÇ MODELİ", user.get("car_brand", ""), user.get("car_model", ""))
        year_wrap, self.year_combo = self._year_combo("ÜRETİM YILI", user.get("year", ""))
        self.brand_combo.currentIndexChanged.connect(self._on_brand_changed)

        home_title = QLabel("KONUM BİLGİSİ")
        home_title.setObjectName("FormLabel")
        home_hint = QLabel("En yakın tamirciler bu konuma göre listelenecek.")
        home_hint.setObjectName("Muted")
        home_hint.setWordWrap(True)

        home_city_wrap, self.home_city_input = self._field("İL", "İstanbul", user.get("home_city", ""))
        home_district_wrap, self.home_district_input = self._field("İLÇE", "Beşiktaş", user.get("home_district", ""))
        home_postal_wrap, self.home_postal_input = self._field("POSTA KODU", "34000", user.get("home_postal", ""))
        home_address_wrap, self.home_address_input = self._field(
            "ADRES", "Mahalle, Cadde, Sokak, No", user.get("home_address", "")
        )

        home_loc_row = QHBoxLayout()
        home_loc_row.setSpacing(12)
        home_loc_row.addLayout(home_city_wrap)
        home_loc_row.addLayout(home_district_wrap)
        home_loc_row.addLayout(home_postal_wrap)

        buttons_row = QHBoxLayout()
        buttons_row.setSpacing(12)

        cancel_btn = QPushButton("Vazgeç")
        cancel_btn.setObjectName("GhostButton")
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.clicked.connect(self.reject)

        save_btn = QPushButton("Kaydet")
        save_btn.setObjectName("PrimaryButton")
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.clicked.connect(self.accept)

        buttons_row.addWidget(cancel_btn, 1)
        buttons_row.addWidget(save_btn, 2)

        root.addWidget(title)
        root.addWidget(subtitle)
        root.addSpacing(4)
        root.addLayout(photo_row)
        root.addLayout(plate_wrap)
        root.addLayout(brand_wrap)
        root.addLayout(model_wrap)
        root.addLayout(year_wrap)
        root.addSpacing(6)
        root.addWidget(home_title)
        root.addWidget(home_hint)
        root.addLayout(home_loc_row)
        root.addLayout(home_address_wrap)
        root.addStretch()
        root.addLayout(buttons_row)

        self._refresh_photo_preview()

    def _field(self, label_text, placeholder, value=""):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(6)
        label = QLabel(label_text)
        label.setObjectName("FormLabel")
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        field.setText(value)
        wrapper.addWidget(label)
        wrapper.addWidget(field)
        return wrapper, field

    def _brand_combo(self, label_text, value=""):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(6)
        label = QLabel(label_text)
        label.setObjectName("FormLabel")
        combo = QComboBox()
        combo.setIconSize(QSize(28, 28))
        combo.addItem("Marka seçin")
        for name, color in CAR_BRANDS:
            combo.addItem(load_brand_icon(name, color, 28), name)
        if value:
            idx = combo.findText(value)
            if idx >= 0:
                combo.setCurrentIndex(idx)
        wrapper.addWidget(label)
        wrapper.addWidget(combo)
        return wrapper, combo

    def _model_combo(self, label_text, brand="", value=""):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(6)
        label = QLabel(label_text)
        label.setObjectName("FormLabel")
        combo = QComboBox()
        self._populate_models(combo, brand, value)
        wrapper.addWidget(label)
        wrapper.addWidget(combo)
        return wrapper, combo

    def _populate_models(self, combo, brand, value=""):
        combo.blockSignals(True)
        combo.clear()
        models = BRAND_MODELS.get(brand, [])
        if not brand:
            combo.addItem("Önce marka seçin")
            combo.setEnabled(False)
        elif not models:
            combo.addItem("Model bulunamadı")
            combo.setEnabled(False)
        else:
            combo.addItem("Model seçin")
            for m in models:
                combo.addItem(m)
            combo.setEnabled(True)
            if value:
                idx = combo.findText(value)
                if idx >= 0:
                    combo.setCurrentIndex(idx)
        combo.blockSignals(False)

    def _on_brand_changed(self, _index):
        brand = self.brand_combo.currentText() if self.brand_combo.currentIndex() > 0 else ""
        self._populate_models(self.model_combo, brand)

    def _year_combo(self, label_text, value=""):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(6)
        label = QLabel(label_text)
        label.setObjectName("FormLabel")
        combo = QComboBox()
        combo.addItem("Yıl seçin")
        for year in YEAR_OPTIONS:
            combo.addItem(year)
        if value:
            idx = combo.findText(str(value))
            if idx >= 0:
                combo.setCurrentIndex(idx)
        wrapper.addWidget(label)
        wrapper.addWidget(combo)
        return wrapper, combo

    def _pick_photo(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Profil Fotoğrafı Seç", "",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)"
        )
        if not path:
            return
        self._photo_path = path
        self._refresh_photo_preview()

    def _clear_photo(self):
        self._photo_path = ""
        self._refresh_photo_preview()

    def _refresh_photo_preview(self):
        rounded = make_rounded_pixmap(self._photo_path, 120, radius=16)
        if rounded is not None:
            self.photo_label.setPixmap(rounded)
            self.photo_label.setText("")
            self.photo_label.setStyleSheet("")
            filename = self._photo_path.rsplit("/", 1)[-1].rsplit("\\", 1)[-1]
            self.photo_path_label.setText(filename)
        else:
            self.photo_label.setPixmap(QPixmap())
            self.photo_label.setText("Fotoğraf yok")
            self.photo_label.setStyleSheet(
                "background: qlineargradient(x1:0, y1:0, x2:1, y2:1, "
                "stop:0 rgba(79,107,255,0.18), stop:1 rgba(139,92,246,0.12)); "
                "border: 1px dashed rgba(145, 178, 255, 0.25); "
                "border-radius: 16px; color: #8795c2; font-size: 12px;"
            )
            self.photo_path_label.setText("Henüz fotoğraf seçilmedi")

    def get_values(self):
        brand_value = self.brand_combo.currentText() if self.brand_combo.currentIndex() > 0 else ""
        model_value = self.model_combo.currentText() if (self.model_combo.isEnabled() and self.model_combo.currentIndex() > 0) else ""
        year_value = self.year_combo.currentText() if self.year_combo.currentIndex() > 0 else ""
        return {
            "plate": self.plate_input.text().strip(),
            "car_brand": brand_value,
            "car_model": model_value,
            "year": year_value,
            "photo_path": self._photo_path,
            "home_city": self.home_city_input.text().strip(),
            "home_district": self.home_district_input.text().strip(),
            "home_postal": self.home_postal_input.text().strip(),
            "home_address": self.home_address_input.text().strip(),
        }



SPECIALTY_OPTIONS = [
    "Kaporta & Boya",
    "Kaporta Düzeltme",
    "Oto Boya & Pasta Cila",
    "Mekanik & Elektrik",
    "Elektronik Diagnoz",
    "Komple Hasar Onarım",
    "Motor Tamiri",
    "Şanzıman & Aktarma",
    "Fren & Süspansiyon",
    "Klima & Isıtma",
    "Lastik & Rot-Balans",
    "Ekspertiz",
]


class MechanicProfileDialog(QDialog):
    def __init__(self, user, mechanic=None, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Tamirhane Profil Bilgilerini Düzenle")
        self.setStyleSheet(APP_STYLE)
        self.resize(600, 640)

        mechanic = mechanic or {}
        specialty_value = user.get("specialty") or mechanic.get("specialty", "")
        experience_value = user.get("experience_years")
        if experience_value is None:
            experience_value = mechanic.get("experience_years", 0)
        brands_value = user.get("brands") or mechanic.get("brands", [])
        if isinstance(brands_value, list):
            brands_text = ", ".join(brands_value)
        else:
            brands_text = str(brands_value)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 22, 24, 22)
        outer.setSpacing(14)

        title = QLabel("Tamirhane Profil Bilgilerini Düzenle")
        title.setObjectName("PageTitle")
        subtitle = QLabel("Müşterilere görünen tamirhane bilgilerinizi güncelleyin.")
        subtitle.setObjectName("Muted")
        outer.addWidget(title)
        outer.addWidget(subtitle)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        content = QWidget()
        form = QVBoxLayout(content)
        form.setContentsMargins(0, 0, 0, 0)
        form.setSpacing(12)

        company_wrap, self.company_input = self._field(
            "ŞİRKET ADI", "Örn. Yıldız Oto Servis", user.get("company_name", "")
        )
        phone_wrap, self.phone_input = self._field(
            "ŞİRKET TELEFON NUMARASI", "+90 5XX XXX XX XX",
            user.get("company_phone") or user.get("phone", "")
        )
        city_wrap, self.city_input = self._field(
            "İL", "İstanbul", user.get("city", "")
        )
        district_wrap, self.district_input = self._field(
            "İLÇE", "Beşiktaş", user.get("district", "")
        )
        postal_wrap, self.postal_input = self._field(
            "POSTA KODU", "34000", user.get("postal_code", "")
        )
        address_wrap, self.address_input = self._field(
            "ŞİRKET ADRESİ", "Cadde, Sokak, No", user.get("company_address", "")
        )
        specialty_wrap, self.specialty_input = self._specialty_field(
            "UZMANLIK ALANI", specialty_value
        )
        experience_wrap, self.experience_input = self._experience_field(
            "DENEYİM (YIL)", experience_value
        )
        brands_wrap, self.brands_input = self._field(
            "HİZMET VERİLEN MARKALAR",
            "Virgülle ayırın: BMW, Audi, Volkswagen",
            brands_text,
        )

        form.addLayout(company_wrap)
        form.addLayout(phone_wrap)

        loc_row = QHBoxLayout()
        loc_row.setSpacing(12)
        loc_row.addLayout(city_wrap)
        loc_row.addLayout(district_wrap)
        loc_row.addLayout(postal_wrap)
        form.addLayout(loc_row)

        form.addLayout(address_wrap)

        detail_row = QHBoxLayout()
        detail_row.setSpacing(12)
        detail_row.addLayout(specialty_wrap, 2)
        detail_row.addLayout(experience_wrap, 1)
        form.addLayout(detail_row)

        form.addLayout(brands_wrap)
        form.addStretch(1)

        scroll.setWidget(content)
        outer.addWidget(scroll, 1)

        buttons = QHBoxLayout()
        cancel_btn = QPushButton("Vazgeç")
        cancel_btn.setObjectName("GhostButton")
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.clicked.connect(self.reject)
        save_btn = QPushButton("Kaydet")
        save_btn.setObjectName("PrimaryButton")
        save_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        save_btn.clicked.connect(self.accept)
        buttons.addStretch()
        buttons.addWidget(cancel_btn)
        buttons.addWidget(save_btn)
        outer.addLayout(buttons)

    def _field(self, label_text, placeholder, value=""):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(6)
        label = QLabel(label_text)
        label.setObjectName("FormLabel")
        field = QLineEdit()
        field.setPlaceholderText(placeholder)
        field.setText(value)
        wrapper.addWidget(label)
        wrapper.addWidget(field)
        return wrapper, field

    def _specialty_field(self, label_text, value=""):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(6)
        label = QLabel(label_text)
        label.setObjectName("FormLabel")
        combo = QComboBox()
        combo.setEditable(True)
        combo.addItems(SPECIALTY_OPTIONS)
        if value:
            idx = combo.findText(value)
            if idx >= 0:
                combo.setCurrentIndex(idx)
            else:
                combo.setEditText(value)
        else:
            combo.setEditText("")
        wrapper.addWidget(label)
        wrapper.addWidget(combo)
        return wrapper, combo

    def _experience_field(self, label_text, value=0):
        wrapper = QVBoxLayout()
        wrapper.setSpacing(6)
        label = QLabel(label_text)
        label.setObjectName("FormLabel")
        spin = QSpinBox()
        spin.setRange(0, 80)
        spin.setSuffix(" yıl")
        try:
            spin.setValue(int(value))
        except (TypeError, ValueError):
            spin.setValue(0)
        wrapper.addWidget(label)
        wrapper.addWidget(spin)
        return wrapper, spin

    def get_values(self):
        brands_raw = self.brands_input.text().strip()
        brands_list = [b.strip() for b in brands_raw.split(",") if b.strip()]
        return {
            "company_name": self.company_input.text().strip(),
            "company_phone": self.phone_input.text().strip(),
            "city": self.city_input.text().strip(),
            "district": self.district_input.text().strip(),
            "postal_code": self.postal_input.text().strip(),
            "company_address": self.address_input.text().strip(),
            "specialty": self.specialty_input.currentText().strip(),
            "experience_years": self.experience_input.value(),
            "brands": brands_list,
        }
