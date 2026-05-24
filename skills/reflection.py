import json
from openai import OpenAI
import config
from memory.evolution import process_audit_and_evolution, get_active_rules

def conduct_post_mortem(trajectory):
    """赛博验尸与规则审计"""
    print(f"\n      [🪦 赛博验尸官] 侦察兵已阵亡。正在提取黑匣子，准备清算规则池...")
    
    # 格式化当前生效的法则，供审计参考
    active_rules = get_active_rules()
    rules_context = "\n".join([f"[{r['id']}] (当前置信度: {r['confidence_score']}) {r['content']}" for r in active_rules])
    if not rules_context:
        rules_context = "暂无生效规则。"

    # 提取飞行轨迹
    trajectory_log = ""
    for step in trajectory:
        trajectory_log += f"步数 {step['step']} | 动作: {step['action']}\n"
        trajectory_log += f"援引规则: {step.get('cited_rule_id', '无')}\n"
        trajectory_log += f"独白: {step['thought']}\n"
        trajectory_log += f"结果截取: {str(step['result'])[:200]}...\n"
        trajectory_log += "-" * 30 + "\n"

    client = OpenAI(api_key=config.API_KEY, base_url=config.BASE_URL)

    reflection_prompt = f"""
    你是一个负责分析 AI 代理失败记录的“架构师”与“法则审计员”。
    
    【当前生效的进化法则】
    {rules_context}
    
    【代理的死亡轨迹（寿命耗尽未达成目标）】
    {trajectory_log}
    
    【你的双重任务】
    任务 1：审计现存法则（Rule Audit）。
    观察代理的轨迹，它是否因为严格遵守了某条现存法则，反而导致了死亡或陷入死胡同（例如过度限缩范围导致找不到网页）？
    - 如果某条规则导致了负面结果（无效合并），请给予扣分（如 -10 到 -30）。
    - 如果代理无视了某条优秀规则导致失败，或者某条规则确实帮它避开了陷阱，给予加分（+5 到 +10）。
    
    任务 2：提炼新法则（New Rule）。
    基于本次死因，提出【一条】不超过 50 字的实操法则。如果不需要新法则，留空。

    【输出纪律】请严格返回 JSON：
    {{
        "rule_audit": [
            {{"rule_id": "RULE-XXXX", "adjustment": -20, "reason": "该规则限制太死，导致代理不敢点击任何链接"}}
        ],
        "new_rule": "你的新法则内容"
    }}
    """
    
    try:
        response = client.chat.completions.create(
            model=config.MODEL_NAME,
            messages=[{"role": "user", "content": reflection_prompt}],
            temperature=0.2,
            response_format={"type": "json_object"}
        )
        
        result = json.loads(response.choices[0].message.content)
        audit_list = result.get("rule_audit", [])
        new_rule = result.get("new_rule", "")
        
        # 移交底层引擎进行分数结算与淘汰
        process_audit_and_evolution(audit_list, new_rule)
            
    except Exception as e:
        print(f"      [!] 审计系统故障: {e}")