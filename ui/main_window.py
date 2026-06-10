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
from ui.pages.matches_page import MatchesPage
from ui.pages.ranking_page import RankingPage
from ui.pages.settings_page import SettingsPage


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("BouleMaster")
        self.resize(1600, 900)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)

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

        # Pages

        self.stack.addWidget(HomePage())
        self.stack.addWidget(TeamsPage())
        self.stack.addWidget(MatchesPage())
        self.stack.addWidget(RankingPage())

        self.stack.addWidget(QWidget())  # Finales
        self.stack.addWidget(QWidget())  # TV
        self.stack.addWidget(QWidget())  # Stats

        self.stack.addWidget(SettingsPage())

        main_layout.addWidget(menu_widget)
        main_layout.addWidget(self.stack)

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