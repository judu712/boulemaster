from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QLineEdit,
    QSpinBox,
    QCheckBox,
    QPushButton,
    QMessageBox
)

from database.database import db


class SettingsPage(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        title = QLabel("⚙ Paramètres du tournoi")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
        """)

        layout.addWidget(title)

        self.tournament_name = QLineEdit()

        self.terrains = QSpinBox()
        self.terrains.setMaximum(100)

        self.rounds = QSpinBox()
        self.rounds.setMaximum(50)

        self.win_points = QSpinBox()
        self.draw_points = QSpinBox()
        self.loss_points = QSpinBox()

        self.third_place = QCheckBox(
            "Activer le match pour la 3ème place"
        )

        layout.addWidget(QLabel("Nom du tournoi"))
        layout.addWidget(self.tournament_name)

        layout.addWidget(QLabel("Nombre de terrains"))
        layout.addWidget(self.terrains)

        layout.addWidget(QLabel("Nombre de rondes"))
        layout.addWidget(self.rounds)

        layout.addWidget(QLabel("Points victoire"))
        layout.addWidget(self.win_points)

        layout.addWidget(QLabel("Points nul"))
        layout.addWidget(self.draw_points)

        layout.addWidget(QLabel("Points défaite"))
        layout.addWidget(self.loss_points)

        layout.addWidget(self.third_place)

        save_button = QPushButton("💾 Enregistrer")

        save_button.clicked.connect(
            self.save_settings
        )

        layout.addWidget(save_button)

        layout.addStretch()

        self.load_settings()

    def load_settings(self):

        settings = db.get_settings()

        self.tournament_name.setText(settings[0])
        self.terrains.setValue(settings[1])
        self.rounds.setValue(settings[2])

        self.win_points.setValue(settings[3])
        self.draw_points.setValue(settings[4])
        self.loss_points.setValue(settings[5])

        self.third_place.setChecked(
            bool(settings[6])
        )

    def save_settings(self):

        db.save_settings(
            self.tournament_name.text(),
            self.terrains.value(),
            self.rounds.value(),
            self.win_points.value(),
            self.draw_points.value(),
            self.loss_points.value(),
            1 if self.third_place.isChecked() else 0
        )

        QMessageBox.information(
            self,
            "Succès",
            "Paramètres enregistrés"
        )