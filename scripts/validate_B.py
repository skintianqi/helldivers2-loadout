import json

data = json.load(open(r'D:\Trae work\超级地球真理部\scripts\_data_strat_B.json', 'r', encoding='utf-8'))

issues_total = 0
for w in data:
    name = w['name']
    dmg = w.get('damage')
    armor = w.get('armorDamage')
    pen = w.get('penetration')
    code = w.get('stratagemCode')
    dtype = w.get('damageType')
    desc = w.get('description')
    callin = w.get('callInTime')
    cd = w.get('cooldown')
    uses = w.get('uses')
    proj = w.get('projectile')
    expl = w.get('explosion')
    ship = w.get('shipModuleEffects')

    issues = []
    if not dmg: issues.append('NO damage')
    if not code: issues.append('NO stratagemCode')
    if not desc: issues.append('NO description')
    if not callin: issues.append('NO callInTime')
    if not cd: issues.append('NO cooldown')
    if not uses: issues.append('NO uses')
    if not pen: issues.append('NO penetration')

    status = 'ISSUES: ' + ', '.join(issues) if issues else 'OK'
    if issues:
        issues_total += 1
    ci = callin.get('standard') if callin else '?'
    cd_val = cd.get('standard') if cd else '?'
    print(f'{name}: dmg={dmg} ({dtype}), armor={armor}, pen={pen}, code={code}, callIn={ci}, cd={cd_val}, {status}')

print(f'\nTotal issues: {issues_total}/{len(data)} weapons')