# -*- coding: utf-8 -*-
import os, shutil, html, json, sys
sys.path.insert(0, os.path.dirname(__file__))
from data import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
esc = lambda s: html.escape(str(s), quote=True)

HERO_BY = {h[0]: h for h in HEROES}
LANGS = ["fr", "en"]

T = {
 "fr": {
  "site": "Chroniques de la Terre du Milieu", "sub": "Base de connaissances — LOTR: Rise to War · Bien et Mal",
  "home": "Accueil", "heroes": "Héros", "items": "Objets", "units": "Unités",
  "tier": "Rang", "race": "Race", "role": "Rôle", "slot": "Emplacement", "rarity": "Rareté", "rank": "Grade", "type": "Type",
  "all": "Tous", "search": "Rechercher…", "results": "résultats", "none": "Aucun résultat.",
  "back_h": "← Tous les héros", "back_i": "← Tous les objets", "back_u": "← Toutes les unités",
  "signature": "Objet signature", "compat": "Équipement compatible", "same_race_units": "Unités de la même race",
  "same_race_heroes": "Héros de la même race", "exclusive": "Exclusif à", "compat_races": "Races compatibles",
  "all_races": "Toutes les races", "stats": "Caractéristiques", "damage": "Dégâts", "hp": "Points de vie", "defense": "Défense",
  "speed": "Vitesse", "siege": "Siège", "squad": "Escouade", "unknown": "Inconnu", "faction": "Camp",
  "good": "Bien", "evil": "Mal", "featured_evil": "Héros du Mal de rang 3", "neutral": "Neutre", "featured": "Héros du Bien de rang 3", "explore": "Explorer",
  "heroes_d": "Les champions de la Lumière et de l'Ombre, du rang 1 au rang 3.", "items_d": "Armes, armures, casques et reliques.",
  "units_d": "Troupes des peuples libres, armées de l'Ombre et créatures neutres.", "lang": "Langue",
  "footer": "Site de fan non officiel. Images © leurs ayants droit, chargées depuis le wiki d'origine.",
  "hero_note": "Fiche en construction : statistiques détaillées et compétences à venir.",
  "tier_n": "Rang {n}", "unit_rank": "Rang {r}", "legendary": "Légendaire", "epic": "Épique", "no_role": "—",
  "stat_note": "Barres relatives au maximum de toutes les unités.", "count_h": "héros", "count_i": "objets", "count_u": "unités",
  "cap": "Équipement", "lead": "Choisissez votre champion",
  "sim_h": "Simulateur de niveaux", "sim_free": "Libres", "sim_of": "sur", "sim_level": "Niveau du héros", "sim_respect": "Respect",
  "sim_reset": "Réinitialiser", "sim_copy": "Copier le lien", "sim_copied": "Lien copié !", "sim_title": "Titre", "sim_skill": "Compétence",
  "sim_locked_r": "Verrouillé : respect {r} requis", "sim_locked_t": "Verrouillé : 2 niveaux du titre requis", "sim_current": "Niveau actuel",
  "sim_none": "Aucun point investi.", "sim_max": "Max", "sim_clear": "Retirer tout", "sim_pick": "Touchez un nœud pour le sélectionner.", "sim_lv": "Niv.",
 "titles_h": "Titres et compétences par niveau", "level": "Niveau", "rounds": "Rounds", "title": "Titre", "skill": "Compétence",
  "effect15": "Effet au niveau 15", "also_on": "Aussi chez", "might": "Puissance", "focus": "Concentration", "speed_s": "Vitesse", "per_lv": "/niv.", "vs_wait": "Le verdict est en cours de recalcul avec les nouvelles armées. Il revient bientôt.", "vs_h": "Qui affrontez-vous ?", "vs_opp": "Adversaire", "vs_choose": "Choisir un commandant…", "vs_own": "Votre armée", "vs_army": "Son armée", "vs_a0": "Avec unités neutres", "vs_a1": "Sans unité neutre", "vs_a2": "100 % Parjures",
  "vs_pick": "Choisissez un adversaire pour savoir si votre build est faible, moyen ou fort contre lui.", "vs_empty": "Placez d'abord des points de talent dans l'arbre.", "vs_fort": "Fort", "vs_moyen": "Moyen", "vs_faible": "Faible",
  "vs_msg_up": "Contre {o}, il devrait vous rester environ {n} % d'armée de plus qu'à lui.", "vs_msg_down": "Contre {o}, il devrait lui rester environ {n} % d'armée de plus qu'à vous.", "vs_msg_even": "Contre {o}, les pertes devraient être à peu près égales.",
  "vs_tip": "Il vous reste {f} points. Le meilleur choix contre lui : {t}.", "vs_left": "Il vous reste {f} points à placer.",
  "b_sol": "soldats", "b_cmd": "Votre commandement", "b_cmd_s": "Il est affiché sur votre commandant en jeu. Le nombre de soldats s'y adapte.", "b_neu": "Avec unités neutres", "b_non": "Sans unité neutre", "b_same": "La meilleure armée n'a besoin d'aucune unité neutre.", "b_tag": "neutre", "b_neu_s": "Selon votre faction, les unités neutres peuvent être loin de vous : chaque build a donc aussi une armée sans elles. Une armée n'a jamais plus d'une unité T4 de faction.", "rk_pvp": "Classement PvP", "rk_pve": "Classement PvE", "rk_of": "{n} sur 68", "rk_sort": "Trier", "rk_s_pvp": "Meilleurs en PvP", "rk_s_pve": "Meilleurs en PvE", "b_alt_pvp": "Avantage contre {n} commandants sur 67.", "b_alt_pve": "{n} garnisons d'affilée, territoire réussi {p} % du temps.",
  "b_h": "Builds conseillés", "b_pvp": "PvP", "b_pve": "PvE", "b_pvp_s": "Contre les autres commandants", "b_pve_s": "Contre les garnisons des territoires de niveau 9", "b_army": "Armée", "b_tal": "Talents", "b_gear": "Équipement, 5 étoiles", "b_load": "Charger dans le simulateur", "b_strong": "Fort contre", "b_weak": "Faible contre",
  "b_r_pvp": "Prend l'avantage contre {n} commandants sur 67, tous équipés et avec leurs armées conseillées.", "b_r_pve": "Bat en moyenne {n} garnisons d'affilée sans se reposer. Un territoire de niveau 9 en a 2 : réussi {p} % du temps, avec {l} % de l'armée restante.",
  "b_note": "Meilleurs builds trouvés en combats simulés : niveau 50, respect 25 et capacités des unités au niveau maximum. Le résultat dépend de votre équipement : à moins de 5 étoiles, il sera plus faible.",
  "vs_gear": "Équipement", "vs_g1": "Conseillé, 5 étoiles", "vs_g0": "Aucun", "vs_g1n": "Pour les deux commandants", "vs_g0n": "Ni pour vous, ni pour lui", "vs_gh": "Équipement conseillé", "vs_gs": "Le meilleur ensemble trouvé en combats simulés, tous adversaires confondus, 5 étoiles en statistiques et en effet.",
  "vs_note": "Estimation tirée de centaines de milliers de combats simulés au niveau 50, respect 25, capacités des unités au maximum, contre un bon build adverse. Un autre équipement et le hasard peuvent changer le résultat.",
  "stars_h": "Statistiques par étoile", "stars": "Étoiles", "eff1": "Effet", "effn": "Effets possibles", "eff_note": "Valeurs de 0 à 5 étoiles.", "cost_h": "Coût de recrutement", "cost_note": "Pour une escouade.", "wood": "Bois", "ore": "Minerai", "grain": "Céréales", "gold": "Or", "time": "Durée", "all_lv": "à tous les niveaux",
 },
 "en": {
  "site": "Chronicles of Middle-earth", "sub": "Knowledge base — LOTR: Rise to War · Good and Evil",
  "home": "Home", "heroes": "Heroes", "items": "Items", "units": "Units",
  "tier": "Tier", "race": "Race", "role": "Role", "slot": "Slot", "rarity": "Rarity", "rank": "Rank", "type": "Type",
  "all": "All", "search": "Search…", "results": "results", "none": "No results.",
  "back_h": "← All heroes", "back_i": "← All items", "back_u": "← All units",
  "signature": "Signature item", "compat": "Compatible equipment", "same_race_units": "Units of the same race",
  "same_race_heroes": "Heroes of the same race", "exclusive": "Exclusive to", "compat_races": "Compatible races",
  "all_races": "All races", "stats": "Statistics", "damage": "Damage", "hp": "Hit points", "defense": "Defense",
  "speed": "Speed", "siege": "Siege", "squad": "Squad", "unknown": "Unknown", "faction": "Side",
  "good": "Good", "evil": "Evil", "featured_evil": "Evil tier 3 heroes", "neutral": "Neutral", "featured": "Good tier 3 heroes", "explore": "Explore",
  "heroes_d": "The champions of Light and Shadow, from tier 1 to tier 3.", "items_d": "Weapons, armour, helms and relics.",
  "units_d": "Troops of the free peoples, armies of the Shadow and neutral creatures.", "lang": "Language",
  "footer": "Unofficial fan site. Images © their owners, loaded from the original wiki.",
  "hero_note": "Page in progress: detailed stats and skills coming soon.",
  "tier_n": "Tier {n}", "unit_rank": "Rank {r}", "legendary": "Legendary", "epic": "Epic", "no_role": "—",
  "stat_note": "Bars are relative to the maximum across all units.", "count_h": "heroes", "count_i": "items", "count_u": "units",
  "cap": "Equipment", "lead": "Choose your champion",
  "sim_h": "Leveling simulator", "sim_free": "Free", "sim_of": "of", "sim_level": "Hero level", "sim_respect": "Respect",
  "sim_reset": "Reset", "sim_copy": "Copy link", "sim_copied": "Link copied!", "sim_title": "Title", "sim_skill": "Skill",
  "sim_locked_r": "Locked: respect {r} required", "sim_locked_t": "Locked: needs 2 levels in its title", "sim_current": "Current level",
  "sim_none": "No points spent.", "sim_max": "Max", "sim_clear": "Remove all", "sim_pick": "Tap a node to select it.", "sim_lv": "Lv.",
 "titles_h": "Titles and skills by level", "level": "Level", "rounds": "Rounds", "title": "Title", "skill": "Skill",
  "effect15": "Effect at level 15", "also_on": "Also on", "might": "Might", "focus": "Focus", "speed_s": "Speed", "per_lv": "/lv", "vs_wait": "The verdict is being recalculated with the new armies. It will be back soon.", "vs_h": "Who are you facing?", "vs_opp": "Opponent", "vs_choose": "Choose a commander…", "vs_own": "Your army", "vs_army": "Their army", "vs_a0": "With neutral units", "vs_a1": "Without neutral units", "vs_a2": "100% Oathbreaker",
  "vs_pick": "Choose an opponent to see whether your build is weak, average or strong against them.", "vs_empty": "Spend some talent points in the tree first.", "vs_fort": "Strong", "vs_moyen": "Average", "vs_faible": "Weak",
  "vs_msg_up": "Against {o}, you should keep about {n}% more of your army than they do.", "vs_msg_down": "Against {o}, they should keep about {n}% more of their army than you do.", "vs_msg_even": "Against {o}, losses should be about even.",
  "vs_tip": "You have {f} points left. Best pick against them: {t}.", "vs_left": "You have {f} points left to spend.",
  "b_sol": "soldiers", "b_cmd": "Your command", "b_cmd_s": "It is shown on your commander in the game. The number of soldiers adapts to it.", "b_neu": "With neutral units", "b_non": "Without neutral units", "b_same": "The best army needs no neutral units.", "b_tag": "neutral", "b_neu_s": "Depending on your faction, neutral units can be far from you, so each build also has an army without them. An army never has more than one faction T4 unit.", "rk_pvp": "PvP ranking", "rk_pve": "PvE ranking", "rk_of": "{n} of 68", "rk_sort": "Sort", "rk_s_pvp": "Best in PvP", "rk_s_pve": "Best in PvE", "b_alt_pvp": "Ahead against {n} of 67 commanders.", "b_alt_pve": "{n} garrisons in a row, land cleared {p}% of the time.",
  "b_h": "Recommended builds", "b_pvp": "PvP", "b_pve": "PvE", "b_pvp_s": "Against other commanders", "b_pve_s": "Against level 9 land garrisons", "b_army": "Army", "b_tal": "Talents", "b_gear": "Equipment, 5 stars", "b_load": "Load in the simulator", "b_strong": "Strong against", "b_weak": "Weak against",
  "b_r_pvp": "Comes out ahead against {n} of 67 commanders, all equipped and with their recommended armies.", "b_r_pve": "Beats {n} garrisons in a row on average without resting. A level 9 land has 2: cleared {p}% of the time, with {l}% of the army left.",
  "b_note": "Best builds found in simulated battles: level 50, respect 25 and unit abilities at maximum level. The result depends on your equipment: below 5 stars it will be weaker.",
  "vs_gear": "Equipment", "vs_g1": "Recommended, 5 stars", "vs_g0": "None", "vs_g1n": "For both commanders", "vs_g0n": "Neither for you nor for them", "vs_gh": "Recommended equipment", "vs_gs": "The best set found in simulated battles across all opponents, with 5-star stats and effect.",
  "vs_note": "Estimate based on hundreds of thousands of simulated battles at level 50, respect 25, unit abilities at maximum, against a good opposing build. Different equipment and luck can change the outcome.",
  "stars_h": "Stats by star", "stars": "Stars", "eff1": "Effect", "effn": "Possible effects", "eff_note": "Values from 0 to 5 stars.", "cost_h": "Recruitment cost", "cost_note": "For one squad.", "wood": "Wood", "ore": "Ore", "grain": "Grain", "gold": "Gold", "time": "Time", "all_lv": "at all levels",
 },
}
RACE_L = {
 "fr": {"Maiar": "Maiar", "Men": "Hommes", "Elves": "Elfes", "Dwarves": "Nains", "Hobbits": "Hobbits", "Orcs": "Orques",
        "Uruk-hai": "Uruk-hai", "Undead": "Morts-vivants", "Evil Men": "Hommes mauvais", "Ents": "Ents",
        "Beasts": "Bêtes", "Dragons": "Dragons", "Ancient Spirits": "Esprits anciens", "Trolls": "Trolls"},
 "en": {},
}
ROLE_L = {"fr": {"Leader": "Meneur", "Support": "Soutien", "Strategist": "Stratège", "Warrior": "Guerrier", "Balanced": "Polyvalent"}, "en": {}}
SLOT_L = {"fr": {"Head": "Tête", "Armour": "Armure", "Hand": "Main", "Accessory": "Accessoire"}, "en": {}}
RAR_L = {"fr": {"Legendary": "Légendaire", "Epic": "Épique"}, "en": {}}
TYPE_L = {"fr": {"Melee": "Mêlée", "Ranged": "Distance", "Cavalry": "Cavalerie", "Anti-cavalry": "Anti-cavalerie",
                 "Anti-ranged": "Anti-distance", "Large unit": "Grande unité"}, "en": {}}

