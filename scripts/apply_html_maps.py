# -*- coding: utf-8 -*-
"""
将正确的图片映射应用到 loadout-visual.html。
1. 替换 weaponImageMap（包含武器+护甲）
2. 替换 stratagemImageMap
3. 添加 getAllArmors() 函数修复护甲数据加载
4. 修复护甲数据使用真实数据而非默认3个
"""
import json
import re
from pathlib import Path

ROOT = Path(r"d:\Trae work\超级地球真理部")
HTML = ROOT / "loadout-visual.html"
MAPS = ROOT / "scripts" / "html_image_maps_generated.json"


def js_escape(s):
    """转义JS字符串中的特殊字符"""
    return s.replace("\\", "\\\\").replace("'", "\\'").replace('"', '\\"')


def gen_map_js(map_dict, indent="    "):
    lines = []
    for k in sorted(map_dict.keys()):
        v = map_dict[k]
        k_esc = js_escape(k)
        if v is None:
            lines.append(f"{indent}'{k_esc}': null,")
        else:
            v_esc = js_escape(v)
            lines.append(f"{indent}'{k_esc}': '{v_esc}',")
    return "\n".join(lines)


def main():
    # 加载生成的映射
    data = json.loads(MAPS.read_text(encoding="utf-8"))
    weapon_js = data["weaponImageMap_js"]
    strat_js = data["stratagemImageMap_js"]

    # 手动添加一些兼容性别名（默认武器/护甲名，不带引号的版本）
    # 这些用于 getDefaultWeapons/getDefaultArmors 中的名称
    extra_weapon_aliases = """
    // === 兼容性别名（默认武器名，无引号版本）===
    'AR-23 解放者': 'AR-23 Liberator Primary Render.png',
    'AR-23P 穿甲解放者': 'AR-23P Liberator Penetrator Primary Render.png',
    'AR-23C 震荡解放者': 'AR-23C Liberator Concussive Primary Render.png',
    'SG-8 打击者': 'SG-8 Punisher Primary Render.png',
    'ARC-12 雷霆': 'ARC-12 Blitzer Primary Render.png',
    'PLAS-39 等离子发射器': 'PLAS-39 Accelerator Rifle Primary Render.png',
    'FLAM-66 火炬手': 'FLAM-66 Torcher Primary Render.png',
    'R-36 爆裂铳': 'R-36 Eruptor Primary Render.png',
    'P-4 参议员': 'P-4 Senator Secondary Render.png',
    'P-19 解放者': 'P-19 Redeemer Secondary Render.png',
    'P-69 否决者': 'P-69 Veto Secondary Render.png',
    'SC-37 军团士兵': 'SC-37 Legionnaire Armor Render.png',
    'SC-34 步兵': 'SC-34 Infiltrator Armor Render.png',
    'SC-25 侦察兵': 'SC-30 Trailblazer Scout Armor Render.png',
    'M-105 坚定者': 'M-105 Stalwart Support Render.png',
    'MG-43 破碎机': 'MG-43 Machine Gun Support Render.png',
    'MG-206 重机枪': 'MG-206 Heavy Machine Gun Support Render.png',
    'LAS-98 激光炮': 'LAS-98 Laser Cannon Support Render.png',
    'LAS-99 类星体炮': 'LAS-99 Quasar Cannon Support Render.png',
    'ARC-3 电弧喷射器': 'ARC-3 Arc Thrower Support Render.png',
    'TX-41 消毒器': 'TX-41 Sterilizer Support Render.png',
    'CQC-30 眩晕警棍': 'CQC-30 Stun Baton Secondary Render.png',
    'CQC-19 眩晕长矛': 'CQC-19 Stun Lance Secondary Render.png',
    'EAT-17 火焰喷射器': 'EAT-17 Expendable Anti-Tank Support Render.png',
    'AC-8 自动炮': 'AC-8 Autocannon Backpack Support Render.png',
    'APW-1 反器材步枪': 'APW-1 Anti-Materiel Rifle Support Render.png',
    'MLS-4X 指挥官火箭发射器': 'MLS-4X Commando Support Render.png',
    'RS-422 轨道炮': 'RS-422 Railgun Support Render.png',
    'RL-77 空爆火箭发射器': 'RL-77 Airburst Rocket Launcher Backpack Support Render.png',
    'GP-20 最后通牒': 'GP-20 Ultimatum Secondary Render.png',
    'GP-31 榴弹手枪': 'GP-31 Grenade Pistol Secondary Render.png',
    'P-113 裁决': 'P-113 Verdict Secondary Render.png',
    'P-72 脆片机': 'P-72 Crisper Secondary Render.png',
    'P-11 刺激手枪': 'P-11 Stim Pistol Secondary Render.png',
    'SMG-37 防御者': 'SMG-37 Defender Primary Render.png',
    'SMG-72 敲击者': 'SMG-72 Pummeler Primary Render.png',
    'SMG-203 英勇无畏': 'SMG-203 Gallant Primary Render.png',
    'SMG-32 训斥者': 'SMG-32 Reprimand Primary Render.png',
    'SG-225 破坏者': 'SG-225 Breaker Primary Render.png',
    'SG-225IE 燃烧破坏者': 'SG-225IE Breaker Incendiary Primary Render.png',
    'SG-225SP 喷射破坏者': 'SG-225SP Breaker Spray&Pray Primary Render.png',
    'SG-451 炊具': 'SG-451 Cookout Primary Render.png',
    'SG-8P 等离子惩罚者': 'SG-8P Punisher Plasma Primary Render.png',
    'SG-8S 子弹发射器': 'SG-8S Slugger Primary Render.png',
    'SG-20 停滞者': 'SG-20 Halt Primary Render.png',
    'BR-14 裁决者': 'BR-14 Adjudicator Primary Render.png',
    'CB-9 爆炸弩': 'CB-9 Exploding Crossbow Primary Render.png',
    'JAR-5 统治者': 'JAR-5 Dominator Primary Render.png',
    'PLAS-1 焦土': 'PLAS-1 Scorcher Primary Render.png',
    'PLAS-101 净化者': 'PLAS-101 Purifier Primary Render.png',
    'LAS-16 镰刀': 'LAS-16 Sickle Primary Render.png',
    'LAS-5 大镰': 'LAS-5 Scythe Primary Render.png',
    'R-63 勤勉': 'R-63 Diligence Primary Render.png',
    'R-63CS 反狙击手': 'R-63CS Diligence Counter Sniper Primary Render.png',
    'AR-61 软化器': 'AR-61 Tenderizer Primary Render.png',
    'PLAS-15 忠诚者': 'PLAS-15 Loyalist Secondary Render.png',
    'LAS-7 匕首': 'LAS-7 Dagger Secondary Render.png',
    'G-6 破片弹': 'G-6 Frag Throwable Render.png',
    'G-12 高爆弹': 'G-12 High Explosive Throwable Render.png',
    'G-10 燃烧弹': 'G-10 Incendiary Throwable Render.png',
    'G-23 眩晕弹': 'G-23 Stun Throwable Render.png',
    'G-3 烟雾弹': 'G-3 Smoke Throwable Render.png',
    'G-123 铂热弹': 'G-123 Thermite Throwable Render.png',
    'G-16 冲击弹': 'G-16 Impact Throwable Render.png',
    'K-2 飞刀': 'K-2 Throwing Knife Throwable Render.png',
    'G-4 毒气榴弹': 'G-4 Gas Throwable Render.png',
    'G/SH-39 盾雷': 'G-SH-39 Shield Throwable Render.png',
    'MP-98 骑士': 'MP-98 Knight Primary Render.png',
    'R-2124 宪法': 'R-2124 Constitution Primary Render.png',
    'StA-52 突击步枪': 'StA-52 Assault Rifle Primary Render.png',
    'StA-11 冲锋枪': 'StA-11 SMG Primary Render.png',
    // CQC-42 Machete 的官方wiki图片名不同
    'CQC-42 Machete': 'CQC Machete-Scabbard Render.png',
    'CQC-42 砍刀': 'CQC Machete-Scabbard Render.png',
"""

    # 读取HTML
    html = HTML.read_text(encoding="utf-8")

    # 1. 替换 weaponImageMap
    # 匹配从 `const weaponImageMap = {` 到对应的 `};`
    weapon_pattern = r"(const weaponImageMap = \{)\n.*?(\n  \};)"
    weapon_replacement = r"\1\n" + weapon_js + extra_weapon_aliases + r"\2"
    new_html, w_count = re.subn(weapon_pattern, weapon_replacement, html, count=1, flags=re.DOTALL)
    if w_count == 0:
        print("ERROR: 未找到 weaponImageMap")
        return
    print(f"weaponImageMap 替换成功")

    # 2. 替换 stratagemImageMap
    strat_pattern = r"(const stratagemImageMap = \{)\n.*?(\n  \};)"
    strat_replacement = r"\1\n" + strat_js + r"\2"
    new_html, s_count = re.subn(strat_pattern, strat_replacement, new_html, count=1, flags=re.DOTALL)
    if s_count == 0:
        print("ERROR: 未找到 stratagemImageMap")
        return
    print(f"stratagemImageMap 替换成功")

    # 3. 添加 getAllArmors() 函数并修复护甲数据加载
    # 找到 getDefaultArmors 函数之前，添加 getAllArmors
    armor_func = """
  // 从 zh-stats 数据中提取所有护甲（修复护甲数据加载）
  function getAllArmors() {
    if (!gameData.armor) return getDefaultArmors();
    const allArmors = [];
    const armorTypeMap = { light: '轻型护甲', medium: '中型护甲', heavy: '重型护甲' };
    for (const [key, label] of Object.entries(armorTypeMap)) {
      if (gameData.armor[key] && Array.isArray(gameData.armor[key].items)) {
        gameData.armor[key].items.forEach(a => {
          allArmors.push({
            ...a,
            armorType: label,
            isSecondary: false
          });
        });
      }
    }
    return allArmors.length > 0 ? allArmors : getDefaultArmors();
  }

"""

    # 在 getDefaultArmors 函数前插入 getAllArmors
    new_html = new_html.replace(
        "  function getDefaultArmors() {",
        armor_func + "  function getDefaultArmors() {"
    )

    # 4. 修复护甲数据加载：使用 getAllArmors() 替代 gameData.armor?.armors
    new_html = new_html.replace(
        "const armors = gameData.armor?.armors || getDefaultArmors();",
        "const armors = getAllArmors();"
    )

    # 5. 修复 getArmorImagePath：让它也查 stratagemNameToImage（护甲图标可能在战备映射中）
    # 实际上 getArmorImagePath 已经使用 weaponNameToImage，而 weaponImageMap 已包含护甲映射
    # 无需额外修改

    # 保存
    HTML.write_text(new_html, encoding="utf-8")
    print(f"\nHTML 已更新: {HTML}")
    print(f"文件大小: {len(new_html)} 字节")

    # 验证
    w_map_count = new_html.count("Primary Render.png") + new_html.count("Secondary Render.png") + new_html.count("Throwable Render.png") + new_html.count("Armor Render.png") + new_html.count("Support Render.png") + new_html.count("Stratagem Icon Background.svg")
    print(f"映射中图片引用数: {w_map_count}")


if __name__ == "__main__":
    main()
