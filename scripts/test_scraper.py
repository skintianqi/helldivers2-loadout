#!/usr/bin/env python3
"""Quick test of the scraper with 5 stratagems."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

# Temporarily modify the main script to only process first 5
import importlib.util
spec = importlib.util.spec_from_file_location("scrape", os.path.join(os.path.dirname(__file__), "scrape_strat_group_D.py"))
mod = importlib.util.module_from_spec(spec)

# Override STRATAGEMS to only first 5
test_stratagems = [
    ("Reinforce", "Reinforce", "增援"),
    ("A%2FMG-43_Machine_Gun_Sentry", "A/MG-43 Machine Gun Sentry", "哨戒机枪"),
    ("MD-6_Anti-Personnel_Minefield", "MD-6 Anti-Personnel Minefield", "反步兵雷区"),
    ("E%2FMG-101_HMG_Emplacement", "E/MG-101 HMG Emplacement", "重机枪部署支架"),
    ("M-103_Supply_FRV", "M-103 Supply FRV", "补给FRV"),
    ("NUX-223_Hellbomb", "NUX-223 Hellbomb", "地狱火炸弹"),
    ("TD-220_Bastion_MK_XVI", "TD-220 Bastion MK XVI", "堡垒MK XVI"),
    ("Call_In_Super_Destroyer", "Call In Super Destroyer", "呼叫超级驱逐舰"),
]

# Execute the module's functions directly
import requests, json, re, time
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
OUTPUT = ROOT / "scripts" / "_data_strat_D.json"
WIKI_BASE = "https://helldivers.wiki.gg"

SESSION = requests.Session()
SESSION.headers.update({"User-Agent": "Mozilla/5.0 HelldiversWikiScraper/2.0"})

def log(msg):
    print(msg, flush=True)

def api_query(params):
    for attempt in range(3):
        try:
            r = SESSION.get(f"{WIKI_BASE}/api.php", params=params, timeout=30)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            if attempt == 2:
                log(f"  API error: {e}")
                return None
            time.sleep(2 * (attempt + 1))
    return None

def fetch_wikitext(page_name):
    data = api_query({"action": "parse", "page": page_name, "format": "json", "prop": "wikitext"})
    if not data: return None
    return data.get("parse", {}).get("wikitext", {}).get("*", "")

def fetch_html(page_name):
    data = api_query({"action": "parse", "page": page_name, "format": "json", "prop": "text"})
    if not data: return None
    return data.get("parse", {}).get("text", {}).get("*", "")

def clean_text(text):
    if not text: return ""
    text = re.sub(r"<br\s*/?>", " ", text)
    text = re.sub(r"&#160;", " ", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\[\[([^\|\]]*\|)?([^\]]*)\]\]", r"\2", text)
    text = re.sub(r"\{\{[^}]*\}\}", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def extract_tables(html):
    if not html: return []
    tables = re.findall(r'<table[^>]*class="wikitable[^"]*"[^>]*>(.*?)</table>', html, re.DOTALL)
    result = []
    for table_html in tables:
        rows = re.findall(r"<tr[^>]*>(.*?)</tr>", table_html, re.DOTALL)
        table_data = []
        for row_html in rows:
            cells = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row_html, re.DOTALL)
            cell_texts = [clean_text(c) for c in cells]
            table_data.append(cell_texts)
        result.append(table_data)
    return result

def extract_stratagem_code(wikitext):
    m = re.search(r"\{\{Stratagem code\|([^}]+)\}\}", wikitext)
    if m:
        return [p.strip() for p in m.group(1).split("|") if p.strip()]
    return []

def extract_description(wikitext):
    m = re.search(r"\{\{Quote\|(.*?)\}\}", wikitext, re.DOTALL)
    if m:
        desc = m.group(1).strip()
        desc = clean_text(desc)
        if "|" in desc: desc = desc.split("|")[0].strip()
        return desc
    return ""

def extract_from_tables(tables):
    result = {"damage":"","armorDamage":"","penetration":"","callInTime":"","cooldown":"","uses":"","shipModuleEffects":[]}
    if not tables: return result
    
    general_table = None
    attack_table = None
    ship_module_table = None
    
    for t in tables:
        if not t: continue
        first_cell = t[0][0] if t and t[0] else ""
        if first_cell == "General":
            general_table = t
        elif first_cell == "Department" and len(t[0]) >= 3:
            ship_module_table = t
        elif any(k in str(t).lower() for k in ["damage", "projectile", "explosion", "area of effect"]):
            attack_table = t
    
    if general_table:
        for row in general_table:
            if len(row) >= 2:
                label = row[0].lower().strip()
                if "call-in time" in label or "call in time" in label:
                    val = row[-1] if len(row) >= 3 else row[1]
                    result["callInTime"] = clean_text(str(val))
                elif "uses" in label:
                    val = row[-1] if len(row) >= 3 else row[1]
                    result["uses"] = clean_text(str(val))
                elif "cooldown" in label:
                    val = row[-1] if len(row) >= 3 else row[1]
                    result["cooldown"] = clean_text(str(val))
    
    if attack_table:
        in_damage = False
        for row in attack_table:
            if not row: continue
            label = row[0].lower().strip()
            if "damage" == label:
                in_damage = True
                if len(row) > 1:
                    dmg_val = clean_text(str(row[-1]))
                    if dmg_val and dmg_val != "damage":
                        result["damage"] = dmg_val
            elif label.startswith("standard") and in_damage:
                if len(row) > 1:
                    result["damage"] = clean_text(str(row[-1]))
            elif label.startswith("inner") and "radius" in label and in_damage:
                if len(row) > 1:
                    dmg_val = clean_text(str(row[-1]))
                    if dmg_val:
                        result["damage"] = dmg_val.replace(" explosion", "").strip()
            elif "vs. durable" in label.lower():
                if len(row) > 1:
                    result["armorDamage"] = clean_text(str(row[-1]))
            elif label in ["direct", "slight angle", "large angle", "extreme angle"]:
                pen_val = clean_text(str(row[-1]))
                if pen_val and not result["penetration"]:
                    result["penetration"] = pen_val
    
    if ship_module_table and len(ship_module_table) > 1:
        for row in ship_module_table[1:]:
            if len(row) >= 3:
                result["shipModuleEffects"].append({
                    "department": clean_text(row[0]),
                    "module": clean_text(row[1]),
                    "effect": clean_text(row[2]),
                })
    
    return result

results = []
for page_id, name_en, name_zh in test_stratagems:
    page_id_decoded = page_id.replace("%2F", "/")
    log(f"\nFetching: {name_en}...")
    
    wikitext = fetch_wikitext(page_id_decoded)
    html_text = fetch_html(page_id_decoded)
    
    if not wikitext and not html_text:
        log(f"  FAILED: no data")
        continue
    
    code = extract_stratagem_code(wikitext or "")
    desc = extract_description(wikitext or "")
    tables = extract_tables(html_text or "")
    td = extract_from_tables(tables)
    
    log(f"  code={code}")
    log(f"  callTime={td['callInTime']}, cd={td['cooldown']}, uses={td['uses']}")
    log(f"  dmg={td['damage']}, armorDmg={td['armorDamage']}, pen={td['penetration']}")
    log(f"  shipMods={len(td['shipModuleEffects'])}")
    
    results.append({
        "nameEn": name_en, "nameZh": name_zh, "pageId": page_id_decoded,
        "stratagemCode": code, "damage": td["damage"], "armorDamage": td["armorDamage"],
        "penetration": td["penetration"], "callInTime": td["callInTime"],
        "cooldown": td["cooldown"], "uses": td["uses"],
        "description": desc, "projectile": "", "explosion": "",
        "targetingAlgorithm": [], "hiddenMechanics": [],
        "shipModuleEffects": td["shipModuleEffects"],
    })
    time.sleep(0.3)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
with open(OUTPUT, "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

log(f"\nSaved {len(results)} entries to {OUTPUT}")
log(json.dumps(results, ensure_ascii=False, indent=2)[:3000])