def tr(d, lang, k): return d[lang].get(k, k)

# ---- slugs / images
def himg(slug): return f"{IMG_BASE}/heroes/{slug}.webp"
def iimg(img): return f"{IMG_BASE}/icons/items/{img}.png"
def uimg(slug): return f"{IMG_BASE}/icons/units/{slug}.png"

def side_of(slug): return "evil" if slug in EVIL_HEROES else "good"
def races_of(code): return [RACES[c] for c in code]
def item_is_hero(it): return it[5].startswith("@")
def item_heroslug(it): return it[5][1:]
def hero_name(slug, lang="en"):
    if slug in HERO_BY:
        return HERO_FR[slug] if lang == "fr" else HERO_BY[slug][1]
    return EVIL_NAMES.get(slug, slug)
import re
def md(txt):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(txt))
HERO_JSON = {}
_hd = os.path.join(os.path.dirname(__file__), "heroes")
if os.path.isdir(_hd):
    for _f in os.listdir(_hd):
        if _f.endswith(".json"):
            HERO_JSON[_f[:-5]] = json.load(open(os.path.join(_hd, _f), encoding="utf-8"))
_td = os.path.dirname(os.path.abspath(__file__))
ITEM_DATA = json.load(open(os.path.join(_td, "items.json"), encoding="utf-8"))
MATCH = json.load(open(os.path.join(_td, "matchups.json"), encoding="utf-8"))
BUILDS = json.load(open(os.path.join(_td, "builds.json"), encoding="utf-8"))
UNIT_COST = json.load(open(os.path.join(_td, "units_cost.json"), encoding="utf-8"))
import math
def _fmt(x):
    return str(int(x)) if abs(x - round(x)) < 1e-9 else str(x)
