
import json
import os
from datetime import datetime

def show_ceo_dashboard():
    log_path = os.path.join(os.path.dirname(__file__), "activity_log.json")
    print("=" * 60)
    print("      REALAGENTCORP - CEO OPERATIONAL DASHBOARD")
    print("=" * 60)
    
    if not os.path.exists(log_path):
        print("[!] Aucune donnée opérationnelle disponible.")
        print("Veuillez lancer une démo ou utiliser le produit d'abord.")
        return

    with open(log_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    # Lecture CRM
    crm_path = os.path.join(os.path.dirname(__file__), "..", "sales", "crm", "crm_data.json")
    leads_count = 0
    if os.path.exists(crm_path):
        with open(crm_path, "r") as f:
            crm_data = json.load(f)
            leads_count = len(crm_data.get("leads", []))

    print(f"Statut : OPÉRATIONNEL (MULTI-PRODUITS)")
    print(f"Produits Actifs : 1. ReportPilot | 2. CostGuard AI")
    print(f"Total des événements : {len(data)}")
    print("-" * 60)
    print("DERNIERS ÉVÉNEMENTS RÉELS :")
    
    for event in data[-10:]:
        ts = datetime.fromisoformat(event['timestamp']).strftime("%d/%m %H:%M")
        print(f"[{ts}] {event['event']}")
    
    print("-" * 60)
    print("KPIs de l'Entreprise :")
    print(f"- Chiffre d'Affaires : 0€ (Phase de Closing)")
    print(f"- Leads CHAUDS (CRM) : {leads_count}")
    print(f"- Campagnes Actives : 2")
    print(f"- Alertes Actives : {1 if os.path.exists('../../CostGuardAI/ops/ALERT_BUDGET.txt') else 0}")
    print("=" * 60)

if __name__ == "__main__":
    show_ceo_dashboard()
