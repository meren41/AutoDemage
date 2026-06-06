import logging
import sys

from PyQt6.QtWidgets import QApplication

from ui.main_window import MainWindow


def _bootstrap_database():
    try:
        from database.crud import init_db
        init_db()
    except Exception as exc:
        logging.getLogger(__name__).warning(
            "Veritabanı hazırlanamadı, uygulama veritabanı olmadan devam edecek: %s", exc
        )


def main():
    logging.basicConfig(level=logging.INFO)
    _bootstrap_database()
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
#apo@♦gmail.com	5511116486