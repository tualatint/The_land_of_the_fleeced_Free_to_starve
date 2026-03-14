# -*- coding: utf-8 -*-
"""
工具函数模块
"""
import os
import json


def clear_screen():
    """清屏"""
    os.system('cls' if os.name == 'nt' else 'clear')


def load_json_file(file_path):
    """加载 JSON 文件"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"警告：文件未找到 - {file_path}")
        return {}
    except json.JSONDecodeError as e:
        print(f"错误：JSON 解析失败 - {file_path}: {e}")
        return {}


def save_json_file(file_path, data):
    """保存 JSON 文件"""
    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"错误：保存文件失败 - {file_path}: {e}")
        return False


def get_data_path(filename):
    """获取数据文件路径"""
    from config import DATA_DIR
    return os.path.join(DATA_DIR, filename)


def format_time(seconds):
    """格式化时间"""
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    if hours > 0:
        return f"{hours}h {minutes}m {seconds}s"
    elif minutes > 0:
        return f"{minutes}m {seconds}s"
    else:
        return f"{seconds}s"


def clamp_value(value, min_val, max_val):
    """限制值在范围内"""
    return max(min_val, min(max_val, value))


def weighted_random_choice(choices, weights):
    """加权随机选择"""
    import random
    total = sum(weights)
    rand = random.uniform(0, total)
    upto = 0
    for choice, weight in zip(choices, weights):
        if upto + weight >= rand:
            return choice
        upto += weight
    return choices[-1]  # fallback