def _tr1(x):
    return math.floor(x * 10 + 1e-7) / 10
def expand_row(r):
    if "values" in r: return r
    if "const" in r:
        r["values"] = [_fmt(r["const"])]; r["all_levels"] = True
    else:
        n, mx, mn = r["n"], r["max"], r.get("min")
        if mn is None: vals = [_tr1(mx * k / n) for k in range(1, n + 1)]
        else: vals = [_tr1(mn + (mx - mn) * (k - 1) / (n - 1)) for k in range(1, n + 1)]
        vals[-1] = mx
        r["values"] = [_fmt(v) for v in vals]
    return r
for _d in HERO_JSON.values():
    for _t in _d["titles"]:
        for _r in _t["table"]: expand_row(_r)
        for _k in _t["skills"]:
            for _r in _k["table"]: expand_row(_r)
# compétences partagées entre héros (clé = nom anglais)
SKILL_ON = {}
for _s, _d in HERO_JSON.items():
    for _t in _d["titles"]:
        for _k in _t["skills"]:
            SKILL_ON.setdefault(_k["name"]["en"], []).append(_s)

def img_tag(src, alt, cls=""):
    return f'<img class="{cls}" src="{src}" alt="{esc(alt)}" loading="lazy" referrerpolicy="no-referrer" onerror="this.classList.add(\'broken\')">'

# ---- page shell
class Ctx:
    def __init__(self, lang, depth, subpath):
        self.lang, self.depth, self.subpath = lang, depth, subpath
        self.root = "../" * depth
        self.lp = "../" * (depth - 1)  # préfixe vers le dossier de langue

def shell(ctx, title, body, desc="", active=""):
    t = T[ctx.lang]
    other = "en" if ctx.lang == "fr" else "fr"
    nav = [("home", ""), ("heroes", "heroes/"), ("items", "items/"), ("units", "units/")]
    navh = "".join(f'<a href="{ctx.lp}{p}" class="{"on" if active==k else ""}">{t[k]}</a>' for k, p in nav)
    return f"""<!doctype html>
<html lang="{ctx.lang}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · {esc(t['site'])}</title>
<meta name="description" content="{esc(desc or t['sub'])}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=EB+Garamond:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{ctx.root}assets/style.css?v=6">
<link rel="icon" href="{ctx.root}assets/favicon.svg" type="image/svg+xml">
</head>
<body>
<header class="top"><div class="wrap bar">
  <a class="brand" href="{ctx.lp}"><span class="ring">◈</span><span>{esc(t['site'])}</span></a>
  <nav>{navh}</nav>
  <a class="lang" href="{ctx.root}{other}/{ctx.subpath}" hreflang="{other}" title="{t['lang']}">{other.upper()}</a>
</div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap">{esc(t['footer'])}</div></footer>
<script src="{ctx.root}assets/app.js?v=3" defer></script>
</body></html>"""

def _fix_href(m):
    h = m.group(1)
    if h.startswith(("http", "//", "mailto", "#")): return m.group(0)
    if h == "" or h.endswith("/"): h += "index.html"
    return f'href="{h}"'

def _local_img(content, root):
    """Image locale (assets/img/) si elle existe, sinon celle du wiki d'origine."""
    def f(m):
        return f"{root}assets/img/{m.group(1)}" if os.path.exists(os.path.join(ROOT, "assets", "img", m.group(1))) else m.group(0)
    return re.sub(re.escape(IMG_BASE) + r"/([\w./-]+\.(?:webp|png))", f, content)

def write(ctx_path, content):
    content = _local_img(content, "../" * (ctx_path.strip("/").count("/") + 1))
    content = re.sub(r'href="([^"]*)"', _fix_href, content)  # liens explicites : marche aussi en ouvrant les fichiers en local
    p = os.path.join(ROOT, ctx_path, "index.html")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(content)

