import ipywidgets as widgets
from IPython.display import display

class UIGenerator:
    def render(self, ui_confg):
        print(ui_confg["title"])
        if ui_confg["type"] == "conversational_wizard":
            for index, step in enumerate(
                ui_confg["steps"]
            ):
                print(
                    f"\nstep {index + 1}:"
                    f"{step["question"]}"
                )

                answer = widgets.Text(
                    placeholder="Enter your answer...." 
                )
                display(answer)

        else:
            print("Standard Financial form Activated.")

if __name__ == "__main__":

    ui_config = {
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

    generator = UIGenerator()
    generator.render(ui_config)
            
