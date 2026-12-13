class CognitiveAnalyzer:
    def analyze(self, score):
        if score < 30:
            return "Normal"

        elif score < 60:
            return "Moderate Friction"

        else:
            return "High Friction"

    def recommend_action(self, status):
        if status == "Normal":
            return "continue with standard form"

        elif status == "Moderate Friction":
            return "Display helpful instructions"

        else:
            return "Activate simplified conversational UI"

if __name__ == "__main__":
    analyzer = CognitiveAnalyzer()
    score = 72.5
    status = analyzer.analyze(score)
    action = analyzer.recommend_action(status)

    print("\n ----Aurogen Cognitive Analyzer-----")
    print("Cognitive Load Score:", score)
    print("Friction Status:", status)
    print("Recommended Action:", action)
    print("------------")