def tier_badge(lang, n):
    return f'<span class="tier t{n}">{T[lang]["tier_n"].format(n=n)}</span>'

def divider(): return '<div class="rule"><span>◆</span></div>'

# ---- cards
RK_ICO = {"pvp": '<path d="M3 3l10.5 10.5M21 3L10.5 13.5M6 14l4 4M18 14l-4 4M8 16l-4.5 4.5M16 16l4.5 4.5M3 3v3.5M3 3h3.5M21 3v3.5M21 3h-3.5"/>', "pve": '<path d="M5 21V9H4V4h3v2h3V4h4v2h3V4h3v5h-1v12zM10 21v-5a2 2 0 0 1 4 0v5"/>'}
def rk_svg(k): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{RK_ICO[k]}</svg>'
def rank_badge(lang, slug, k):
    n = BUILDS[slug][k]["rank"]; t = T[lang]; lab = f'{t["rk_" + k]} : {t["rk_of"].format(n=n)}' if lang == "fr" else f'{t["rk_" + k]}: {t["rk_of"].format(n=n)}'
    return f'<span class="rk {k}{" top" if n <= 3 else ""}" role="img" aria-label="{lab}" title="{lab}">{rk_svg(k)}{n}</span>'
def ranks(lang, slug): return f'<div class="rks">{rank_badge(lang, slug, "pvp")}{rank_badge(lang, slug, "pve")}</div>'
def hero_card(ctx, h):
    slug, name, tier, race, role = h
    t = T[ctx.lang]
    rl = tr(RACE_L, ctx.lang, RACES[race]); rol = tr(ROLE_L, ctx.lang, role) if role else t["no_role"]
    name = hero_name(slug, ctx.lang)
    return f'''<a class="card hero" href="{ctx.lp}heroes/{slug}/" data-name="{esc((name + " " + h[1]).lower())}" data-tier="{tier}" data-race="{race}" data-role="{role or ''}" data-side="{side_of(slug)}" data-pvp="{BUILDS[slug]["pvp"]["rank"]}" data-pve="{BUILDS[slug]["pve"]["rank"]}">
 <div class="ph">{img_tag(himg(slug), name)}{tier_badge(ctx.lang, tier)}{ranks(ctx.lang, slug)}</div>
 <div class="meta"><h3>{esc(name)}</h3><p>{esc(rl)} · {esc(rol)}</p></div></a>'''

def item_race_label(ctx, it):
    t = T[ctx.lang]
    if item_is_hero(it):
        return f'{t["exclusive"]} {esc(hero_name(item_heroslug(it), ctx.lang))}'
    if len(it[5]) >= 10: return t["all_races"]
    return ", ".join(tr(RACE_L, ctx.lang, r) for r in races_of(it[5]))

def item_race_codes(it):
    if item_is_hero(it):
        s = item_heroslug(it)
        return HERO_BY[s][3] if s in HERO_BY else ""
    return it[5]

def item_card(ctx, it):
    name, img, slug, slot, rar, _ = it
    return f'''<a class="card item {rar.lower()}" href="{ctx.lp}items/{slug}/" data-name="{esc(name.lower())}" data-slot="{slot}" data-rarity="{rar}" data-race="{item_race_codes(it)}">
 <div class="ico">{img_tag(iimg(img), name)}</div>
 <div class="meta"><h3>{esc(name)}</h3><p>{esc(tr(SLOT_L, ctx.lang, slot))} · {esc(tr(RAR_L, ctx.lang, rar))}</p></div></a>'''

def unit_races(u): return u[3].split(",")
RACE_TO_CODE = {v: k for k, v in RACES.items()}
def unit_card(ctx, u):
    name, slug, rank, race, types, *_rest = u; camp = u[-1]
    codes = "".join(RACE_TO_CODE.get(r, "") for r in unit_races(u))
    rl = ", ".join(tr(RACE_L, ctx.lang, r) for r in unit_races(u))
    tl = ", ".join(tr(TYPE_L, ctx.lang, x) for x in types.split(","))
    return f'''<a class="card unit" href="{ctx.lp}units/{slug}/" data-name="{esc(name.lower())}" data-rank="{rank}" data-race="{race}" data-type="{types}" data-side="{camp}">
 <div class="ico">{img_tag(uimg(slug), name)}</div>
 <div class="meta"><h3>{esc(name)}</h3><p>{T[ctx.lang]["unit_rank"].format(r=rank)} · {esc(rl)}</p><p class="s">{esc(tl)}</p></div></a>'''

def select(label, key, options):
    opts = f'<option value="">{label}</option>' + "".join(f'<option value="{esc(v)}">{esc(l)}</option>' for v, l in options)
    return f'<select data-filter="{key}" aria-label="{esc(label)}">{opts}</select>'

def toolbar(ctx, selects):
    t = T[ctx.lang]
    return f'<div class="tools"><input type="search" id="q" placeholder="{t["search"]}" aria-label="{t["search"]}">{"".join(selects)}<span class="count" id="count" data-label="{t["results"]}"></span></div>'

# ---- pages
def page_home(lang):
    ctx = Ctx(lang, 1, ""); t = T[lang]
    cards, cards_e = ("".join(hero_card(ctx, h) for h in HEROES if h[2] == 3 and side_of(h[0]) == s) for s in ("good", "evil"))
    sec = lambda p, k, n, d, ico: f'<a class="panel" href="{ctx.lp}{p}/"><div class="big">{n}</div><h3>{t[k]}</h3><p>{d}</p><span class="go">{t["explore"]} →</span></a>'
    body = f'''<section class="hero-banner"><p class="kick">{esc(t['sub'])}</p><h1>{esc(t['site'])}</h1><p class="lead">{t['lead']}</p>{divider()}</section>
<section class="panels">{sec("heroes","heroes",len(HEROES),t["heroes_d"],"")}{sec("items","items",len(ITEMS),t["items_d"],"")}{sec("units","units",len(UNITS),t["units_d"],"")}</section>
<h2 class="sh">{t['featured']}</h2><div class="grid heroes">{cards}</div>
<h2 class="sh">{t['featured_evil']}</h2><div class="grid heroes">{cards_e}</div>'''
    write(f"{lang}", shell(ctx, t["home"], body, active="home"))

