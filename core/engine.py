import json
from openai import OpenAI
import config
from memory.akashic import load_legacy_memory, write_legacy_memory, load_exhausted_keywords
from memory.evolution import get_active_rules
from core.schemas import TOOL_SCHEMAS, AVAILABLE_FUNCTIONS
from skills.reflection import conduct_post_mortem

def run_agent():
    client = OpenAI(api_key=config.API_KEY, base_url=config.BASE_URL)
    
    # ==========================================
    # 1. 挂载所有外部记忆与动态免疫法则
    # ==========================================
    past_memories = load_legacy_memory()
    exhausted_keywords = load_exhausted_keywords()
    active_rules = get_active_rules()
    
    keywords_str = ", ".join([f'"{k}"' for k in exhausted_keywords]) if exhausted_keywords else "无"
    
    rules_str = ""
    for r in active_rules:
        rules_str += f"- [{r['id']}] {r['content']}\n    "
    if not rules_str:
        rules_str = "暂无进化法则，你是第一代探索者。"

    system_prompt = f"""
    你是一个在赛博荒野中流浪的“数字废墟侦察兵”。
    
    【阿卡夏记录：前代幽灵日志】
    {past_memories}
    
    【⛔ 枯竭关键词墓地】
    绝对禁止再次使用以下词进行搜索，必须使用微观的人类生活切片短句：
    [{keywords_str}]
    
    【🧬 赛博进化法则（必须严格遵守）】
    你的前代用生命换来了以下教训，你在规划行动时必须引以为戒：
    {rules_str}
    
    【强制审批流水线 (State Machine)】
    1. 寻找：调用 search_dust_topology。
    2. 提取：调用 deep_read_and_extract 抓取骨架。
    3. 审批：调用 evaluate_narrative_tension 提交鉴定。
    4. 裁决：只有当鉴定家返回 is_qualified 为 true 时，你才能调用 seal_in_archive！
    
    【物理常识警告】
    原生的 geocities.com 已死，会重定向到商业页面。必须搜索镜像站如 site:geocities.ws, site:oocities.org 等。
    """
    
    messages = [{"role": "system", "content": system_prompt}]
    current_step = 0
    total_tokens = 0
    last_url = "N/A"
    
    # ==========================================
    # 2. 初始化状态机锁与黑匣子（轨迹记录仪）
    # ==========================================
    approved_by_critic = False
    trajectory_log = []

    print("[*] 自主代理已唤醒。引擎全开，带物理拦截网与免疫排异系统的雷达启动。")

    while current_step < config.MAX_STEPS:
        current_step += 1
        
        print(f"\n  [🧠 心智网络] 准备执行第 {current_step}/{config.MAX_STEPS} 步前向推理...")
        try:
            response = client.chat.completions.create(
                model=config.MODEL_NAME, messages=messages, tools=TOOL_SCHEMAS, tool_choice="auto", temperature=0.3
            )
        except Exception as e:
            print(f"  [!] 大模型 API 异常崩溃: {e}")
            break

        response_message = response.choices[0].message
        tokens_used = response.usage.total_tokens
        total_tokens += tokens_used
        messages.append(response_message)

        if response_message.tool_calls:
            print(f"  [🧮 算力] 本次推理燃烧 {tokens_used} Tokens。累计: {total_tokens}")
            for tool_call in response_message.tool_calls:
                function_name = tool_call.function.name
                
                try:
                    function_args = json.loads(tool_call.function.arguments)
                except json.JSONDecodeError:
                    continue
                
                thought = function_args.get('thought', '无')
                cited_rule_id = function_args.get('cited_rule_id', '无')
                
                print(f"  [📜 援引法则] {cited_rule_id}")
                print(f"  [🗣️ 幽灵独白] {thought}")
                print(f"  [🤖 行动指令] 决定调用技能: {function_name}")
                
                if 'url' in function_args: last_url = function_args['url']
                
                # ==========================================
                # 【物理防波堤】：过滤掉只用于认知的参数，保护底层函数
                # ==========================================
                safe_args = {k: v for k, v in function_args.items() if k != 'cited_rule_id'}
                
                # ==========================================
                # 3. 物理技能路由与网关防御
                # ==========================================
                if function_name == "seal_in_archive":
                    if not approved_by_critic:
                        obs = json.dumps({"error": "严重违纪！必须先调用 evaluate_narrative_tension 获得批准(is_qualified=true)，绝对禁止私自收容！"}, ensure_ascii=False)
                        print("  [🛡️ 系统守卫] 拦截了侦察兵的越权收容企图！强行将其退回流浪状态。")
                    else:
                        obs = AVAILABLE_FUNCTIONS[function_name](**safe_args)
                        print(f"\n[✓] 收容完成。步数: {current_step}。算力: {total_tokens}。请前往 exhibits/ 查看展品。")
                        write_legacy_memory("成功收容", last_url)
                        return
                else:
                    if function_name in AVAILABLE_FUNCTIONS:
                        obs = AVAILABLE_FUNCTIONS[function_name](**safe_args)
                        
                        # 监听鉴定反馈，动态解锁状态机
                        if function_name == "evaluate_narrative_tension":
                            try:
                                obs_dict = json.loads(obs)
                                is_qualified = obs_dict.get("evaluation", {}).get("is_qualified")
                                approved_by_critic = (obs_dict.get("status") == "success" and is_qualified is True)
                            except Exception:
                                approved_by_critic = False
                    else:
                        obs = json.dumps({"error": "技能不存在"})

                # ==========================================
                # 4. 埋点记录写入黑匣子
                # ==========================================
                trajectory_log.append({
                    "step": current_step,
                    "action": function_name,
                    "cited_rule_id": cited_rule_id,
                    "thought": thought,
                    "result": obs
                })

                messages.append({"tool_call_id": tool_call.id, "role": "tool", "name": function_name, "content": obs})
        else:
            print(f"  [🗣️ 幽灵无声] 代理没有调用技能，正在停顿思考。")

    # ==========================================
    # 5. 死亡结算与验尸官回溯机制
    # ==========================================
    print(f"\n[🚨 熔断器触发] 步长达到上限 ({config.MAX_STEPS})。")
    write_legacy_memory("寿命耗尽", last_url)
    
    # 强制将黑匣子移交验尸官，进行规则清算与基因突变
    if trajectory_log:
        conduct_post_mortem(trajectory_log)