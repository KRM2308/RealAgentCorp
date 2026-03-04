
import os
import json
from datetime import datetime

class OutreachAutomator:
    def __init__(self):
        self.outreach_dir = os.path.join(os.path.dirname(__file__), "outreach")
        self.log_path = os.path.join(os.path.dirname(__file__), "..", "ops", "activity_log.json")
        self.template = """
Sujet : Question rapide pour {agency_name}

Bonjour {contact_name},

Je vous contacte car j'ai remarqué votre travail sur {specialty}. 
La gestion des rapports clients prend souvent trop de temps chez les agences de votre taille.

Nous avons lancé ReportPilot pour automatiser cela. 
Est-ce que vous seriez ouvert à une démo de 2 minutes pour voir comment gagner 4h/semaine ?

Cordialement,
L'automate de vente RealAgentCorp
"""

    def run_campaign(self, prospects):
        print(f"[*] Lancement de la campagne de prospection pour {len(prospects)} cibles...")
        for p in prospects:
            email_content = self.template.format(
                agency_name=p['agency'],
                contact_name=p['contact'],
                specialty=p['specialty']
            )
            filename = f"email_{p['agency'].replace(' ', '_').replace('/', '-').replace('\\', '-')}.txt"
            filepath = os.path.join(self.outreach_dir, filename)
            
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(email_content)
            
            self._log_activity(f"Email de prospection généré pour {p['agency']} ({p['contact']})")
        
        print(f"[OK] Campagne terminée. {len(prospects)} emails prêts dans {self.outreach_dir}")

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
    automator = OutreachAutomator()
    prospects_list = [
        {"agency": "WebDesign Paris", "contact": "Marc", "specialty": "le design UI/UX"},
        {"agency": "Sud Marketing", "contact": "Julie", "specialty": "le SEO local"},
        {"agency": "Alpha Tech", "contact": "Thomas", "specialty": "les apps mobiles"}
    ]
    automator.run_campaign(prospects_list)