def page_heroes(lang):
    ctx = Ctx(lang, 2, "heroes/"); t = T[lang]
    cards = "".join(hero_card(ctx, h) for h in HEROES)
    races = [(c, tr(RACE_L, lang, RACES[c])) for c in "MEDHATNVOU"]
    roles = [(r, tr(ROLE_L, lang, r)) for r in ["Balanced", "Leader", "Strategist", "Support", "Warrior"]]
    sides = [("good", t["good"]), ("evil", t["evil"])]
    tools = toolbar(ctx, [select(t["faction"], "side", sides), select(t["tier"], "tier", [("3", "3"), ("2", "2"), ("1", "1")]),
                          select(t["race"], "race", races), select(t["role"], "role", roles),
                          f'<select id="sort" aria-label="{t["rk_sort"]}"><option value="">{t["rk_sort"]}</option><option value="pvp">{t["rk_s_pvp"]}</option><option value="pve">{t["rk_s_pve"]}</option></select>'])
    body = f'<h1 class="pt">{t["heroes"]}</h1><p class="pd">{t["heroes_d"]}</p>{tools}<div class="grid heroes" id="list">{cards}</div><p class="none" id="none" hidden>{t["none"]}</p>'
    write(f"{lang}/heroes", shell(ctx, t["heroes"], body, t["heroes_d"], "heroes"))

def page_items(lang):
    ctx = Ctx(lang, 2, "items/"); t = T[lang]
    cards = "".join(item_card(ctx, it) for it in ITEMS)
    tools = toolbar(ctx, [
        select(t["slot"], "slot", [(s, tr(SLOT_L, lang, s)) for s in ["Head", "Armour", "Hand", "Accessory"]]),
        select(t["rarity"], "rarity", [("Legendary", t["legendary"]), ("Epic", t["epic"])]),
        select(t["race"], "race", [(c, tr(RACE_L, lang, RACES[c])) for c in "AMEDHTNVOU"])])
    body = f'<h1 class="pt">{t["items"]}</h1><p class="pd">{t["items_d"]}</p>{tools}<div class="grid items" id="list">{cards}</div><p class="none" id="none" hidden>{t["none"]}</p>'
    write(f"{lang}/items", shell(ctx, t["items"], body, t["items_d"], "items"))

def page_units(lang):
    ctx = Ctx(lang, 2, "units/"); t = T[lang]
    cards = "".join(unit_card(ctx, u) for u in UNITS)
    rng = ["Men", "Elves", "Dwarves", "Hobbits", "Ents", "Evil Men", "Orcs", "Uruk-hai", "Trolls", "Undead", "Beasts", "Dragons", "Ancient Spirits"]
    types = ["Melee", "Ranged", "Cavalry", "Anti-cavalry", "Anti-ranged", "Large unit"]
    sides = [("good", t["good"]), ("evil", t["evil"]), ("neutral", t["neutral"])]
    tools = toolbar(ctx, [select(t["faction"], "side", sides), select(t["rank"], "rank", [(r, r) for r in ["I", "II", "III", "IV"]]),
                          select(t["race"], "race", [(r, tr(RACE_L, lang, r)) for r in rng]),
                          select(t["type"], "type", [(x, tr(TYPE_L, lang, x)) for x in types])])
    body = f'<h1 class="pt">{t["units"]}</h1><p class="pd">{t["units_d"]}</p>{tools}<div class="grid units" id="list">{cards}</div><p class="none" id="none" hidden>{t["none"]}</p>'
    write(f"{lang}/units", shell(ctx, t["units"], body, t["units_d"], "units"))

def mini_item(ctx, it):
    return f'<a class="chip" href="{ctx.lp}items/{it[2]}/" title="{esc(it[0])}">{img_tag(iimg(it[1]), it[0])}<span>{esc(it[0])}</span></a>'

def stats_html(ctx, slug):
    d = HERO_JSON.get(slug)
    if not d: return ""
    t = T[ctx.lang]; names = {"might": t["might"], "focus": t["focus"], "speed": t["speed_s"]}
    out = ""
    for st in d["stats"]:
        out += f'<li class="st"><span>{img_tag(IMG_BASE + "/" + st["icon"], st["key"])}{esc(names.get(st["key"], st["key"]))}</span><b>{st["value"]}</b><small>{st["base"]} · +{st["per_level"]}{t["per_lv"]}</small></li>'
    return f'<ul class="facts statrow">{out}</ul>'

def table_html(ctx, rows, n):
    t = T[ctx.lang]
    head = "".join(f"<th>{i}</th>" for i in range(1, n + 1))
    body = ""
    for r in rows:
        lab = esc(r["label"][ctx.lang])
        if r.get("all_levels"):
            cells = f'<td colspan="{n}" class="al">{esc(r["values"][0])} {t["all_lv"]}</td>'
        else:
            cells = "".join(f"<td>{esc(v)}</td>" for v in r["values"])
        body += f"<tr><th class=\"rl\">{lab}</th>{cells}</tr>"
    return f'<div class="tw"><table class="lv"><thead><tr><th class="rl">{t["level"]}</th>{head}</tr></thead><tbody>{body}</tbody></table></div>'

# Respect nécessaire pour ouvrir chaque titre (hypothèse pour le titre 2 : R1)
UNLOCK_R = [0, 0, 3, 5]  # respect requis pour ouvrir chaque titre
BONUS_POINTS = {"Leader": 0, "Support": 5}  # points de talent en plus selon le rôle (2 pour les autres)

def sim_data(ctx, slug):
    d = HERO_JSON[slug]; lang = ctx.lang
    def rows(tab): return [{"vals": r["values"], "const": bool(r.get("all_levels"))} for r in tab]
    titles = []
    for i, ti in enumerate(d["titles"]):
        titles.append({
            "name": ti["name"][lang], "icon": IMG_BASE + "/" + ti["icon"], "n": 15, "rounds": ti.get("rounds"),
            "desc": ti["desc"][lang], "rows": rows(ti["table"]), "unlock": UNLOCK_R[i] if i < 4 else 0,
            "eff": ti["effect15"][lang] if ti.get("effect15") else [],
            "skills": [{"name": k["name"][lang], "icon": IMG_BASE + "/" + k["icon"], "n": 7, "rounds": k.get("rounds"),
                        "tag": k.get("tag"), "desc": k["desc"][lang], "rows": rows(k["table"])} for k in ti["skills"]]})
    t = T[lang]
    i18n = {k: t[k] for k in ["sim_free", "sim_of", "sim_level", "sim_respect", "sim_reset", "sim_copy", "sim_copied", "sim_title", "sim_skill",
                              "sim_locked_r", "sim_locked_t", "sim_current", "sim_none", "sim_max", "sim_clear", "sim_pick", "rounds", "effect15", "sim_lv"]}
    return {"slug": slug, "lang": lang, "bonus": BONUS_POINTS.get(HERO_BY[slug][4], 2), "titles": titles, "i18n": i18n, "dec": "," if lang == "fr" else "."}

