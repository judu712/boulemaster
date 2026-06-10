from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QTableWidget,
    QTableWidgetItem,
    QPushButton
)

from database.database import db


class RankingPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("📊 Classement Live")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
        """)

        layout.addWidget(title)

        self.refresh_button = QPushButton(
            "🔄 Actualiser"
        )

        self.refresh_button.clicked.connect(
            self.load_rankings
        )

        layout.addWidget(
            self.refresh_button
        )

        self.table = QTableWidget()

        self.table.setColumnCount(7)

        self.table.setHorizontalHeaderLabels([
            "Equipe",
            "MJ",
            "V",
            "N",
            "D",
            "Pts",
            "Diff"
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

        self.load_rankings()

    def load_rankings(self):

        self.table.clearContents()

        rankings = db.get_rankings()

        self.table.setRowCount(len(rankings))

        for row, team in enumerate(rankings):

            for col, value in enumerate(team):

                self.table.setItem(
                    row,
                    col,
                    QTableWidgetItem(str(value))
                )