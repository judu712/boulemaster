import random


def generate_rounds(teams, rounds_count, terrains_count):
    """
    teams = liste des équipes SQLite

    retourne :

    [
        [
            ("Toucan", "Piment"),
            ("Jungle", "Panda")
        ],
        [
            ...
        ]
    ]
    """

    if len(teams) < 2:
        return []

    team_names = [team[1] for team in teams]

    matches_played = set()

    rounds = []

    for _ in range(rounds_count):

        available = team_names.copy()

        random.shuffle(available)

        current_round = []

        while len(available) >= 2 and len(current_round) < terrains_count:

            team_a = available.pop(0)

            opponent_found = False

            for team_b in available:

                match_key = tuple(sorted([team_a, team_b]))

                if match_key not in matches_played:

                    current_round.append(
                        (team_a, team_b)
                    )

                    matches_played.add(match_key)

                    available.remove(team_b)

                    opponent_found = True

                    break

            if not opponent_found and available:

                team_b = available.pop(0)

                current_round.append(
                    (team_a, team_b)
                )

        rounds.append(current_round)

    return rounds