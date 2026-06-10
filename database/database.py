import sqlite3
from pathlib import Path

DB_PATH = Path("data/tournoi.db")


class Database:

    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self.create_tables()

    def create_tables(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS teams (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                team_name TEXT NOT NULL,
                player1 TEXT NOT NULL,
                player2 TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                id INTEGER PRIMARY KEY,
                tournament_name TEXT,
                terrains INTEGER,
                rounds INTEGER,
                win_points INTEGER,
                draw_points INTEGER,
                loss_points INTEGER,
                third_place_match INTEGER
            )
        """)

        cursor.execute("""
            INSERT OR IGNORE INTO settings (
                id,
                tournament_name,
                terrains,
                rounds,
                win_points,
                draw_points,
                loss_points,
                third_place_match
            )
            VALUES (
                1,
                'Tournoi de pétanque',
                5,
                3,
                3,
                1,
                0,
                1
            )
        """)

        self.conn.commit()

    # ======================
    # EQUIPES
    # ======================

    def add_team(self, team_name, player1, player2):

        cursor = self.conn.cursor()

        cursor.execute("""
            INSERT INTO teams(team_name, player1, player2)
            VALUES (?, ?, ?)
        """, (team_name, player1, player2))

        self.conn.commit()

    def get_teams(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT id, team_name, player1, player2
            FROM teams
            ORDER BY id
        """)

        return cursor.fetchall()

    # ======================
    # SETTINGS
    # ======================

    def get_settings(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                tournament_name,
                terrains,
                rounds,
                win_points,
                draw_points,
                loss_points,
                third_place_match
            FROM settings
            WHERE id = 1
        """)

        return cursor.fetchone()

    def save_settings(
        self,
        tournament_name,
        terrains,
        rounds,
        win_points,
        draw_points,
        loss_points,
        third_place_match
    ):

        cursor = self.conn.cursor()

        cursor.execute("""
            UPDATE settings
            SET
                tournament_name = ?,
                terrains = ?,
                rounds = ?,
                win_points = ?,
                draw_points = ?,
                loss_points = ?,
                third_place_match = ?
            WHERE id = 1
        """, (
            tournament_name,
            terrains,
            rounds,
            win_points,
            draw_points,
            loss_points,
            third_place_match
        ))

        self.conn.commit()


db = Database()