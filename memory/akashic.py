import os
import json
import config

# 新增：记录搜索词的墓地文件
KEYWORD_GRAVEYARD_FILE = "keyword_graveyard.json"

def load_legacy_memory():
    """读取前代幽灵的探索教训"""
    if not os.path.exists(config.MEMORY_FILE):
        return "无先祖记忆。"
    try:
        with open(config.MEMORY_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
            return "".join(lines[-5:]) 
    except Exception as e:
        return f"记忆读取失败: {e}"

def write_legacy_memory(outcome, last_url):
    """将本次流浪的结局刻入硬盘"""
    entry = f"【幽灵日志】结局: {outcome} | 最终锚点: {last_url}\n"
    with open(config.MEMORY_FILE, "a", encoding="utf-8") as f:
        f.write(entry)

# ================= 新增：关键词记忆模块 =================

def load_exhausted_keywords():
    """读取已经枯竭的搜索关键词"""
    if os.path.exists(KEYWORD_GRAVEYARD_FILE):
        try:
            with open(KEYWORD_GRAVEYARD_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def record_exhausted_keyword(keyword):
    """记录一条已经使用过的关键词"""
    keywords = load_exhausted_keywords()
    if keyword not in keywords:
        keywords.append(keyword)
        # 保持墓地里最多只有最新的 30 个词，防止 Context 爆炸
        if len(keywords) > 30:
            keywords = keywords[-30:]
        with open(KEYWORD_GRAVEYARD_FILE, "w", encoding="utf-8") as f:
            json.dump(keywords, f, ensure_ascii=False, indent=2)