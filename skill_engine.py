import os


class SkillEngine:
    def __init__(self, skills_path="skills"):
        self.skills_path = skills_path
        self.skills = {}
        self.skill_functions = {}

        self.load_skills()
        self.register_functions()

    # ------------------------
    # Load SKILL.md files
    # ------------------------
    def load_skills(self):
        if not os.path.exists(self.skills_path):
            print("⚠️ Skills folder not found")
            return

        for skill_name in os.listdir(self.skills_path):
            skill_dir = os.path.join(self.skills_path, skill_name)
            skill_file = os.path.join(skill_dir, "SKILL.md")

            if os.path.isdir(skill_dir) and os.path.exists(skill_file):
                with open(skill_file, "r", encoding="utf-8") as f:
                    self.skills[skill_name] = f.read()

        print(f"✅ Loaded Skills: {list(self.skills.keys())}")

    # ------------------------
    # Register executable logic
    # ------------------------
    def register_functions(self):

        def regime_detection(data):
            # simple logic (can upgrade later)
            return {"regime": "TRENDING", "confidence": 0.85}

        def risk_evaluation(data):
            return {
                "approved": True,
                "max_dd": 0.15,
                "sharpe": 1.6
            }

        def backtesting(data):
            return {
                "cagr": 18,
                "drawdown": 12,
                "sharpe": 1.7
            }

        # Register functions
        self.skill_functions = {
            "regime_detection": regime_detection,
            "risk_evaluation": risk_evaluation,
            "backtesting": backtesting
        }

    # ------------------------
    # Execute skill
    # ------------------------
    def execute(self, skill_name, data=None):
        func = self.skill_functions.get(skill_name)

        if func:
            print(f"⚡ Executing skill: {skill_name}")
            return func(data)

        print(f"❌ Skill not executable: {skill_name}")
        return None