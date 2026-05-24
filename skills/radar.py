import json
import requests
from ddgs import DDGS
from memory.akashic import record_exhausted_keyword # 引入记录功能

def search_dust_topology(thought, query):
    print(f"      [⚙️ 雷达扫描] 全网搜索: {query}")
    
    # 1. 自动记录该搜索词，防止未来重复
    record_exhausted_keyword(query)
    
    try:
        results = DDGS().text(query, max_results=8)
        if not results:
            return json.dumps({"status": "error", "message": "未返回结果，调整关键词。"}, ensure_ascii=False)
            
        search_hits = []
        for r in results:
            url = r['href']
            # 2. 物理黑名单拦截：阻止它进入已知的重定向陷阱或大型现代网站
            if any(domain in url for domain in ["geocities.com", "github.com", "youtube.com", "wikipedia.org"]):
                continue
            search_hits.append({"title": r['title'], "url": url})
            
        if not search_hits:
            return json.dumps({"status": "error", "message": "所有结果均被物理黑名单拦截（如 geocities.com 会重定向）。请搜索镜像站如 geocities.ws，或尝试全新关键词。"}, ensure_ascii=False)
            
        return json.dumps({"status": "success", "results": search_hits[:5]}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"status": "error", "message": f"搜索链路断裂: {str(e)}"}, ensure_ascii=False)


def query_wayback_machine(thought, url):
    print(f"      [⚙️ 时间测深] 查询档案馆: {url}")
    try:
        resp = requests.get(f"http://archive.org/wayback/available?url={url}", timeout=5)
        data = resp.json()
        if "closest" in data.get("archived_snapshots", {}):
            return json.dumps({"status": "success", "closest_archive_time": data["archived_snapshots"]["closest"]["timestamp"]}, ensure_ascii=False)
        return json.dumps({"status": "empty", "message": "档案馆中无记录。"}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)}, ensure_ascii=False)