import os

d_equip = r'd:\Trae work\超级地球真理部\images\equipment'
d_strat = r'd:\Trae work\超级地球真理部\images\stratagems'

# List all files containing these keywords
keywords = ['Guard', 'Hot_Dog', 'Speargun', 'Spear', 'Breakthrough', 'Lumberer', 'Dog']

for kw in keywords:
    print(f"\n--- Files containing '{kw}' ---")
    for d, label in [(d_equip, 'equipment'), (d_strat, 'stratagems')]:
        matching = [f for f in os.listdir(d) if kw.lower() in f.lower()]
        for f in sorted(matching):
            print(f"  [{label}] {f}")