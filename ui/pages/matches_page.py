from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QHBoxLayout,
    QFrame,
    QSpinBox,
    QMessageBox
)

from PySide6.QtCore import Qt

from database.database import db
from engine.match_generator import generate_rounds


class MatchCard(QFrame):

    def __init__(self, terrain):

        super().__init__()

        self.setFixedSize(300, 380)

        self.validated = False

        self.score_saved_a = 0
        self.score_saved_b = 0

        layout = QVBoxLayout(self)

        self.status_label = QLabel(
            "🟡 En attente"
        )

        self.status_label.setAlignment(
            Qt.AlignCenter
        )

        self.terrain_label = QLabel(
            f"🏟 Terrain {terrain}"
        )

        self.terrain_label.setAlignment(
            Qt.AlignCenter
        )

        self.team_a = QLabel("Équipe A")
        self.team_a.setAlignment(Qt.AlignCenter)

        self.score_a = QSpinBox()
        self.score_a.setMaximum(99)

        self.vs_label = QLabel("VS")
        self.vs_label.setAlignment(Qt.AlignCenter)

        self.score_b = QSpinBox()
        self.score_b.setMaximum(99)

        self.team_b = QLabel("Équipe B")
        self.team_b.setAlignment(Qt.AlignCenter)

        self.validate_button = QPushButton(
            "Valider"
        )

        self.edit_button = QPushButton(
            "Modifier"
        )

        self.edit_button.setEnabled(False)

        layout.addWidget(self.status_label)
        layout.addWidget(self.terrain_label)

        layout.addStretch()

        layout.addWidget(self.team_a)
        layout.addWidget(self.score_a)

        layout.addWidget(self.vs_label)

        layout.addWidget(self.score_b)
        layout.addWidget(self.team_b)

        layout.addStretch()

        layout.addWidget(self.validate_button)
        layout.addWidget(self.edit_button)

        self.setStyleSheet("""
            QFrame{
                background:#102B63;
                border:2px solid #D4AF37;
                border-radius:15px;
            }

            QLabel{
                color:white;
                font-size:18px;
            }

            QPushButton{
                background:#D4AF37;
                color:black;
                font-weight:bold;
                border-radius:8px;
                padding:8px;
            }

            QSpinBox{
                background:white;
                color:black;
                font-size:18px;
                min-height:35px;
            }
        """)


class MatchesPage(QWidget):

    def __init__(self):
        super().__init__()

        self.cards = []

        main_layout = QVBoxLayout(self)

        title = QLabel("📋 Matchs de poule")

        title.setStyleSheet("""
            font-size:28px;
            font-weight:bold;
            color:white;
        """)

        main_layout.addWidget(title)

        self.generate_button = QPushButton(
            "🎲 Générer les matchs"
        )

        self.generate_button.clicked.connect(
            self.generate_matches
        )

        main_layout.addWidget(
            self.generate_button
        )

        self.cards_layout = QHBoxLayout()

        settings = db.get_settings()

        terrains = settings[1]

        for terrain in range(1, terrains + 1):

            card = MatchCard(terrain)

            card.validate_button.clicked.connect(
                lambda checked=False, c=card:
                self.validate_match(c)
            )

            card.edit_button.clicked.connect(
                lambda checked=False, c=card:
                self.edit_match(c)
            )

            self.cards.append(card)

            self.cards_layout.addWidget(card)

        main_layout.addLayout(
            self.cards_layout
        )

        main_layout.addStretch()

    def generate_matches(self):

        teams = db.get_teams()

        settings = db.get_settings()

        terrains = settings[1]
        rounds_count = settings[2]

        rounds = generate_rounds(
            teams,
            rounds_count,
            terrains
        )

        if not rounds:
            return

        first_round = rounds[0]

        for index, match in enumerate(first_round):

            if index >= len(self.cards):
                break

            team_a, team_b = match

            card = self.cards[index]

            card.team_a.setText(team_a)
            card.team_b.setText(team_b)

            card.score_a.setValue(0)
            card.score_b.setValue(0)

            card.score_saved_a = 0
            card.score_saved_b = 0

            card.status_label.setText(
                "🟡 En attente"
            )

            card.validated = False

            card.validate_button.setEnabled(True)

            card.validate_button.setText(
                "Valider"
            )

            card.edit_button.setEnabled(False)

    def validate_match(self, card):

        if card.validated:
            return

        team_a = card.team_a.text()
        team_b = card.team_b.text()

        if (
            team_a == "Équipe A"
            or team_b == "Équipe B"
        ):
            return

        score_a = card.score_a.value()
        score_b = card.score_b.value()

        db.update_ranking(
            team_a,
            team_b,
            score_a,
            score_b
        )

        card.score_saved_a = score_a
        card.score_saved_b = score_b

        card.validated = True

        card.status_label.setText(
            "🟢 Validé"
        )

        card.validate_button.setEnabled(False)

        card.edit_button.setEnabled(True)

        QMessageBox.information(
            self,
            "Résultat enregistré",
            f"{team_a} {score_a} - {score_b} {team_b}"
        )

    def edit_match(self, card):

        db.remove_ranking(
            card.team_a.text(),
            card.team_b.text(),
            card.score_saved_a,
            card.score_saved_b
        )

        card.validated = False

        card.status_label.setText(
            "🔵 Modification"
        )

        card.validate_button.setEnabled(True)

        card.edit_button.setEnabled(False)

        QMessageBox.information(
            self,
            "Modification",
            "Vous pouvez corriger le score puis revalider."
        )