class RankingEngine:

    @staticmethod
    def apply_result(
        score_a,
        score_b,
        win_points,
        draw_points,
        loss_points
    ):

        result = {
            "team_a": {
                "played": 1,
                "wins": 0,
                "draws": 0,
                "losses": 0,
                "points": 0,
                "diff": score_a - score_b
            },
            "team_b": {
                "played": 1,
                "wins": 0,
                "draws": 0,
                "losses": 0,
                "points": 0,
                "diff": score_b - score_a
            }
        }

        if score_a > score_b:

            result["team_a"]["wins"] = 1
            result["team_a"]["points"] = win_points

            result["team_b"]["losses"] = 1
            result["team_b"]["points"] = loss_points

        elif score_b > score_a:

            result["team_b"]["wins"] = 1
            result["team_b"]["points"] = win_points

            result["team_a"]["losses"] = 1
            result["team_a"]["points"] = loss_points

        else:

            result["team_a"]["draws"] = 1
            result["team_b"]["draws"] = 1

            result["team_a"]["points"] = draw_points
            result["team_b"]["points"] = draw_points

        return result

    @staticmethod
    def remove_result(
        score_a,
        score_b,
        win_points,
        draw_points,
        loss_points
    ):

        result = RankingEngine.apply_result(
            score_a,
            score_b,
            win_points,
            draw_points,
            loss_points
        )

        for team in result.values():

            team["played"] *= -1
            team["wins"] *= -1
            team["draws"] *= -1
            team["losses"] *= -1
            team["points"] *= -1
            team["diff"] *= -1

        return result

    @staticmethod
    def reapply_result(
        old_score_a,
        old_score_b,
        new_score_a,
        new_score_b,
        win_points,
        draw_points,
        loss_points
    ):

        remove = RankingEngine.remove_result(
            old_score_a,
            old_score_b,
            win_points,
            draw_points,
            loss_points
        )

        apply = RankingEngine.apply_result(
            new_score_a,
            new_score_b,
            win_points,
            draw_points,
            loss_points
        )

        return {
            "remove": remove,
            "apply": apply
        }