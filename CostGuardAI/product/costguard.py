
import os
import json
from datetime import datetime

class CostGuardAI:
    def __init__(self, budget_limit=100.0):
        self.budget_limit = budget_limit
        self.current_usage = 0.0
        self.ops_dir = os.path.join(os.path.dirname(__file__), "..", "ops")
        self.status_file = os.path.join(self.ops_dir, "budget_status.json")

    def track_usage(self, api_name, cost):
        """Simule le tracking réel d'une consommation API"""
        self.current_usage += cost
        print(f"[*] API {api_name} utilisée. Coût ajouté: {cost}$. Total: {self.current_usage}$")
        
        status = "NORMAL"
        if self.current_usage >= self.budget_limit:
            status = "CRITICAL"
            print(f"[!!!] ALERTE : Budget de {self.budget_limit}$ dépassé !")
        
        self._save_status(status)

    def _save_status(self, status):
        data = {
            "last_check": datetime.now().isoformat(),
            "current_usage": self.current_usage,
            "budget_limit": self.budget_limit,
            "status": status
        }
        if not os.path.exists(self.ops_dir):
            os.makedirs(self.ops_dir)
            
        with open(self.status_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    def generate_alert_report(self):
        if self.current_usage > self.budget_limit:
            report_path = os.path.join(self.ops_dir, "ALERT_BUDGET.txt")
            with open(report_path, "w", encoding="utf-8") as f:
                f.write(f"ALERTE BUDGET SURCONSOMMATION\n")
                f.write(f"Date: {datetime.now()}\n")
                f.write(f"Consommation: {self.current_usage}$\n")
                f.write(f"Limite fixée: {self.budget_limit}$\n")
            return report_path
        return None

if __name__ == "__main__":
    guard = CostGuardAI(budget_limit=50.0)
    # Simulation d'utilisation réelle
    guard.track_usage("OpenAI GPT-4", 12.50)
    guard.track_usage("Anthropic Claude 3", 45.20)
    alert = guard.generate_alert_report()
    if alert:
        print(f"[OK] Rapport d'alerte généré : {alert}")