def sim_html(ctx, slug):
    if slug not in HERO_JSON: return ""
    t = T[ctx.lang]
    data = json.dumps(sim_data(ctx, slug), ensure_ascii=False).replace("</", "<\\/")
    return f'''<section class="sim" id="sim"><h2 class="sh">{t["sim_h"]}</h2>
<div class="simbar"><label>{t["sim_level"]}<input type="range" id="s-level" min="1" max="50" value="50"><b id="v-level">50</b></label>
<label>{t["sim_respect"]}<input type="range" id="s-resp" min="0" max="25" value="25"><b id="v-resp">25</b></label>
<div class="free"><span>{t["sim_free"]}</span><b id="v-free">0</b><small id="v-of"></small></div>
<div class="btns"><button type="button" id="b-reset">{t["sim_reset"]}</button><button type="button" id="b-copy">{t["sim_copy"]}</button></div></div>
<div class="simbody"><div class="tree" id="tree"></div><aside class="panel2" id="panel"></aside></div>
<script type="application/json" id="sim-data">{data}</script>
<script src="{ctx.root}assets/sim.js?v=7" defer></script></section>'''

def norm_u(n):
    import unicodedata
    return unicodedata.normalize("NFD", n).encode("ascii", "ignore").decode().lower()

def builds_html(ctx, slug):
    if slug not in BUILDS: return ""
    t = T[ctx.lang]; lang = ctx.lang; by = {it[2]: it for it in ITEMS}; out = ""
    num = lambda x: (f"{x:.1f}".replace(".", ",") if lang == "fr" else f"{x:.1f}")
    pc = (lambda x: f"{x} %") if lang == "fr" else (lambda x: f"{x}%")
    links = lambda xs: ", ".join(f'<a href="{ctx.lp}heroes/{o}/">{esc(hero_name(o, lang))}</a>' for o in xs)
    for kind in ("pvp", "pve"):
        b = BUILDS[slug][kind]; p = b["pts"]; tal = ""
        for i, ti in enumerate(HERO_JSON[slug]["titles"]):
            if not p[i * 3]: continue
            sk = ", ".join(f'{esc(k["name"][lang])} <b>{p[i * 3 + 1 + j]}</b>' for j, k in enumerate(ti["skills"]) if p[i * 3 + 1 + j])
            tal += f'<li><span>{esc(ti["name"][lang])} <b>{p[i * 3]}</b></span>{f"<small>{sk}</small>" if sk else ""}</li>'
        cmd = BUILDS[slug]["cmd"]; uby = {norm_u(u[0]): u for u in UNITS}
        def troops(a):
            z = ""
            for n, pts, per in a:
                u = uby[norm_u(n)]; k = f"{round(cmd * pts / 100 * per):,}".replace(",", "\u202f" if lang == "fr" else ",")
                z += f'<a class="chip" href="{ctx.lp}units/{u[1]}/">{img_tag(uimg(u[1]), u[0])}<span>{esc(u[0])}<small><b data-k="{pts * per / 100:g}">{k}</b> {t["b_sol"]} · {pc(pts)}{" · <i>" + t["b_tag"] + "</i>" if n in BUILDS["_neutral"] else ""}</small></span></a>'
            return f'<div class="chips troops">{z}</div>'
        if b.get("alt"):
            x = b["alt"]
            army = f'<h4>{t["b_neu"]}</h4>{troops(b["army"])}<h4>{t["b_non"]}</h4><p class="balt">{t["b_alt_" + kind].format(n=x["wins"] if kind == "pvp" else num(x["beat"]), p=x.get("clear"))}</p>{troops(x["army"])}'
        else:
            army = f'<h4>{t["b_non"]}</h4><p class="balt">{t["b_same"]}</p>{troops(b["army"])}'
        gear = "".join(f'<a class="chip" href="{ctx.lp}items/{a}/">{img_tag(iimg(by[a][1]), by[a][0])}<span>{esc(by[a][0])}{f"<small>{esc(e)}</small>" if e else ""}</span></a>' for a, e in b["gear"])
        if kind == "pvp":
            res = f'<p>{t["b_r_pvp"].format(n=b["wins"])}</p>' + (f'<p><b class="up">{t["b_strong"]}</b> {links(b["best"])}</p>' if b["best"] else "") + (f'<p><b class="down">{t["b_weak"]}</b> {links(b["worst"])}</p>' if b["worst"] else "")
        else:
            res = f'<p>{t["b_r_pve"].format(n=num(b["beat"]), p=b["clear"], l=b["left"])}</p>'
        link = "l=50&amp;r=25&amp;t=" + ",".join(str(p[i * 3]) for i in range(4)) + "&amp;s=" + ",".join(f"{p[i * 3 + 1]}.{p[i * 3 + 2]}" for i in range(4))
        out += f'''<article class="bld"><header><h3>{t["b_" + kind]} {rank_badge(lang, slug, kind)}</h3><p>{t["b_" + kind + "_s"]}</p></header>
<div class="bres">{res}</div>{army}<h4>{t["b_tal"]}</h4><ul class="btal">{tal}</ul>
<h4>{t["b_gear"]}</h4><div class="chips">{gear}</div>
<button type="button" class="bload" data-b="{link}" data-own="0">{t["b_load"]}</button></article>'''
    return f'<section class="blds" id="builds"><h2 class="sh">{t["b_h"]}</h2><div class="bcmd"><label for="bcmd">{t["b_cmd"]}</label><input id="bcmd" type="number" inputmode="numeric" min="1" max="200" value="{BUILDS[slug]["cmd"]}"><small>{t["b_cmd_s"]}</small></div><div class="bgrid">{out}</div><p class="note">{t["b_neu_s"]}</p><p class="note">{t["b_note"]}</p></section>'

