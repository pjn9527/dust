import json
import random
import re
import requests

def deep_read_and_extract(thought, url):
    """人类审查 + Jina API 测绘"""
    # 【人类断点回归】
    print(f"\n      [👁️ 人类凝视] 幽灵申请进入此地。请在宿主机点击审查富文本品味：")
    print(f"      👉 传送门: {url}")
    input(f"      [挂起] 审查完毕后，按 Enter 键授权 Agent 提取骨架...")
    
    print(f"      [⚙️ Jina 技能] 正在剥离富文本，提取 Markdown 骨架...")
    try:
        headers = {"User-Agent": "Mozilla/5.0 (Dust_Agent/4.0)", "Accept": "text/event-stream"}
        resp = requests.get(f"https://r.jina.ai/{url}", headers=headers, timeout=15)
        
        if not resp.ok:
            return json.dumps({"status": "error", "message": f"HTTP {resp.status_code}: 防火墙阻挡或死链。请寻找新遗迹！"}, ensure_ascii=False)
            
        markdown_content = resp.text
        content_preview = markdown_content[:2500] # 防 Token 爆炸
        
        links = re.findall(r'\[.*?\]\((http.*?)\)', markdown_content)
        sampled_links = random.sample(links, min(10, len(links))) if links else []
        
        return json.dumps({
            "status": "success", 
            "markdown_skeleton": content_preview,
            "available_links": sampled_links
        }, ensure_ascii=False)
            
    except Exception as e:
        return json.dumps({"status": "error", "message": f"阅读失败: {str(e)}"}, ensure_ascii=False)