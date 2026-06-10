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

        self.setFixedSize(280, 320)

        layout = QVBoxLayout(self)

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

        layout.addWidget(self.terrain_label)

        layout.addStretch()

        layout.addWidget(self.team_a)
        layout.addWidget(self.score_a)

        layout.addWidget(self.vs_label)

        layout.addWidget(self.score_b)
        layout.addWidget(self.team_b)

        layout.addStretch()

        layout.addWidget(self.validate_button)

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

            self.cards[index].team_a.setText(team_a)
            self.cards[index].team_b.setText(team_b)

            self.cards[index].score_a.setValue(0)
            self.cards[index].score_b.setValue(0)

    def validate_match(self, card):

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

        QMessageBox.information(
            self,
            "Résultat enregistré",
            f"{team_a} {score_a} - {score_b} {team_b}"
        )

        card.validate_button.setEnabled(False)

        card.validate_button.setText(
            "Validé ✓"
        )