def vs_html(ctx, slug):
    if slug not in MATCH["m"]:
        t = T[ctx.lang]
        return f'<section class="vs" id="vs"><h3>{t["vs_h"]}</h3><p class="note">{t["vs_wait"]}</p></section>'
    t = T[ctx.lang]; lang = ctx.lang; opp = MATCH["opp"]
    groups = ""
    for side in ("good", "evil"):
        hs = sorted((h for h in HEROES if side_of(h[0]) == side and h[0] in opp), key=lambda h: (-h[2], hero_name(h[0], lang)))
        groups += f'<optgroup label="{t[side]}">' + "".join(f'<option value="{opp.index(h[0])}">{esc(hero_name(h[0], lang))}</option>' for h in hs) + "</optgroup>"
    army = lambda s, k: ", ".join(f"{n} {p} %" if lang == "fr" else f"{n} {p}%" for n, p in MATCH["army"][s][k])
    names = [x["name"][lang] for ti in HERO_JSON[slug]["titles"] for x in [ti] + ti["skills"]]
    data = {"slug": slug, "self": opp.index(slug), "m": [MATCH["m"][slug], MATCH["g"][slug]], "armies": [[army(s, k) for s in opp] for k in range(3)], "names": names, "i18n": {k: v for k, v in t.items() if k.startswith("vs_")}}
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    arm = "".join(f'<option value="{i}">{t["vs_a" + str(i)]}</option>' for i in range(3))
    by = {it[2]: it for it in ITEMS}
    def gcard(islug, eff):
        it = by[islug]
        return f'<a class="sig" href="{ctx.lp}items/{islug}/">{img_tag(iimg(it[1]), it[0])}<div><b>{esc(it[0])}</b><small>{esc(tr(SLOT_L, lang, it[3]))}{" · " + esc(eff) if eff else ""}</small></div></a>'
    gear = "".join(f'<div class="vsgear" data-own="{i}"{" hidden" if i else ""}>' + "".join(gcard(a, b) for a, b in g) + "</div>" for i, g in enumerate(MATCH["gear"][slug]))
    return f'''<section class="vs" id="vs"><h3>{t["vs_h"]}</h3><div class="vsform">
<label>{t["vs_opp"]}<select id="vs-opp"><option value="">{t["vs_choose"]}</option>{groups}</select></label>
<label>{t["vs_own"]}<select id="vs-own">{arm}</select><small id="vs-own-note"></small></label>
<label>{t["vs_army"]}<select id="vs-army">{arm}</select><small id="vs-army-note"></small></label>
<label>{t["vs_gear"]}<select id="vs-gear"><option value="1">{t["vs_g1"]}</option><option value="0">{t["vs_g0"]}</option></select><small id="vs-gear-note"></small></label></div>
<div class="vsout" id="vs-out" aria-live="polite"></div><div id="vs-gbox"><h4>{t["vs_gh"]}</h4>{gear}<p class="note">{t["vs_gs"]}</p></div><p class="note">{t["vs_note"]}</p>
<script type="application/json" id="vs-data">{js}</script>
<script src="{ctx.root}assets/versus.js?v=3" defer></script></section>'''

def titles_html(ctx, slug):
    d = HERO_JSON.get(slug)
    if not d: return ""
    t = T[ctx.lang]; lang = ctx.lang
    out = f'<h2 class="sh">{t["titles_h"]}</h2>'
    for ti in d["titles"]:
        rounds = f'<span class="tag">{t["rounds"]} {esc(ti["rounds"])}</span>' if ti.get("rounds") else ""
        eff = ""
        if ti.get("effect15"):
            eff = f'<div class="eff"><b>{t["effect15"]}</b><ul>' + "".join(f"<li>{md(x)}</li>" for x in ti["effect15"][lang]) + "</ul></div>"
        sk = ""
        for k in ti["skills"]:
            tag = f'<span class="tag">{esc(t.get(k["tag"].lower(), k["tag"]))}</span>' if k.get("tag") else ""
            kr = f'<span class="tag">{t["rounds"]} {esc(k["rounds"])}</span>' if k.get("rounds") else ""
            others = [x for x in SKILL_ON.get(k["name"]["en"], []) if x != slug]
            also = ""
            if others:
                also = f'<p class="also">{t["also_on"]} ' + ", ".join(f'<a href="{ctx.lp}heroes/{o}/">{esc(hero_name(o, lang))}</a>' for o in others) + "</p>"
            sk += f'''<div class="skill"><div class="sh2">{img_tag(IMG_BASE + "/" + k["icon"], k["name"]["en"])}<h4>{esc(k["name"][lang])}</h4>{kr}{tag}</div>
<p>{md(k["desc"][lang])}</p>{table_html(ctx, k["table"], 7)}{also}</div>'''
        out += f'''<section class="title"><div class="th">{img_tag(IMG_BASE + "/" + ti["icon"], ti["name"]["en"])}<div><p class="kick">{t["title"]} {ti["number"]}</p><h3>{esc(ti["name"][lang])}</h3></div>{rounds}</div>
<p class="td">{md(ti["desc"][lang])}</p>{table_html(ctx, ti["table"], 15)}{eff}<div class="skills">{sk}</div></section>'''
    return out

def page_hero(lang, h):
    slug, name, tier, race, role = h
    name = hero_name(slug, lang)
    ctx = Ctx(lang, 3, f"heroes/{slug}/"); t = T[lang]
    rl = tr(RACE_L, lang, RACES[race]); rol = tr(ROLE_L, lang, role) if role else t["no_role"]
    sig = [it for it in ITEMS if item_is_hero(it) and item_heroslug(it) == slug]
    sig_html = "".join(f'<a class="sig" href="{ctx.lp}items/{it[2]}/">{img_tag(iimg(it[1]), it[0])}<div><b>{esc(it[0])}</b><small>{esc(tr(SLOT_L, lang, it[3]))} · {esc(tr(RAR_L, lang, it[4]))}</small></div></a>' for it in sig)
    comp = [it for it in ITEMS if (not item_is_hero(it)) and race in it[5]]
    groups = ""
    for s in ["Head", "Armour", "Hand", "Accessory"]:
        g = [it for it in comp if it[3] == s]
        if g: groups += f'<h3 class="gh">{esc(tr(SLOT_L, lang, s))} <small>({len(g)})</small></h3><div class="chips">{"".join(mini_item(ctx, it) for it in g)}</div>'
    rname = RACES[race]
    units = [u for u in UNITS if rname in unit_races(u)]
    units_html = "".join(f'<a class="chip" href="{ctx.lp}units/{u[1]}/">{img_tag(uimg(u[1]), u[0])}<span>{esc(u[0])}</span></a>' for u in units)
    peers = [x for x in HEROES if x[3] == race and x[0] != slug]
    peers_html = "".join(f'<a class="chip" href="{ctx.lp}heroes/{x[0]}/">{img_tag(himg(x[0]), hero_name(x[0], lang))}<span>{esc(hero_name(x[0], lang))}</span></a>' for x in peers)
    body = f'''<a class="back" href="{ctx.lp}heroes/">{t['back_h']}</a>
<article class="detail"><div class="portrait">{img_tag(himg(slug), name)}</div>
<div class="info"><p class="kick">{t['tier_n'].format(n=tier)}</p><h1>{esc(name)}</h1>
<ul class="rkl">{"".join(f'<li>{rank_badge(lang, slug, k)}<span>{t["rk_" + k]}<b>{t["rk_of"].format(n=BUILDS[slug][k]["rank"])}</b></span></li>' for k in ("pvp", "pve"))}</ul>
<ul class="facts"><li><span>{t['race']}</span><b>{esc(rl)}</b></li><li><span>{t['role']}</span><b>{esc(rol)}</b></li><li><span>{t['faction']}</span><b>{t[side_of(slug)]}</b></li></ul>
{stats_html(ctx, slug)}{'' if slug in HERO_JSON else f'<p class="note">{t["hero_note"]}</p>'}
{f'<h2 class="sh sm">{t["signature"]}</h2><div class="sigs">{sig_html}</div>' if sig else ''}</div></article>
{builds_html(ctx, slug)}{sim_html(ctx, slug)}{vs_html(ctx, slug)}{titles_html(ctx, slug)}{divider()}<h2 class="sh">{t['compat']}</h2>{groups}
{f'<h2 class="sh">{t["same_race_units"]}</h2><div class="chips">{units_html}</div>' if units else ''}
{f'<h2 class="sh">{t["same_race_heroes"]}</h2><div class="chips">{peers_html}</div>' if peers else ''}'''
    write(f"{lang}/heroes/{slug}", shell(ctx, name, body, f"{name} — {rl}", "heroes"))

