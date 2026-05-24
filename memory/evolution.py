import os
import json
import uuid

RULES_FILE = "evolution_rules.json"

def load_all_rules():
    """读取基因库中的所有规则（包含已淘汰的）"""
    if not os.path.exists(RULES_FILE):
        return []
    try:
        with open(RULES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []

def get_active_rules():
    """只返回生效中的规则，供给主 Agent 洗脑用"""
    rules = load_all_rules()
    return [r for r in rules if r.get("status") == "active"]

def process_audit_and_evolution(audit_list, new_rule_text):
    """
    核心进化机制：结算分数与熔断淘汰。
    被验尸官调用的核心接口。
    """
    rules = load_all_rules()

    # 1. 结算旧法则的得分 (Reward & Penalty)
    for audit in audit_list:
        rule_id = audit.get("rule_id")
        # 确保拿到的是整数分数增减（如 10, -20）
        adjustment = int(audit.get("adjustment", 0)) 

        for r in rules:
            if r["id"] == rule_id:
                r["confidence_score"] += adjustment
                print(f"      [⚖️ 规则审计] {rule_id} 积分调整: {adjustment} -> 当前置信度: {r['confidence_score']}")
                
                # 【免疫排异触发】：一旦置信度跌破 20 分，立刻打入冷宫
                if r["confidence_score"] < 20 and r["status"] == "active":
                    r["status"] = "deprecated"
                    print(f"      [💥 基因熔断] 规则 {rule_id} 被判定为恶性突变/无效合并，已从主脑中物理切除！")
                break

    # 2. 注入新法则 (如果有的话)
    if new_rule_text and len(new_rule_text) > 5:
        new_id = f"RULE-{str(uuid.uuid4())[:4].upper()}"
        new_rule = {
            "id": new_id,
            "content": new_rule_text,
            "confidence_score": 50, # 新规则初始信誉分为 50
            "status": "active"
        }
        rules.append(new_rule)
        print(f"      [🧬 提取新基因] [{new_id}] {new_rule_text}")

    # 3. 固化到硬盘
    with open(RULES_FILE, "w", encoding="utf-8") as f:
        json.dump(rules, f, ensure_ascii=False, indent=2)