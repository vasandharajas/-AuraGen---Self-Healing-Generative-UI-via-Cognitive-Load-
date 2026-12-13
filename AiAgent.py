class AIAgent:
    def generate_ui(self, status):
        if status == "High Frustation":
            return{
                "type": "Conversational_wizard",
                "title": "Let's make this easier",
                "steps": [
                    {
                        "question": "What is your Full Name?",
                        "field": "full_name"
                    },
                    {
                        "question": "What is your annual income?",
                        "field": "annual_income"
                    },
                    {
                        "question": "What is your employment status?",
                        "field": "employment_status"
                    },
                    {
                        "question": "What is your monthly expenditure?",
                        "field": "monthly_expenditure"
                    }
                ]
            }
        return{
            "type": "standard_form",
            "title": "continue with your financial form",
            "steps": []

        }
    
if __name__ == "__main__":
    agent = AIAgent()
    # Test with High Frustation
    status = "High Frustation"
    result = agent.generate_ui(status)

    print("\n ---------AuraAgent-------")
    print("User Status:", status)
    print("\n generative ui configuration:")
    print(" UI type:", result["type"])
    print("Title:", result["title"])
    print("\n Wizard Steps:")

