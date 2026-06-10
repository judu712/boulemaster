from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QFrame
)
from PySide6.QtCore import Qt, QTimer
from datetime import datetime


class StatCard(QFrame):
    def __init__(self, title, value):
        super().__init__()

        self.setFixedSize(220, 120)

        layout = QVBoxLayout(self)

        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)

        value_label = QLabel(value)
        value_label.setAlignment(Qt.AlignCenter)

        title_label.setStyleSheet("""
            color:#D4AF37;
            font-size:14px;
        """)

        value_label.setStyleSheet("""
            color:white;
            font-size:28px;
            font-weight:bold;
        """)

        layout.addWidget(title_label)
        layout.addWidget(value_label)

        self.setStyleSheet("""
            QFrame{
                background-color:#102B63;
                border:2px solid #D4AF37;
                border-radius:15px;
            }
        """)


class HomePage(QWidget):
    def __init__(self):
        super().__init__()

        main_layout = QVBoxLayout(self)

        # Header
        header = QHBoxLayout()

        self.title = QLabel("🏆 TOURNOI PÉTANQUE")
        self.title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
        """)

        self.clock = QLabel()
        self.clock.setStyleSheet("""
            font-size:24px;
            color:#D4AF37;
            font-weight:bold;
        """)

        header.addWidget(self.title)
        header.addStretch()
        header.addWidget(self.clock)

        main_layout.addLayout(header)

        # Cartes
        cards_layout = QHBoxLayout()

        cards_layout.addWidget(StatCard("ÉQUIPES", "10"))
        cards_layout.addWidget(StatCard("TERRAINS", "5"))
        cards_layout.addWidget(StatCard("RONDES", "3"))
        cards_layout.addWidget(StatCard("FORMAT", "Doublettes"))

        main_layout.addSpacing(20)
        main_layout.addLayout(cards_layout)

        # Dernière sauvegarde
        save_box = QFrame()
        save_box.setFixedHeight(120)

        save_layout = QVBoxLayout(save_box)

        save_title = QLabel("Dernière sauvegarde")
        save_title.setAlignment(Qt.AlignCenter)

        save_time = QLabel("Aujourd'hui - 14:25")
        save_time.setAlignment(Qt.AlignCenter)

        save_layout.addWidget(save_title)
        save_layout.addWidget(save_time)

        save_box.setStyleSheet("""
            QFrame{
                background-color:#102B63;
                border:2px solid #D4AF37;
                border-radius:15px;
            }

            QLabel{
                color:white;
                font-size:18px;
            }
        """)

        main_layout.addSpacing(30)
        main_layout.addWidget(save_box)

        main_layout.addStretch()

        timer = QTimer(self)
        timer.timeout.connect(self.update_clock)
        timer.start(1000)

        self.update_clock()

    def update_clock(self):
        now = datetime.now()
        self.clock.setText(now.strftime("%H:%M:%S"))