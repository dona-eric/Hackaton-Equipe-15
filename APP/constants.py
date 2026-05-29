# APP/constants.py

CAMEO = {
    "1":("📢","Annonce officielle","Le gouvernement ou une organisation a fait une annonce."),
    "2":("🕊️","Appel au dialogue","Des acteurs appellent à la discussion ou à la paix."),
    "3":("🤝","Accord signé","Un accord ou un partenariat a été conclu."),
    "4":("🗣️","Réunion officielle","Des responsables se sont rencontrés."),
    "5":("✅","Accord finalisé","Un accord important a été signé."),
    "6":("🎁","Aide annoncée","Une aide matérielle ou financière a été annoncée."),
    "7":("🏥","Aide humanitaire","Une aide humanitaire a été mobilisée."),
    "8":("⚖️","Action judiciaire","Une décision ou action judiciaire a eu lieu."),
    "9":("🔍","Enquête ouverte","Une enquête a été lancée."),
    "10":("📣","Revendication","Un groupe exprime une demande."),
    "11":("🗳️","Désaccord politique","Un désaccord entre acteurs politiques."),
    "12":("🚫","Rejet","Une proposition a été refusée."),
    "13":("⚠️","Avertissement","Un avertissement a été émis."),
    "14":("✊","Manifestation","Une manifestation a eu lieu."),
    "15":("📵","Pression politique","Une pression est signalée."),
    "16":("🪖","Opération militaire","Une opération militaire a été menée."),
    "17":("🔒","Arrestation","Une arrestation a eu lieu."),
    "18":("💥","Incident violent","Un incident violent a été signalé."),
    "19":("⚔️","Affrontement","Des affrontements ont eu lieu."),
    "20":("🚨","Violence grave","Un acte de violence grave a été signalé."),
}

THEMES = {
    "EDUCATION":"Éducation","HEALTH":"Santé",
    "WB_840_JUSTICE":"Justice","ECONOMY":"Économie",
    "EPU_ECONOMY":"Économie","TOURISM":"Tourisme",
    "AGRICULTURE":"Agriculture","ENVIRONMENT":"Environnement",
    "GENERAL_GOVERNMENT":"Gouvernement","LEADER":"Politique",
    "MILITARY":"Armée","ARMEDCONFLICT":"Conflit armé",
    "TERROR":"Terrorisme","KILL":"Violence",
    "CRISISLEX_C07_SAFETY":"Sécurité",
    "CRISISLEX_CRISISLEXREC":"Crise","MEDIA_MSM":"Médias",
    "ELECTION":"Élections","CORRUPTION":"Corruption",
    "HUMAN_RIGHTS":"Droits humains",
    "EPU_POLICY_GOVERNMENT":"Politique publique",
    "INFRASTRUCTURE":"Infrastructures",
}

PAYS_FLAGS = {
    "Nigeria":("🇳🇬","Nigeria"),
    "Bénin":("🇧🇯","Bénin"),
    "France":("🇫🇷","France"),
    "UK":("🇬🇧","Royaume-Uni"),
    "Reuters":("📡","Reuters"),
    "Al Jazeera":("📺","Al Jazeera"),
    "USA":("🇺🇸","États-Unis"),
    "Afrique":("🌍","Afrique"),
    "Autre":("🌐","International"),
}

ZONES_DEF = {
    "Alibori":    {"lat":11.50,"lon":2.80,"desc":"Nord-est"},
    "Atakora":    {"lat":10.50,"lon":1.40,"desc":"Nord-ouest"},
    "Borgou":     {"lat": 9.80,"lon":2.70,"desc":"Centre-nord · Parakou"},
    "Donga":      {"lat": 9.50,"lon":1.70,"desc":"Centre-ouest"},
    "Collines":   {"lat": 8.50,"lon":2.30,"desc":"Centre"},
    "Plateau":    {"lat": 7.80,"lon":2.60,"desc":"Est"},
    "Zou":        {"lat": 7.30,"lon":2.00,"desc":"Sud-centre · Abomey"},
    "Couffo":     {"lat": 7.10,"lon":1.70,"desc":"Sud-ouest"},
    "Ouémé":      {"lat": 6.80,"lon":2.50,"desc":"Sud-est · Porto-Novo"},
    "Mono":       {"lat": 6.80,"lon":1.60,"desc":"Sud"},
    "Atlantique": {"lat": 6.50,"lon":2.20,"desc":"Sud · Côte"},
    "Littoral":   {"lat": 6.35,"lon":2.43,"desc":"Cotonou"},
}
