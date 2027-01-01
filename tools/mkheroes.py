# -*- coding: utf-8 -*-
"""Génère tools/heroes/<slug>.json à partir de définitions compactes (min niveau1, max, n)."""
import json, math, os
OUT = os.path.join(os.path.dirname(__file__), "heroes")
def tr1(x): return math.floor(x * 10 + 1e-7) / 10
def row(en, fr, l1, mx, n):
    r = {"label": {"en": en, "fr": fr}, "max": mx, "n": n}
    if abs(tr1(mx / n) - l1) > 0.05 and abs(round(mx / n, 1) - l1) > 0.05 or (tr1(mx / n) != l1):
        if tr1(mx / n) != l1: r["min"] = l1
    return r
def const(en, fr, v): return {"label": {"en": en, "fr": fr}, "const": v}
def T(num, en, fr, icon, rounds, den, dfr, rows, eff_en, eff_fr, skills):
    return {"number": num, "name": {"en": en, "fr": fr}, "icon": "icons/titles/" + icon + ".webp", "rounds": rounds,
            "desc": {"en": den, "fr": dfr}, "table": rows,
            "effect15": {"en": eff_en, "fr": eff_fr} if eff_en else None, "skills": skills}
def S(en, fr, icon, rounds, tag, den, dfr, rows):
    return {"name": {"en": en, "fr": fr}, "icon": "icons/skills/" + icon + ".webp", "tag": tag, "rounds": rounds,
            "desc": {"en": den, "fr": dfr}, "table": rows}
def stats(m, f, s):
    return [{"key": k, "icon": "icons/stats/" + i + ".png", "value": v[0], "base": v[1], "per_level": v[2]}
            for k, i, v in (("might", "power", m), ("focus", "focus", f), ("speed", "speed", s))]
