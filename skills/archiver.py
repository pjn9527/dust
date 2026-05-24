import json
import os
import re
from datetime import datetime
from playwright.sync_api import sync_playwright
import config

def seal_in_archive(thought, url, title, epitaph, extracted_prose):
    """终点快照：延迟触发的 Playwright 截图，生成展览馆 Markdown"""
    print(f"\n      [📸 赛博拍立得] 盖棺定论！正在后台启动 Chromium 拍摄网页全景...")
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_title = re.sub(r'[\\/*?:"<>|]', "", title).replace(" ", "_")
    image_filename = f"snapshot_{safe_title}_{timestamp}.png"
    image_path = os.path.join(config.EXHIBITS_DIR, image_filename)
    markdown_path = os.path.join(config.EXHIBITS_DIR, f"exhibit_{safe_title}_{timestamp}.md")
    
    screenshot_success = False
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=15000, wait_until="domcontentloaded")
            page.screenshot(path=image_path, full_page=True)
            browser.close()
            screenshot_success = True
            print(f"      [✓] 快照冲洗完成: {image_filename}")
    except Exception as e:
        print(f"      [!] 快照拍摄失败 (页面物理结构极不稳定): {e}")

    date_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    image_markdown = f"![废墟快照](./{image_filename})" if screenshot_success else "> *[快照冲洗失败：该遗迹物理状态已崩溃]*"
    
    # 采用括号级联拼接，彻底规避三引号混排导致的截断与缩进报错
    entry = (
        f"# {title}\n\n"
        f"* **收容时间**: {date_str}\n"
        f"* **拓扑坐标**: [{url}]({url})\n\n"
        f"### 遗容快照\n"
        f"{image_markdown}\n\n"
        f"### 机器策展人墓志铭\n"
        f"> {epitaph}\n\n"
        f"### 提取的遗迹残卷 (原生 Prose)\n"
        f"```text\n"
        f"{extracted_prose}\n"
        f"```\n"
        f"---\n"
    )

    with open(markdown_path, "w", encoding="utf-8") as f:
        f.write(entry)
        
    return json.dumps({"status": "success", "message": "档案与快照已封存。"}, ensure_ascii=False)