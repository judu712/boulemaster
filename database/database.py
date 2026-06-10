import sqlite3
from pathlib import Path

DB_PATH = Path("data/tournoi.db")


class Database:

    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)

        self.create_tables()
        self.create_ranking_table()
        self.sync_rankings()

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
    # CLASSEMENT
    # ======================

    def create_ranking_table(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS rankings (
                team_name TEXT PRIMARY KEY,
                played INTEGER DEFAULT 0,
                wins INTEGER DEFAULT 0,
                draws INTEGER DEFAULT 0,
                losses INTEGER DEFAULT 0,
                points INTEGER DEFAULT 0,
                score_diff INTEGER DEFAULT 0
            )
        """)

        self.conn.commit()

    def sync_rankings(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT team_name
            FROM teams
        """)

        teams = cursor.fetchall()

        for team in teams:

            cursor.execute("""
                INSERT OR IGNORE INTO rankings(
                    team_name
                )
                VALUES (?)
            """, (team[0],))

        self.conn.commit()

    def update_ranking(
        self,
        team_a,
        team_b,
        score_a,
        score_b
    ):

        cursor = self.conn.cursor()

        settings = self.get_settings()

        win_points = settings[3]
        draw_points = settings[4]
        loss_points = settings[5]

        diff_a = score_a - score_b
        diff_b = score_b - score_a

        cursor.execute("""
            UPDATE rankings
            SET played = played + 1
            WHERE team_name = ?
        """, (team_a,))

        cursor.execute("""
            UPDATE rankings
            SET played = played + 1
            WHERE team_name = ?
        """, (team_b,))

        cursor.execute("""
            UPDATE rankings
            SET score_diff = score_diff + ?
            WHERE team_name = ?
        """, (diff_a, team_a))

        cursor.execute("""
            UPDATE rankings
            SET score_diff = score_diff + ?
            WHERE team_name = ?
        """, (diff_b, team_b))

        if score_a > score_b:

            cursor.execute("""
                UPDATE rankings
                SET
                    wins = wins + 1,
                    points = points + ?
                WHERE team_name = ?
            """, (
                win_points,
                team_a
            ))

            cursor.execute("""
                UPDATE rankings
                SET
                    losses = losses + 1,
                    points = points + ?
                WHERE team_name = ?
            """, (
                loss_points,
                team_b
            ))

        elif score_b > score_a:

            cursor.execute("""
                UPDATE rankings
                SET
                    wins = wins + 1,
                    points = points + ?
                WHERE team_name = ?
            """, (
                win_points,
                team_b
            ))

            cursor.execute("""
                UPDATE rankings
                SET
                    losses = losses + 1,
                    points = points + ?
                WHERE team_name = ?
            """, (
                loss_points,
                team_a
            ))

        else:

            cursor.execute("""
                UPDATE rankings
                SET
                    draws = draws + 1,
                    points = points + ?
                WHERE team_name = ?
            """, (
                draw_points,
                team_a
            ))

            cursor.execute("""
                UPDATE rankings
                SET
                    draws = draws + 1,
                    points = points + ?
                WHERE team_name = ?
            """, (
                draw_points,
                team_b
            ))

        self.conn.commit()

    def remove_ranking(
        self,
        team_a,
        team_b,
        score_a,
        score_b
    ):

        cursor = self.conn.cursor()

        settings = self.get_settings()

        win_points = settings[3]
        draw_points = settings[4]
        loss_points = settings[5]

        diff_a = score_a - score_b
        diff_b = score_b - score_a

        cursor.execute("""
            UPDATE rankings
            SET played = played - 1
            WHERE team_name = ?
        """, (team_a,))

        cursor.execute("""
            UPDATE rankings
            SET played = played - 1
            WHERE team_name = ?
        """, (team_b,))

        cursor.execute("""
            UPDATE rankings
            SET score_diff = score_diff - ?
            WHERE team_name = ?
        """, (diff_a, team_a))

        cursor.execute("""
            UPDATE rankings
            SET score_diff = score_diff - ?
            WHERE team_name = ?
        """, (diff_b, team_b))

        if score_a > score_b:

            cursor.execute("""
                UPDATE rankings
                SET
                    wins = wins - 1,
                    points = points - ?
                WHERE team_name = ?
            """, (
                win_points,
                team_a
            ))

            cursor.execute("""
                UPDATE rankings
                SET
                    losses = losses - 1,
                    points = points - ?
                WHERE team_name = ?
            """, (
                loss_points,
                team_b
            ))

        elif score_b > score_a:

            cursor.execute("""
                UPDATE rankings
                SET
                    wins = wins - 1,
                    points = points - ?
                WHERE team_name = ?
            """, (
                win_points,
                team_b
            ))

            cursor.execute("""
                UPDATE rankings
                SET
                    losses = losses - 1,
                    points = points - ?
                WHERE team_name = ?
            """, (
                loss_points,
                team_a
            ))

        else:

            cursor.execute("""
                UPDATE rankings
                SET
                    draws = draws - 1,
                    points = points - ?
                WHERE team_name = ?
            """, (
                draw_points,
                team_a
            ))

            cursor.execute("""
                UPDATE rankings
                SET
                    draws = draws - 1,
                    points = points - ?
                WHERE team_name = ?
            """, (
                draw_points,
                team_b
            ))

        self.conn.commit()

    # ======================
    # EQUIPES
    # ======================

    def add_team(self, team_name, player1, player2):

        cursor = self.conn.cursor()

        cursor.execute("""
            INSERT INTO teams(
                team_name,
                player1,
                player2
            )
            VALUES (?, ?, ?)
        """, (
            team_name,
            player1,
            player2
        ))

        cursor.execute("""
            INSERT OR IGNORE INTO rankings(
                team_name
            )
            VALUES (?)
        """, (team_name,))

        self.conn.commit()

    def get_teams(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                id,
                team_name,
                player1,
                player2
            FROM teams
            ORDER BY id
        """)

        return cursor.fetchall()

    def get_rankings(self):

        cursor = self.conn.cursor()

        cursor.execute("""
            SELECT
                team_name,
                played,
                wins,
                draws,
                losses,
                points,
                score_diff
            FROM rankings
            ORDER BY
                points DESC,
                score_diff DESC,
                team_name ASC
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