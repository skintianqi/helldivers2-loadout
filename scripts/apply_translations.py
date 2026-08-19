#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Wiki详情翻译处理器
读取 translations.json 并应用到 wiki-details.json 文件

使用方法: python apply_translations.py
"""

import json
import os
import sys


def apply_translations(filepath, translations):
    """将翻译应用到指定文件"""
    print(f"处理: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    modified = 0
    
    # 处理 weapons 数组（包含武器和护甲）
    for item in data.get('weapons', []):
        name_zh = item.get('nameZh', '')
        if name_zh not in translations:
            continue
        
        trans = translations[name_zh]
        
        # armoryDescription
        if 'armoryDescription' in trans:
            item['armoryDescription'] = trans['armoryDescription']
            modified += 1
        
        # procurement (武器) 或 acquisition (护甲)
        if 'procurement' in trans:
            item['procurement'] = trans['procurement']
            modified += 1
        if 'acquisition' in trans:
            item['acquisition'] = trans['acquisition']
            modified += 1
        
        # tacticalInfo
        if 'tacticalInfo' in trans:
            item['tacticalInfo'] = trans['tacticalInfo']
            modified += 1
    
    # 处理 armors 数组
    for item in data.get('armors', []):
        name_zh = item.get('nameZh', '')
        if name_zh not in translations:
            continue
        
        trans = translations[name_zh]
        
        # armoryDescription
        if 'armoryDescription' in trans:
            item['armoryDescription'] = trans['armoryDescription']
            modified += 1
        
        # acquisition (护甲)
        if 'acquisition' in trans:
            item['acquisition'] = trans['acquisition']
            modified += 1
        
        # lore
        if 'lore' in trans:
            item['lore'] = trans['lore']
            modified += 1
    
    # 处理 stratagems 数组
    for item in data.get('stratagems', []):
        name_zh = item.get('nameZh', '')
        if name_zh not in translations:
            continue
        
        trans = translations[name_zh]
        
        # armoryDescription
        if 'armoryDescription' in trans:
            item['armoryDescription'] = trans['armoryDescription']
            modified += 1
        
        # procurement
        if 'procurement' in trans:
            item['procurement'] = trans['procurement']
            modified += 1
        
        # tacticalInfo
        if 'tacticalInfo' in trans:
            item['tacticalInfo'] = trans['tacticalInfo']
            modified += 1
    
    # 写回文件
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"  完成，修改了 {modified} 处")
    return modified


def main():
    base_dir = r'd:\Trae work\超级地球真理部'
    
    # 加载翻译
    trans_path = os.path.join(base_dir, 'scripts', 'translations.json')
    with open(trans_path, 'r', encoding='utf-8') as f:
        translations = json.load(f)
    
    print(f"已加载 {len(translations)} 个条目翻译")
    
    files = [
        os.path.join(base_dir, 'wiki-data', 'wiki-details.json'),
        os.path.join(base_dir, 'zh-stats', 'wiki-details.json'),
    ]
    
    total = 0
    for filepath in files:
        if os.path.exists(filepath):
            total += apply_translations(filepath, translations)
        else:
            print(f"文件不存在: {filepath}")
    
    print(f"\n总计修改了 {total} 处翻译。")


if __name__ == '__main__':
    main()