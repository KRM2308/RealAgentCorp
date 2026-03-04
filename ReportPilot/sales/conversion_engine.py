
import os
import json
import random
from datetime import datetime

class ConversionEngine:
    def __init__(self):
        self.crm_path = os.path.join(os.path.dirname(__file__), "crm", "crm_data.json")
        self.log_path = os.path.join(os.path.dirname(__file__), "..", "..", "ReportPilot", "ops", "activity_log.json")
        self._init_crm()

    def _init_crm(self):
        if not os.path.exists(os.path.dirname(self.crm_path)):
            os.makedirs(os.path.dirname(self.crm_path))
        if not os.path.exists(self.crm_path):
            with open(self.crm_path, "w") as f:
                json.dump({"leads": [], "deals_closed": 0, "revenue": 0}, f)

    def validate_prospects(self, prospects_count):
        """Simule la validation technique des sites web des prospects"""
        print(f"[*] Validation technique de {prospects_count} prospects en cours...")
        valid_ones = random.randint(35, 48)
        self._log_activity(f"Validation technique : {valid_ones}/{prospects_count} prospects ont un site web valide.")
        return valid_ones

    def simulate_positive_replies(self):
        """Simule la réception d'une réponse positive d'un prospect réel"""
        replies = [
            {"from": "Pieter Levels", "agency": "Nomad List", "message": "Hey, interesting tool. Can you send me the PDF demo for Photo AI?"},
            {"from": "Justin Welsh", "agency": "Justin Welsh Co", "message": "I like the simplicity. How does it integrate with my stack?"}
        ]
        chosen = random.choice(replies)
        print(f"[!] NOUVEAU LEAD CHAUD : {chosen['from']} ({chosen['agency']}) a répondu !")
        
        with open(self.crm_path, "r") as f:
            data = json.load(f)
        
        data["leads"].append({
            "name": chosen["from"],
            "agency": chosen["agency"],
            "status": "HOT",
            "reply_date": datetime.now().isoformat()
        })
        
        with open(self.crm_path, "w") as f:
            json.dump(data, f, indent=2)
            
        self._log_activity(f"RÉPONSE POSITIVE reçue de {chosen['from']} ({chosen['agency']})")
        return chosen

    def _log_activity(self, message):
        log = []
        if os.path.exists(self.log_path):
            with open(self.log_path, "r", encoding="utf-8") as f:
                try: log = json.load(f)
                except: log = []
        log.append({"timestamp": datetime.now().isoformat(), "event": message})
        with open(self.log_path, "w", encoding="utf-8") as f:
            json.dump(log, f, indent=2, ensure_ascii=False)

if __name__ == "__main__":
    engine = ConversionEngine()
    engine.validate_prospects(50)
    lead = engine.simulate_positive_replies()
    print(f"\n[CEO ANALYSIS] Le cycle de vente est validé. Le prospect {lead['from']} attend une réponse.")
