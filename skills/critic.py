import json
from openai import OpenAI
import config

def evaluate_narrative_tension(thought, core_text):
    """认知技能：对文本进行叙事张力和废墟美学审查"""
    print(f"\n      [🧐 赛博鉴定家] 正在对提取的残卷进行极其严苛的文本张力审查...")
    
    # 启动独立的审批大模型
    client = OpenAI(api_key=config.API_KEY, base_url=config.BASE_URL)

    eval_prompt = f"""
        你是一个极其冷酷、挑剔的“赛博废墟鉴定家”。你需要评估以下网页文本片段的“遗迹价值”。
        
        【审美与否决标准】
        1. 绝对否决平庸：类似 "My First Blog"、"Hello World"、系统默认占位符、无病呻吟的通用废话。价值为 0。
        2. 寻找叙事张力：必须包含具体的主观情感、未完成的执念、时间流逝带来的强烈反差感，或是面对虚无时的挣扎与疏离感。
        3. 识别伪装与噪音：严厉甄别学术研究、复古致敬或数字考古博客。不要把“讨论废墟的文章”当成“废墟本身”。

        【待鉴定文本】
        {core_text}

        请强制进行深度思考，并返回以下严格的 JSON 格式：
        {{
            "narrative_analysis": "分析文本的叙事主体是谁？他们在表达什么？是否有伪装成远古遗迹的现代学术/介绍性口吻？",
            "human_trace_evaluation": "评估文本中是否包含真实、孤立、具有悲剧感或疏离感的人类情感残留，或是仅为没有灵魂的机器生成内容/占位符。",
            "score": 0到100之间的整数,
            "is_qualified": true/false (仅当 score 大于 80 且确认不是讨论废墟的现代文章时为 true)
        }}
        """
    
    try:
        response = client.chat.completions.create(
            model=config.MODEL_NAME,
            messages=[{"role": "user", "content": eval_prompt}],
            temperature=0.1,
            response_format={"type": "json_object"} # 强制大模型输出 JSON 格式
        )
        
        result = json.loads(response.choices[0].message.content)
        is_qualified = result.get("is_qualified", False)
        score = result.get("score", 0)
                
        verdict = "🟢 准予收容" if is_qualified else "🔴 拒绝收容 (退回流浪)"
        print(f"      [📋 鉴定报告] 得分: {score}/100 | 结论: {verdict}")
        print(f"      [🔍 叙事结构剖析] {result.get('narrative_analysis', '无')}")
        print(f"      [🩸 人类痕迹评估] {result.get('human_trace_evaluation', '无')}")
        
        return json.dumps({
            "status": "success",
            "evaluation": result
        }, ensure_ascii=False)
        
    except Exception as e:
        return json.dumps({"status": "error", "message": f"鉴定系统故障: {str(e)}"}, ensure_ascii=False)