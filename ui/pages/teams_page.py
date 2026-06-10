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

        top_bar.addWidget(self.add_button)
        top_bar.addStretch()

        layout.addLayout(top_bar)

        self.table = QTableWidget()

        self.table.setColumnCount(4)

        self.table.setHorizontalHeaderLabels([
            "N°",
            "Equipe",
            "Joueur 1",
            "Joueur 2"
        ])

        self.table.setRowCount(3)

        self.table.setItem(0,0,QTableWidgetItem("1"))
        self.table.setItem(0,1,QTableWidgetItem("Les Cochonnets"))
        self.table.setItem(0,2,QTableWidgetItem("Jean"))
        self.table.setItem(0,3,QTableWidgetItem("Paul"))

        self.table.setItem(1,0,QTableWidgetItem("2"))
        self.table.setItem(1,1,QTableWidgetItem("Les Pastis"))
        self.table.setItem(1,2,QTableWidgetItem("Marc"))
        self.table.setItem(1,3,QTableWidgetItem("Luc"))

        self.table.setItem(2,0,QTableWidgetItem("3"))
        self.table.setItem(2,1,QTableWidgetItem("Team Apéro"))
        self.table.setItem(2,2,QTableWidgetItem("Tom"))
        self.table.setItem(2,3,QTableWidgetItem("Max"))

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