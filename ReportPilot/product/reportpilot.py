#!/usr/bin/env python3
"""
ReportPilot v1.0 - Generateur de rapports clients automatises
CEO: RealAgentCorp | Prix: 29EUR/mois
"""

import sys
import json
import os
from datetime import datetime, timedelta

class ReportPilot:
    def __init__(self):
        self.version = "1.0.0"
        self.company = "RealAgentCorp"
        self.log_path = os.path.join(os.path.dirname(__file__), "..", "ops", "activity_log.json")

    def generate_report(self, client_name, project_name, tasks_done, hours_spent, next_steps):
        """Genere un rapport client complet et professionnel"""
        now = datetime.now()
        week_start = (now - timedelta(days=now.weekday())).strftime("%d/%m/%Y")
        week_end = now.strftime("%d/%m/%Y")

        report = f"""
================================================================================
                    RAPPORT HEBDOMADAIRE CLIENT
================================================================================
Client       : {client_name}
Projet       : {project_name}
Periode      : {week_start} -> {week_end}
Genere le    : {now.strftime("%d/%m/%Y a %H:%M")}
--------------------------------------------------------------------------------

RESUME EXECUTIF
---------------
Ce rapport resume l'avancement du projet '{project_name}' pour la semaine en cours.
Un total de {hours_spent} heures ont ete consacrees a ce projet.

TRAVAUX REALISES CETTE SEMAINE
-------------------------------
"""
        for i, task in enumerate(tasks_done, 1):
            report += f"  {i}. {task}\n"

        report += f"""
METRIQUES
---------
  - Heures investies    : {hours_spent}h
  - Taux d'avancement   : En bonne progression
  - Qualite livraison   : Haute

PROCHAINES ETAPES (Semaine du {(now + timedelta(days=7)).strftime("%d/%m/%Y")})
------------------
"""
        for i, step in enumerate(next_steps, 1):
            report += f"  {i}. {step}\n"

        report += f"""
--------------------------------------------------------------------------------
Rapport genere par ReportPilot v{self.version} | {self.company}
Pour toute question: contact@reportpilot.io
================================================================================
"""
        return report

    def save_report(self, report, client_name):
        """Sauvegarde le rapport en fichier .txt"""
        filename = f"rapport_{client_name.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M')}.txt"
        filepath = os.path.join(os.path.dirname(__file__), "..", "ops", filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(report)
        self._log_activity(f"Rapport genere pour {client_name} -> {filename}")
        return filepath

    def _log_activity(self, message):
        """Enregistre toute activite dans le journal operationnel"""
        log = []
        if os.path.exists(self.log_path):
            with open(self.log_path, "r", encoding="utf-8") as f:
                try:
                    log = json.load(f)
                except:
                    log = []
        log.append({"timestamp": datetime.now().isoformat(), "event": message})
        with open(self.log_path, "w", encoding="utf-8") as f:
            json.dump(log, f, indent=2, ensure_ascii=False)

    def show_demo(self):
        """Mode demo pour les prospects"""
        print("\n[REPORTPILOT] Generation d'un rapport de demonstration...\n")
        report = self.generate_report(
            client_name="Agence Pixel & Co",
            project_name="Refonte Site E-commerce",
            tasks_done=[
                "Integration des nouvelles maquettes Figma",
                "Optimisation des performances (score Lighthouse: 94/100)",
                "Resolution de 12 bugs critiques identifies en recette",
                "Mise en place du systeme de paiement Stripe"
            ],
            hours_spent=24,
            next_steps=[
                "Deploiement en pre-production",
                "Tests utilisateurs avec 5 beta-testeurs clients",
                "Migration des donnees de l'ancien site",
                "Formation de l'equipe client sur le CMS"
            ]
        )
        print(report)
        path = self.save_report(report, "Demo_Client")
        print(f"[OK] Rapport sauvegarde: {path}")
        return report


def interactive_mode():
    """Mode interactif pour les utilisateurs"""
    pilot = ReportPilot()
    print("=" * 50)
    print("  ReportPilot v1.0 - Votre assistant rapports")
    print("=" * 50)
    print()

    client = input("Nom du client: ")
    project = input("Nom du projet: ")
    hours = input("Heures passees cette semaine: ")

    print("\nEntrez les taches effectuees (ligne vide pour terminer):")
    tasks = []
    while True:
        t = input(f"  Tache {len(tasks)+1}: ")
        if not t:
            break
        tasks.append(t)

    print("\nProchaines etapes (ligne vide pour terminer):")
    next_steps = []
    while True:
        s = input(f"  Etape {len(next_steps)+1}: ")
        if not s:
            break
        next_steps.append(s)

    pilot_obj = ReportPilot()
    report = pilot_obj.generate_report(client, project, tasks, hours, next_steps)
    print(report)
    path = pilot_obj.save_report(report, client)
    print(f"\n[OK] Rapport sauvegarde dans: {path}")


if __name__ == "__main__":
    pilot = ReportPilot()
    if "--demo" in sys.argv:
        pilot.show_demo()
    elif "--interactive" in sys.argv or "-i" in sys.argv:
        interactive_mode()
    else:
        print("ReportPilot v1.0 | Utilisez --demo pour voir une demonstration ou -i pour le mode interactif")
