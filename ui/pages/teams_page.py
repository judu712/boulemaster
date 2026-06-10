from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QLabel,
    QTableWidget,
    QTableWidgetItem
)

from PySide6.QtCore import Qt

from database.database import db
from ui.team_dialog import TeamDialog


class TeamsPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("👥 Gestion des équipes")
        title.setAlignment(Qt.AlignLeft)

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
        """)

        layout.addWidget(title)

        top_bar = QHBoxLayout()

        self.add_button = QPushButton("+ Ajouter une équipe")
        self.add_button.setFixedHeight(40)

        self.add_button.clicked.connect(
            self.add_team
        )

        top_bar.addWidget(self.add_button)
        top_bar.addStretch()

        layout.addLayout(top_bar)

        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "ID",
            "Equipe",
            "Joueur 1",
            "Joueur 2"
        ])

        layout.addWidget(self.table)

        self.table.setStyleSheet("""
            QTableWidget{
                background:#102B63;
                border:2px solid #D4AF37;
                color:white;
                gridline-color:#D4AF37;
            }

            QHeaderView::section{
                background:#D4AF37;
                color:black;
                padding:5px;
                font-weight:bold;
            }
        """)

        self.load_teams()

    def load_teams(self):

        teams = db.get_teams()

        self.table.setRowCount(len(teams))

        for row, team in enumerate(teams):

            self.table.setItem(
                row, 0,
                QTableWidgetItem(str(team[0]))
            )

            self.table.setItem(
                row, 1,
                QTableWidgetItem(team[1])
            )

            self.table.setItem(
                row, 2,
                QTableWidgetItem(team[2])
            )

            self.table.setItem(
                row, 3,
                QTableWidgetItem(team[3])
            )

    def add_team(self):

        dialog = TeamDialog()

        if dialog.exec():
            self.load_teams()