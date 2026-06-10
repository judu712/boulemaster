from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox
)

from database.database import db


class TeamDialog(QDialog):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ajouter une équipe")
        self.setFixedSize(400, 300)

        layout = QVBoxLayout(self)

        layout.addWidget(QLabel("Nom équipe"))

        self.team_name = QLineEdit()
        layout.addWidget(self.team_name)

        layout.addWidget(QLabel("Joueur 1"))

        self.player1 = QLineEdit()
        layout.addWidget(self.player1)

        layout.addWidget(QLabel("Joueur 2"))

        self.player2 = QLineEdit()
        layout.addWidget(self.player2)

        save_button = QPushButton("Enregistrer")
        save_button.clicked.connect(self.save_team)

        layout.addWidget(save_button)

    def save_team(self):

        if not self.team_name.text():
            QMessageBox.warning(
                self,
                "Erreur",
                "Nom d'équipe obligatoire"
            )
            return

        db.add_team(
            self.team_name.text(),
            self.player1.text(),
            self.player2.text()
        )

        self.accept()