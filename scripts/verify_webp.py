import os

d_equip = r'd:\Trae work\超级地球真理部\images\equipment'
d_strat = r'd:\Trae work\超级地球真理部\images\stratagems'

# Check key problematic files
checks = [
    ('Leveller', d_equip),
    ('Cremator', d_equip),
    ('Breakthrough', d_equip),
    ('Lumberer', d_equip),
    ('Bullet_Storm', d_equip),
    ('Dog_Breath', d_equip),
    ('Guard_Dog', d_equip),
    ('Maxigun', d_equip),
    ('Hot_Dog', d_equip),
    ('K-9', d_equip),
    ('Rover', d_equip),
    ('Speargun', d_equip),
    ('Spear', d_equip),
    ('Defensive', d_equip),
    ('Offensive', d_equip),
    ('Bastion', d_equip),
    ('Heavy_Machine_Gun', d_strat),
    ('Breakthrough', d_strat),
    ('Lumberer', d_strat),
]

for name, d in checks:
    webp = os.path.exists(os.path.join(d, name + '.webp'))
    png = os.path.exists(os.path.join(d, name + '.png'))
    svg = os.path.exists(os.path.join(d, name + '.svg'))
    print(f'{name} ({os.path.basename(d)}): webp={webp}, png={png}, svg={svg}')