def item_data_html(ctx, slug):
    d = ITEM_DATA.get(slug)
    if not d: return ""
    t = T[ctx.lang]; fr = ctx.lang == "fr"; out = ""
    if d["stats"]:
        head = "".join(f"<th>{i}★</th>" for i in range(6))
        body = "".join(f'<tr><th class="rl">{esc(l[1 if fr else 0])}</th>' + "".join(f"<td>{esc(('' if v.startswith('-') else '+') + (v.replace('.', ',') if fr else v))}</td>" for v in vals) + "</tr>" for l, vals in d["stats"])
        out += f'<h2 class="sh">{t["stars_h"]}</h2><div class="tw"><table class="lv"><thead><tr><th class="rl">{t["stars"]}</th>{head}</tr></thead><tbody>{body}</tbody></table></div>'
    if d["effects"]:
        sk = "".join(f'<div class="skill"><div class="sh2"><h4>{esc(e["n"])}</h4></div><p>{md(e[ctx.lang])}</p></div>' for e in d["effects"])
        out += f'<h2 class="sh">{t["eff1"] if len(d["effects"]) == 1 else t["effn"]}</h2><p class="note">{t["eff_note"]}</p><div class="skills">{sk}</div>'
    return out

def cost_html(ctx, slug):
    c = UNIT_COST.get(slug)
    if not c: return ""
    t = T[ctx.lang]
    li = "".join(f'<li><span>{t[k]}</span><b>{v:,}</b></li>'.replace(",", "\u202f" if ctx.lang == "fr" else ",") for k, v in zip(["wood", "ore", "grain", "gold"], c["cost"]) if v)
    if c["time"]: li += f'<li><span>{t["time"]}</span><b>{c["time"] // 60} min</b></li>'
    return f'<h2 class="sh">{t["cost_h"]}</h2><ul class="facts">{li}</ul><p class="note">{t["cost_note"]}</p>'

def page_item(lang, it):
    name, img, slug, slot, rar, races = it
    ctx = Ctx(lang, 3, f"items/{slug}/"); t = T[lang]
    if item_is_hero(it):
        hs = item_heroslug(it); hn = hero_name(hs, lang)
        who = f'<a href="{ctx.lp}heroes/{hs}/">{esc(hn)}</a>' if hs in HERO_BY else esc(hn)
        rhtml = f'<p class="excl">{t["exclusive"]} {who}</p>'
    else:
        rhtml = '<div class="chips">' + (f'<span class="tag">{t["all_races"]}</span>' if len(races) >= 10 else "".join(f'<span class="tag">{esc(tr(RACE_L, lang, RACES[c]))}</span>' for c in races)) + "</div>"
    body = f'''<a class="back" href="{ctx.lp}items/">{t['back_i']}</a>
<article class="detail item {rar.lower()}"><div class="portrait ico big">{img_tag(iimg(img), name)}</div>
<div class="info"><p class="kick">{esc(tr(RAR_L, lang, rar))}</p><h1>{esc(name)}</h1>
<ul class="facts"><li><span>{t['slot']}</span><b>{esc(tr(SLOT_L, lang, slot))}</b></li><li><span>{t['rarity']}</span><b>{esc(tr(RAR_L, lang, rar))}</b></li></ul>
<h2 class="sh sm">{t['compat_races']}</h2>{rhtml}</div></article>
{item_data_html(ctx, slug)}'''
    write(f"{lang}/items/{slug}", shell(ctx, name, body, name, "items"))

STATMAX = {
 "hp": max(u[7] for u in UNITS), "def": max((u[8] or 0) for u in UNITS), "spd": max((u[9] or 0) for u in UNITS), "siege": max((u[10] or 0) for u in UNITS),
}
def bar(label, val, mx):
    if val is None: return f'<div class="stat"><span>{label}</span><i class="b"><em style="width:0"></em></i><b>?</b></div>'
    return f'<div class="stat"><span>{label}</span><i class="b"><em style="width:{min(100, round(val*100/mx))}%"></em></i><b>{val}</b></div>'

def page_unit(lang, u):
    name, slug, rank, race, types, squad, dmg, hp, df, spd, siege, camp = u
    ctx = Ctx(lang, 3, f"units/{slug}/"); t = T[lang]
    rl = ", ".join(tr(RACE_L, lang, r) for r in unit_races(u))
    tl = "".join(f'<span class="tag">{esc(tr(TYPE_L, lang, x))}</span>' for x in types.split(","))
    peers = [h for h in HEROES if RACES[h[3]] in unit_races(u)]
    peers_html = "".join(f'<a class="chip" href="{ctx.lp}heroes/{x[0]}/">{img_tag(himg(x[0]), hero_name(x[0], lang))}<span>{esc(hero_name(x[0], lang))}</span></a>' for x in peers)
    body = f'''<a class="back" href="{ctx.lp}units/">{t['back_u']}</a>
<article class="detail"><div class="portrait ico big">{img_tag(uimg(slug), name)}</div>
<div class="info"><p class="kick">{t['unit_rank'].format(r=rank)} · {t[camp]}</p><h1>{esc(name)}</h1>
<ul class="facts"><li><span>{t['race']}</span><b>{esc(rl)}</b></li><li><span>{t['squad']}</span><b>{squad}</b></li><li><span>{t['damage']}</span><b>{dmg}</b></li></ul>
<div class="chips">{tl}</div>
<h2 class="sh sm">{t['stats']}</h2>
{bar(t['hp'], hp, STATMAX['hp'])}{bar(t['defense'], df, STATMAX['def'])}{bar(t['speed'], spd, STATMAX['spd'])}{bar(t['siege'], siege, STATMAX['siege'])}
<p class="note">{t['stat_note']}</p></div></article>
{cost_html(ctx, slug)}
{f'<h2 class="sh">{t["same_race_heroes"]}</h2><div class="chips">{peers_html}</div>' if peers else ''}'''
    write(f"{lang}/units/{slug}", shell(ctx, name, body, name, "units"))

def build():
    assert len(ITEMS) == 169, len(ITEMS)
    assert len(HEROES) == 68 and len(UNITS) == 101, (len(HEROES), len(UNITS))
    for lang in LANGS:
        shutil.rmtree(os.path.join(ROOT, lang), ignore_errors=True)
        page_home(lang); page_heroes(lang); page_items(lang); page_units(lang)
        for h in HEROES: page_hero(lang, h)
        for it in ITEMS: page_item(lang, it)
        for u in UNITS: page_unit(lang, u)
    print("ok", sum(len(f) for _, _, f in os.walk(ROOT) if f))

if __name__ == "__main__":
    build()
