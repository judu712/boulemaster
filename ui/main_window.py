from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QPushButton,
    QStackedWidget
)

from ui.pages.home_page import HomePage
from ui.pages.teams_page import TeamsPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("BouleMaster")
        self.resize(1600, 900)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

        # ======================
        # MENU GAUCHE
        # ======================

        menu_widget = QWidget()
        menu_widget.setFixedWidth(240)

        menu_layout = QVBoxLayout(menu_widget)

        self.stack = QStackedWidget()

        pages = [
            "🏠 Accueil",
            "👥 Équipes",
            "📋 Matchs",
            "📊 Classement",
            "🏆 Phases Finales",
            "📺 Écran TV",
            "📈 Statistiques",
            "⚙ Paramètres"
        ]

        for index, page_name in enumerate(pages):

            btn = QPushButton(page_name)

            btn.clicked.connect(
                lambda checked=False, i=index:
                self.stack.setCurrentIndex(i)
            )

            menu_layout.addWidget(btn)

        menu_layout.addStretch()

        # ======================
        # PAGES
        # ======================

        self.stack.addWidget(HomePage())
        self.stack.addWidget(TeamsPage())

        # Pages vides temporaires
        for _ in range(6):
            page = QWidget()
            self.stack.addWidget(page)

        main_layout.addWidget(menu_widget)
        main_layout.addWidget(self.stack)

        # ======================
        # STYLE
        # ======================

        self.setStyleSheet("""

            QMainWindow{
                background:#071B45;
            }

            QWidget{
                background:#071B45;
                color:white;
            }

            QPushButton{
                background:#102B63;
                border:2px solid #D4AF37;
                border-radius:12px;
                padding:12px;
                text-align:left;
                font-size:15px;
            }

            QPushButton:hover{
                background:#D4AF37;
                color:black;
            }

        """)