def save(slug, ab, st, titles):
    json.dump({"slug": slug, "ability": {"en": ab, "icon": None}, "stats": st, "titles": titles},
              open(os.path.join(OUT, slug + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# Blocs communs (White Council, etc.)
def white_council():
    return T(3, "White Council", "Conseil Blanc", "healing-crosses", None,
        "[All Allied Units] First 3 instance(s) of damage received -**1.2 → 19**% (effect modified by Focus stat)",
        "[Toutes les unités alliées] Les 3 premières instances de dégâts reçus -**1,2 → 19**% (effet modifié par la Concentration)",
        [row("Damage received reduction, %", "Réduction des dégâts reçus, %", 1.2, 19, 15)],
        ["Damage reduction effect triggers an additional time"], ["L'effet de réduction des dégâts se déclenche une fois de plus"],
        [S("High Alert", "Haute alerte", "crossed-swords", None, None, "[Allied Units] Focus, Burn and Poison Damage received -**7.1 → 50**%",
           "[Unités alliées] Dégâts de Concentration, de brûlure et de poison reçus -**7,1 → 50**%", [row("Damage received reduction, %", "Réduction des dégâts reçus, %", 7.1, 50, 7)]),
         S("Champion of the Light", "Champion de la Lumière", "smashing-blow", None, None, "[All Allies] Damage against Orcs, Uruk-hai Units and Trolls +**4 → 28**%",
           "[Tous les alliés] Dégâts contre les Orques, les Uruk-hai et les Trolls +**4 → 28**%", [row("Damage bonus, %", "Bonus de dégâts, %", 4, 28, 7)])])

# ---------------- Gil-galad
save("gil-galad", "Leader", stats((188.1, 95, 1.9), (190.98, 92, 2.02), (127.92, 75, 1.08)), [
 T(1, "Icicle", "Glaçon", "elven-blade", "3, 6, 9",
   "[Against 2 Enemy Unit(s)] Deals **10 → 150**% Physical Damage once and inflicts Stun for 1 round(s)",
   "[Contre 2 unités ennemies] Inflige **10 → 150**% de dégâts physiques une fois et étourdit pendant 1 round",
   [row("Physical Damage, %", "Dégâts physiques, %", 10, 150, 15)], ["Might +15"], ["Puissance +15"],
   [S("Precise Blow", "Coup précis", "crossed-swords", "2, 4, 6, 8, 10", "Might", "[Against 1 Enemy Unit(s)] Deals **40 → 280**% Physical Damage once. This damage carries the Pursuit effect",
      "[Contre 1 unité ennemie] Inflige **40 → 280**% de dégâts physiques une fois. Ces dégâts portent l'effet de poursuite", [row("Physical Damage, %", "Dégâts physiques, %", 40, 280, 7)]),
    S("Dazzle", "Éblouissement", "dizzy", "4, 8", None, "[Against Enemy Commander] **14.3 → 100**% chance to inflict Stun for 2 round(s)",
      "[Contre le commandant ennemi] **14,3 → 100**% de chances d'étourdir pendant 2 rounds", [row("Stun chance, %", "Chance d'étourdissement, %", 14.3, 100, 7)])]),
 T(2, "Kingly Kin", "Lignée royale", "armored-knight", None, "[First 2 Round(s)] [Elves] **4.7 → 70**% chance to Avoid all damage",
   "[2 premiers rounds] [Elfes] **4,7 → 70**% de chances d'éviter tous les dégâts", [row("Avoid chance, %", "Chance d'esquive, %", 4.7, 70, 15)],
   ["[Elves] Defence +10"], ["[Elfes] Défense +10"],
   [S("Well-prepared", "Bien préparé", "crossed-swords", None, None, "[Melee Units] When hit by enemies' normal attacks within range, perform a Counterattack that deals **3 → 21**% damage",
      "[Unités de mêlée] Touchées par une attaque normale ennemie à portée, elles ripostent pour **3 → 21**% de dégâts", [row("Counterattack damage, %", "Dégâts de riposte, %", 3, 21, 7)]),
    S("Exorbitance", "Prodigalité", "smashing-blow", None, None, "[All Allied Units] Damage +**2 → 14**%", "[Toutes les unités alliées] Dégâts +**2 → 14**%", [row("Damage bonus, %", "Bonus de dégâts, %", 2, 14, 7)])]),
 white_council(),
 T(4, "High King", "Haut-roi", "arrow-shield", None, "[Allied Elves] Damage received -**1 → 15**%", "[Elfes alliés] Dégâts reçus -**1 → 15**%",
   [row("Damage received reduction, %", "Réduction des dégâts reçus, %", 1, 15, 15)], ["[Elves] HP +3"], ["[Elfes] PV +3"],
   [S("Chaotic Retreat", "Retraite chaotique", "dizzy", None, None, "[Enemy Units] Defence -**5 → 35**", "[Unités ennemies] Défense -**5 → 35**", [row("Defence reduction", "Réduction de défense", 5, 35, 7)]),
    S("Elven Leader", "Chef elfe", "ent", None, None, "[Each Round] [Elves] **3.6 → 25**% chance to gain Follow-up", "[Chaque round] [Elfes] **3,6 → 25**% de chances d'obtenir Poursuite",
      [row("Follow-up chance, %", "Chance de poursuite, %", 3.6, 25, 7)])])])

# ---------------- Gandalf le Blanc
save("gendalf-belyy", "Strategist", stats((136.35, 80, 1.15), (271.2, 109, 2.8), (145.68, 81, 1.32)), [
 T(1, "The White", "Le Blanc", "wizard-staff", None,
   "[Against 1 Enemy Target(s)] After the commander deals damage, **50**% chance of an additional Focus Damage hit of **6.6 → 100**%",
   "[Contre 1 cible ennemie] Après que le commandant a infligé des dégâts, **50**% de chances d'une frappe supplémentaire de dégâts de Concentration de **6,6 → 100**%",
   [const("Chance, %", "Chance, %", 50), row("Additional Focus Damage, %", "Dégâts de Concentration supplémentaires, %", 6.6, 100, 15)], ["Focus +20"], ["Concentration +20"],
   [S("Magical Barrier", "Barrière magique", "arrow-shield", None, "Focus", "Army Defence +**3.2 → 23** during combat (effect modified by Focus stat)",
      "Défense de l'armée +**3,2 → 23** pendant le combat (effet modifié par la Concentration)", [row("Army Defence bonus", "Bonus de défense de l'armée", 3.2, 23, 7)]),
    S("Blindside", "Attaque surprise", "dizzy", "3, 6, 9", "Focus", "[Against 1 Enemy Unit(s)] Deals **16.2 → 114**% Focus Damage once and stuns for 1 round(s) (effect modified by Focus stat)",
      "[Contre 1 unité ennemie] Inflige **16,2 → 114**% de dégâts de Concentration une fois et étourdit pendant 1 round (effet modifié par la Concentration)", [row("Focus Damage, %", "Dégâts de Concentration, %", 16.2, 114, 7)])]),
 T(2, "Wizard", "Magicien", "wizard-hat", None,
   "[Round 1] [Against 2 Enemy Unit(s)] Inflicts Stun and Defence -**3.3 → 50** for 3 round(s)",
   "[Round 1] [Contre 2 unités ennemies] Étourdit et réduit la Défense de **3,3 → 50** pendant 3 rounds",
   [row("Defence reduction", "Réduction de défense", 3.3, 50, 15)], ["Focus +15"], ["Concentration +15"],
   [S("Pipe-weed Connoisseur", "Connaisseur d'herbe à pipe", "fiery-rage", None, None, "[Commander] Focus +**2 → 14**% and Might -**1 → 7**%",
      "[Commandant] Concentration +**2 → 14**% et Puissance -**1 → 7**%", [row("Stat change, %", "Variation de stat, %", 2, 14, 7)]),
    S("Surge", "Déferlement", "roaring-beast", "3, 6, 9", "Focus", "Deals Focus Damage twice, **21.4 → 150**% each. Each hit picks a different target",
      "Inflige deux fois des dégâts de Concentration de **21,4 → 150**%. Chaque coup choisit une cible différente", [row("Focus Damage, %", "Dégâts de Concentration, %", 21.4, 150, 7)])]),
 white_council(),
 T(4, "White Rider", "Cavalier blanc", "smashing-blow", None,
   "[Against Enemy Army] Damage received +**0.5 → 8**%, stacking each round up to **4** stacks",
   "[Contre l'armée ennemie] Dégâts reçus +**0,5 → 8**%, cumulable à chaque round jusqu'à **4** fois",
   [row("Damage received increase, %", "Hausse des dégâts reçus, %", 0.5, 8, 15), const("Max stacks", "Cumuls max", 4)], ["Army Speed +20"], ["Vitesse de l'armée +20"],
   [S("Horsemanship", "Art de la monte", "charging-warrior", None, None, "[Allied Mounted Units] Damage dealt +**3 → 21**%", "[Unités montées alliées] Dégâts infligés +**3 → 21**%", [row("Damage bonus, %", "Bonus de dégâts, %", 3, 21, 7)]),
    S("Reinforcement", "Renforts", "healing-crosses", "7+", None, "[Round 7 Onwards] [2 Allied Unit(s)] Recover **17.1 → 120**% HP each round",
      "[À partir du round 7] [2 unités alliées] Récupèrent **17,1 → 120**% de PV à chaque round", [row("HP recovery, %", "Récupération de PV, %", 17.1, 120, 7)])])])

# ---------------- Thorin
save("torin", "Leader", stats((223.05, 103, 2.45), (141.64, 75, 1.36), (140.23, 78, 1.27)), [
 T(1, "Oakenshield", "Écu-de-Chêne", "crossed-swords", "2, 4, 6, 8, 10",
   "[Against 1 Enemy Target(s)] Deals **26 → 390**% damage once. Damage received by allied army units -**5**% per stack, lasting until the end of battle",
   "[Contre 1 cible ennemie] Inflige **26 → 390**% de dégâts une fois. Dégâts reçus par l'armée alliée -**5**% par cumul, jusqu'à la fin du combat",
   [row("Damage, %", "Dégâts, %", 26, 390, 15), const("Damage received reduction per stack, %", "Réduction des dégâts reçus par cumul, %", 5)], ["Might +15"], ["Puissance +15"],
   [S("Deliberate Strike", "Frappe délibérée", "smashing-blow", "3, 6, 9", None, "[Against 1 Enemy Target(s)] Deals Physical Damage between **42.8 → 300**% (minimum) and **100 → 700**% (maximum)",
      "[Contre 1 cible ennemie] Inflige des dégâts physiques entre **42,8 → 300**% (minimum) et **100 → 700**% (maximum)",
      [row("Minimum Physical Damage, %", "Dégâts physiques minimum, %", 42.8, 300, 7), row("Maximum Physical Damage, %", "Dégâts physiques maximum, %", 100, 700, 7)]),
    S("Topple", "Renversement", "dizzy", "3, 6, 9", "Might", "[Against 1 Enemy Unit(s)] Deals **50 → 350**% Physical Damage once. **50**% chance to Stun for 1 round(s)",
      "[Contre 1 unité ennemie] Inflige **50 → 350**% de dégâts physiques une fois. **50**% de chances d'étourdir pendant 1 round",
      [row("Physical Damage, %", "Dégâts physiques, %", 50, 350, 7), const("Stun chance, %", "Chance d'étourdissement, %", 50)])]),
 T(2, "Revivalist", "Ravivateur", "sword-slash", "3, 6, 9",
   "[Rush] [Against 1 Enemy Unit(s)] Deals **13.3 → 200**% Physical Damage and restores **6.6 → 100**% HP to 1 allied unit",
   "[Ruée] [Contre 1 unité ennemie] Inflige **13,3 → 200**% de dégâts physiques et rend **6,6 → 100**% de PV à 1 unité alliée",
   [row("Physical Damage, %", "Dégâts physiques, %", 13.3, 200, 15), row("HP recovery, %", "Récupération de PV, %", 6.6, 100, 15)], ["Two allied targets recover HP"], ["Deux cibles alliées récupèrent des PV"],
   [S("Frightened", "Effroi", "dizzy", None, None, "[First 4 Round(s)] [Against 2 Enemy Unit(s)] Each round, **7.1 → 50**% chance to Stun",
      "[4 premiers rounds] [Contre 2 unités ennemies] Chaque round, **7,1 → 50**% de chances d'étourdir", [row("Stun chance, %", "Chance d'étourdissement, %", 7.1, 50, 7)]),
    S("Inspiration", "Inspiration", "smashing-blow", None, "Focus", "[First 3 Round(s)] [All Allied Units] Damage +**3.2 → 23**% (effect modified by Focus stat)",
      "[3 premiers rounds] [Toutes les unités alliées] Dégâts +**3,2 → 23**% (effet modifié par la Concentration)", [row("Damage bonus, %", "Bonus de dégâts, %", 3.2, 23, 7)])]),
 T(3, "King Under the Mountain", "Roi sous la Montagne", "dwarf-helm", "2, 4, 6, 8, 10",
   "[Against 1 Enemy Target(s)] Deals **14 → 210**% Physical Damage; [Dwarves] Defense +**1 → 15** (stacks up to **5** times)",
   "[Contre 1 cible ennemie] Inflige **14 → 210**% de dégâts physiques ; [Nains] Défense +**1 → 15** (cumulable jusqu'à **5** fois)",
   [row("Physical Damage, %", "Dégâts physiques, %", 14, 210, 15), row("Defense bonus", "Bonus de défense", 1, 15, 15), const("Max stacks", "Cumuls max", 5)], ["Dwarves HP +2"], ["PV des Nains +2"],
   [S("Longbeard", "Barbe-Longue", "crossed-swords", None, "Commander", "Physical damage ignores **7.1 → 50**% of the target's Defence",
      "Les dégâts physiques ignorent **7,1 → 50**% de la défense de la cible", [row("Defence ignored, %", "Défense ignorée, %", 7.1, 50, 7)]),
    S("Dwarven Grit", "Cran nain", "smashing-blow", None, "Commander", "The first 4 skill damage instances in each battle deal +**7.1 → 50**%",
      "Les 4 premières instances de dégâts de compétence de chaque combat infligent +**7,1 → 50**%", [row("Skill damage bonus, %", "Bonus de dégâts de compétence, %", 7.1, 50, 7)])]),
 T(4, "Kings of Durin's Folk", "Rois du peuple de Durin", "crossed-swords", None, "[Allied Dwarves] Damage received -**1 → 15**%",
   "[Nains alliés] Dégâts reçus -**1 → 15**%", [row("Damage received reduction, %", "Réduction des dégâts reçus, %", 1, 15, 15)], ["Dwarves Attack +2"], ["Attaque des Nains +2"],
   [S("Well-prepared", "Bien préparé", "crossed-swords", None, "Melee Units", "[Melee Units] When hit by enemies' normal attacks within range, perform a Counterattack that deals **3 → 21**% damage",
      "[Unités de mêlée] Touchées par une attaque normale ennemie à portée, elles ripostent pour **3 → 21**% de dégâts", [row("Counterattack damage, %", "Dégâts de riposte, %", 3, 21, 7)]),
    S("Parry", "Parade", "charging-warrior", None, "Army", "[Army] Damage from melee units -**2 → 14**%", "[Armée] Dégâts des unités de mêlée -**2 → 14**%", [row("Melee damage reduction, %", "Réduction des dégâts de mêlée, %", 2, 14, 7)])])])
print("ok")
