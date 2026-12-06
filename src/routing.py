# src/routing.py

ROUTING_RULES = {
    "Réseau": "Équipe Réseau",
    "Compte & Accès": "Support Sécurité/Comptes",
    "Matériel": "Support Matériel",
    "Messagerie": "Équipe Messagerie",
    "Logiciel": "Support Applicatif"
}


def route_ticket(category):
    return ROUTING_RULES.get(category)
