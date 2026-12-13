
class FrictionEngine:

    def __init__(self):
        self.interaction_data = []

    def track_interaction(
        self,
        mouse_velocity,
        hesitation_time,
        rage_clicks,
        click_errors
    ):

        data = {
            "mouse_velocity": mouse_velocity,
            "hesitation_time": hesitation_time,
            "rage_clicks": rage_clicks,
            "click_errors": click_errors
        }

        self.interaction_data.append(data)

        return data

    def calculate_cognitive_load(self, data):

        velocity_score = min(
            data["mouse_velocity"] / 120, 1
        ) * 20

        hesitation_score = min(
            data["hesitation_time"] / 20, 1
        ) * 25

        rage_score = min(
            data["rage_clicks"] / 6, 1
        ) * 35

        error_score = min(
            data["click_errors"] / 5, 1
        ) * 20

        total_score = (
            velocity_score +
            hesitation_score +
            rage_score +
            error_score
        )

        return round(total_score, 2)

if __name__ == "__main__":

    engine = FrictionEngine()

    data = engine.track_interaction(
        mouse_velocity=90,
        hesitation_time=15,
        rage_clicks=4,
        click_errors=3
    )

    score = engine.calculate_cognitive_load(data)

    print("========== AuraGen Friction Engine ==========")
    print("Interaction Data:", data)
    print("Cognitive Load Score:", score, "/ 100")

    if score < 30:
        print("Status: LOW COGNITIVE LOAD")
    elif score < 70:
        print("Status: MEDIUM COGNITIVE LOAD")
    else:
        print("Status: HIGH COGNITIVE LOAD")

    print("===============")