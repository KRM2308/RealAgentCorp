
import sys
import os

class LeadGenie:
    def __init__(self):
        self.leads = []
        self.dashboard_path = "dashboard.txt"

    def find_leads(self, niche, city):
        print(f"[*] Recherche de leads pour '{niche}' à {city}...")
        # Simulation d'extraction de données réelles (sera couplée à une API de recherche)
        leads_data = [
            {"name": "Digital Boost", "site": "digitalboost.fr", "focus": "SEO et Ads"},
            {"name": "Web Innov", "site": "webinnov.io", "focus": "Développement Web"},
            {"name": "Paris Tech Agency", "site": "paristech.com", "focus": "Mobile Apps"}
        ]
        self.leads = leads_data
        self.update_dashboard()
        return leads_data

    def generate_pitch(self, lead):
        pitch = f"""
Sujet : Partenariat potentiel avec {lead['name']}
Bonjour,
J'ai remarqué votre travail sur {lead['site']}, particulièrement votre focus sur {lead['focus']}.
Nous avons développé un outil qui pourrait automatiser votre prospection...
"""
        return pitch

    def update_dashboard(self):
        with open(self.dashboard_path, "w", encoding="utf-8") as f:
            f.write("=== LEADGENIE REAL-TIME DASHBOARD ===\n")
            f.write(f"Active Leads: {len(self.leads)}\n")
            f.write("--------------------------------------\n")
            for lead in self.leads:
                f.write(f"- {lead['name']} ({lead['site']})\n")

if __name__ == "__main__":
    genie = LeadGenie()
    if len(sys.argv) > 2:
        niche, city = sys.argv[1], sys.argv[2]
        leads = genie.find_leads(niche, city)
        print(f"[+] {len(leads)} leads trouvés et ajoutés au dashboard.")
        print("\nExemple de pitch généré :")
        print(genie.generate_pitch(leads[0]))
    else:
        print("Usage: python leadgenie.py 'NICHE' 'VILLE'")
