#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
武器/护甲/战备 Wiki 详情翻译脚本
将 wiki-details.json 中的英文使用提示和战斗指南翻译为中文
"""

import json
import os
import copy

# ==================== 翻译字典 ====================
# 格式: 原文英文 -> 中文翻译

TRANSLATIONS = {
    # ============ AR-23 Liberator ============
    ("AR-23 解放者", "armoryDescription"): "超级地球标准突击步枪，平衡了威力、射速和重量，是对抗小型目标的可靠武器。",
    ("AR-23 解放者", "procurement"): "所有新兵完成训练后即可获得解放者。",
    ("AR-23 解放者", "tacticalInfo", 0, "text"): "作为起始突击步枪，解放者能够在任何战场上对抗民主的敌人。",
    ("AR-23 解放者", "tacticalInfo", 0, "sub", 0): "尽管是起始装备，解放者的每秒伤害相当可观，后坐力较低，弹匣容量充裕。即使面对更先进的武器选项，它仍是称职的选择。",
    ("AR-23 解放者", "tacticalInfo", 1, "text"): "瞄准镜可调节以应对近距离到中距离战斗，提供25米、50米和100米的选项，让地狱潜水员能够精确命中目标。",
    ("AR-23 解放者", "tacticalInfo", 2, "text"): "射速可在半自动/全自动或三连发之间调节。近距离时，全自动模式可以用弹雨迅速压制敌人，而远距离时可使用连发或半自动模式精确命中远处敌人的弱点。",
    ("AR-23 解放者", "tacticalInfo", 3, "text"): "下挂手电筒可根据能见度条件进行调节。在自动模式下，手电筒仅在瞄准时开启，也可以设置为常亮或关闭。",
    ("AR-23 解放者", "tacticalInfo", 4, "text"): "瞄准时激光指示器激活，指向子弹落点。队友也能看到这条线，有助于命中目标，同时提醒队友避免跨越你的友军火线。",
    ("AR-23 解放者", "tacticalInfo", 5, "text"): "注意此武器只能穿透轻甲，这意味着它对抗诸如蜂巢守卫和毁灭者等装甲敌人时会比较吃力。这些敌人必须通过攻击其身体部位来消灭（蜂巢守卫的胸部和腹部，或毁灭者的头部、腰部和骨盆）。务必考虑搭配合适的副武器或支援武器来弥补解放者的低穿甲能力。",
    
    # ============ AR-23P Liberator Penetrator ============
    ("AR-23P 穿甲\"解放者\"", "armoryDescription"): "改装版解放者，配备瞄准镜并发射穿甲弹，帮助用户击杀装甲目标。",
    ("AR-23P 穿甲\"解放者\"", "procurement"): "穿甲解放者在「地狱潜水员动员」战争债券第6页解锁。",
    ("AR-23P 穿甲\"解放者\"", "tacticalInfo", 0, "text"): "作为标准解放者的平级替代品，穿甲解放者单发伤害更低，但拥有穿透装甲的能力。其默认瞄准镜也更强大，能在更远距离变焦。",
    ("AR-23P 穿甲\"解放者\"", "tacticalInfo", 0, "sub", 0): "此武器提供的穿甲能力使其对抗有装甲保护的敌人时伤害更高。标准解放者对装甲目标只能造成65%的伤害（约52点单发伤害，不含耐久度因素），而穿甲解放者能造成全额伤害，拥有15%的伤害优势。",
    ("AR-23P 穿甲\"解放者\"", "tacticalInfo", 0, "sub", 1): "穿透装甲能力的主要优势在于，它能够对标准解放者无法伤害的敌人身体部位造成伤害。例如，蜂巢守卫的头部和所有毁灭者变体的躯干对标准解放者的伤害免疫，但穿甲解放者可以伤害并击败它们。",
    ("AR-23P 穿甲\"解放者\"", "tacticalInfo", 1, "text"): "注意，对于无装甲敌人和身体部位，穿甲解放者的效果不如标准解放者，因为其穿甲弹的基础伤害更低。",
    ("AR-23P 穿甲\"解放者\"", "tacticalInfo", 1, "sub", 0): "标准解放者更高的基础伤害使其能以更少的射击击杀大多数中型敌人，如战士和潜行者。",
    ("AR-23P 穿甲\"解放者\"", "tacticalInfo", 1, "sub", 1): "机器人敌人的某些弱点也无法被穿甲，这意味着精确瞄准标准解放者仍能占优，比如瞄准毁灭者和狂战士的头部或腰部而非躯干。",
    
    # ============ AR-23C Liberator Concussive ============
    ("AR-23C 震荡\"解放者\"", "armoryDescription"): "改装版解放者，发射震荡弹，伤害较低但能使敌人眩晕。",
    ("AR-23C 震荡\"解放者\"", "procurement"): "震荡解放者在「钢铁老兵」高级战争债券第1页解锁。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 0, "text"): "震荡解放者的主要优势在于其震荡弹能对被击中的敌人造成强力眩晕和击退效果，可以阻止狂战士、阿尔法指挥官、潜行者和监督者等敌人的行动。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 0, "sub", 0): "只要敌人持续被此武器击中，它们就会保持眩晕状态，完全无法行动，任由队友处置。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 0, "sub", 1): "眩晕效果不会叠加，每次命中只会重置计时。因此建议控制射击节奏，以刻意的间隔命中目标，而不是盲目扫射。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 0, "sub", 2): "重复命中可以将目标向后推相当远的距离。这不仅对人群控制非常有用，还能将敌人推向燃烧地面、毒气云和爆炸桶等危险区域。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 1, "text"): "震荡解放者的另一个优势是默认配备弹鼓，与标准解放者默认使用的弹匣相比容量更大。这使它能够长时间维持对敌人的眩晕锁定。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 1, "sub", 0): "大容量弹鼓让震荡解放者能持续更长时间作战。这意味着可以在弹鼓耗尽期间锁定敌人，并保持阵位支援队友而无需担心装填。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 1, "sub", 1): "注意武器有限的弹鼓数量，尽量避免战术性装填。在装填前尽量耗尽弹鼓中的弹药。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 2, "text"): "与标准解放者不同，震荡解放者没有连发模式，默认仅配备红点瞄准镜。这意味着它在远距离会迅速失去精度，更适合中近距离作战。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 3, "text"): "与标准解放者相比，震荡解放者的主要缺点是由于射速大幅降低，伤害输出也较低。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 3, "sub", 0): "虽然单发伤害仅略低于标准解放者，但低射速进一步加剧了这一问题，导致它难以击杀单个敌人。因此，震荡解放者在对付人群时表现特别差，更作为一种锁定武器来使单个敌人瘫痪，防止其反击。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 3, "sub", 1): "它无法快速击杀目标的特点使震荡解放者更像一个\"支援主武器\"，将目标锁定在原地，让拥有真正火力的队友在其无助时击杀它们。",
    ("AR-23C 震荡\"解放者\"", "tacticalInfo", 4, "text"): "震荡解放者的一个特点是其子弹造成的持久伤害几乎是标准解放者的两倍。这使其在对抗轻甲但高耐久的敌人如巢指挥官、胆汁喷射者和潜行者时具有优势。",
    
    # ============ StA-52 Assault Rifle ============
    ("StA-52 突击步枪", "armoryDescription"): "大容量弹鼓突击步枪，擅长提供持续火力。由Stål Arms生产。",
    ("StA-52 突击步枪", "procurement"): "此武器在「正义的复仇者」传奇战争债券第1页解锁。此前在原跨界活动期间可在超级商店解锁。",
    ("StA-52 突击步枪", "tacticalInfo", 0, "text"): "StA-52在性能上平衡了AR-23解放者和AR-23A解放者卡宾枪，但默认弹匣容量比两者都大，这得益于其更大的弹鼓。尽管后坐力更高、射速更快，它仍然非常精准可控，使用短促受控的点射可以轻松击败较软的对手。",
    ("StA-52 突击步枪", "tacticalInfo", 0, "sub", 0): "尽管弹匣容量更大，StA-52只有6个备用弹匣（装备攻城就绪被动时为8个），总弹药量略少于解放者或卡宾枪。",
    ("StA-52 突击步枪", "tacticalInfo", 1, "text"): "由于仅具备轻甲穿透能力，StA-52非常适合搭配具有中或重甲穿透的副武器和支援武器。",
    ("StA-52 突击步枪", "tacticalInfo", 2, "text"): "与标准解放者不同，StA-52没有激光瞄准器，只有手电筒。它的手电筒与其他武器一样，可在自动、常亮和关闭之间切换。",
    ("StA-52 突击步枪", "tacticalInfo", 3, "text"): "StA-52的基本机械瞄具使其在远距离使用更困难，特别是它不像标准解放者那样可以调节距离。它也不能切换到连发模式，只有半自动和全自动模式。",
    
    # ============ AR-32 Pacifier ============
    ("AR-32 安抚者", "armoryDescription"): "大容量突击步枪，发射人道眩晕弹。关于致命事件的报告已被彻底否认。",
    ("AR-32 安抚者", "procurement"): "此武器在「法律之力」高级战争债券第1页解锁。",
    ("AR-32 安抚者", "tacticalInfo", 0, "text"): "此武器作为AR-23P穿甲解放者的平级替代品，以降低总体伤害为代价换取更高的射速和眩晕敌人的能力。",
    ("AR-32 安抚者", "tacticalInfo", 1, "text"): "安抚者的主要吸引力在于它能更快地眩晕敌人，代价是伤害值甚至低于SMG-72重锤的85点。尽管总伤害较低，它仍能穿透装甲，例如蜂巢守卫的头部。",
    ("AR-32 安抚者", "tacticalInfo", 1, "sub", 0): "较高的穿透值使得无需过于精准的射击也能对敌人造成伤害，让地狱潜水员能够暂时眩晕敌人以进行更精确的射击。",
    ("AR-32 安抚者", "tacticalInfo", 2, "text")": "由于弹匣容量小于平均水平、射速较高且无法安装更大的弹匣，地狱潜水员可能需要更频繁地装填才能击杀敌人。",
    ("AR-32 安抚者", "tacticalInfo", 2, "sub", 0): "必须谨慎选择交战时机以确保装填此武器时的安全。",
    ("AR-32 安抚者", "tacticalInfo", 2, "sub", 1): "使用带有攻城就绪或强化肩垫被动的护甲可以加快装填时间，实现更快击杀。",
    ("AR-32 安抚者", "tacticalInfo", 3, "text"): "由于眩晕（和震荡）武器更注重人群控制而非每秒伤害，建议搭配背包物品（如护卫犬无人机）或支援武器来提供DPS，以高效清除敌群。",
    ("AR-32 安抚者", "tacticalInfo", 3, "sub", 0): "眩晕武器的一个著名战术，包括SG-20停顿者和SMG-72重锤，是先用主武器眩晕敌人，再切换到更高伤害的副武器或支援武器来完成击杀。",
  }


def translate_entry(name, field, *args):
    """
    翻译指定条目。
    name: nameZh
    field: 字段名 (armoryDescription, procurement, tacticalInfo, acquisition, lore, passive)
    args: 对于 tacticalInfo, 索引位置 (tip_idx, sub_idx)；对于其他字段为空
    """
    if field == "tacticalInfo":
        tip_idx = args[0]
        sub_idx = args[1] if len(args) > 1 else None
        if sub_idx is not None:
            key = (name, field, tip_idx, "sub", sub_idx)
            return TRANSLATIONS.get(key, None)
        else:
            key = (name, field, tip_idx, "text")
            return TRANSLATIONS.get(key, None)
    else:
        key = (name, field)
        return TRANSLATIONS.get(key, None)


def process_file(filepath):
    """处理单个 wiki-details.json 文件"""
    print(f"处理文件: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    modified_count = 0
    
    # 处理 weapons 数组（包含武器和护甲）
    weapons = data.get('weapons', [])
    for item in weapons:
        name = item.get('nameZh', '')
        
        # 处理 armoryDescription
        if item.get('armoryDescription'):
            translated = translate_entry(name, 'armoryDescription')
            if translated:
                item['armoryDescription'] = translated
                modified_count += 1
        
        # 处理 tacticalInfo
        if item.get('tacticalInfo'):
            for i, tip in enumerate(item['tacticalInfo']):
                # text 字段
                if tip.get('text'):
                    translated = translate_entry(name, 'tacticalInfo', i)
                    if translated:
                        tip['text'] = translated
                        modified_count += 1
                
                # sub 数组
                if tip.get('sub'):
                    for j, sub_text in enumerate(tip['sub']):
                        translated = translate_entry(name, 'tacticalInfo', i, j)
                        if translated:
                            tip['sub'][j] = translated
                            modified_count += 1
        
        # 处理 procurement (武器)
        if item.get('procurement'):
            translated = translate_entry(name, 'procurement')
            if translated:
                item['procurement'] = translated
                modified_count += 1
        
        # 处理 acquisition (护甲)
        if item.get('acquisition'):
            translated = translate_entry(name, 'acquisition')
            if translated:
                item['acquisition'] = translated
                modified_count += 1
    
    # 处理 stratagems 数组
    stratagems = data.get('stratagems', [])
    for item in stratagems:
        name = item.get('nameZh', '')
        
        # 处理 armoryDescription
        if item.get('armoryDescription'):
            translated = translate_entry(name, 'armoryDescription')
            if translated:
                item['armoryDescription'] = translated
                modified_count += 1
        
        # 处理 tacticalInfo
        if item.get('tacticalInfo'):
            for i, tip in enumerate(item['tacticalInfo']):
                # text 字段
                if tip.get('text'):
                    translated = translate_entry(name, 'tacticalInfo', i)
                    if translated:
                        tip['text'] = translated
                        modified_count += 1
                
                # sub 数组
                if tip.get('sub'):
                    for j, sub_text in enumerate(tip['sub']):
                        translated = translate_entry(name, 'tacticalInfo', i, j)
                        if translated:
                            tip['sub'][j] = translated
                            modified_count += 1
        
        # 处理 procurement
        if item.get('procurement'):
            translated = translate_entry(name, 'procurement')
            if translated:
                item['procurement'] = translated
                modified_count += 1
    
    # 写回文件
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"  完成，修改了 {modified_count} 处翻译")


if __name__ == '__main__':
    base_dir = r'd:\Trae work\超级地球真理部'
    
    files = [
        os.path.join(base_dir, 'wiki-data', 'wiki-details.json'),
        os.path.join(base_dir, 'zh-stats', 'wiki-details.json'),
    ]
    
    for filepath in files:
        if os.path.exists(filepath):
            process_file(filepath)
        else:
            print(f"文件不存在: {filepath}")
    
    print("\n翻译完成！")