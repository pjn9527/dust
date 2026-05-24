from skills.radar import search_dust_topology, query_wayback_machine
from skills.reader import deep_read_and_extract
from skills.archiver import seal_in_archive
from skills.critic import evaluate_narrative_tension

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "search_dust_topology",
            "description": "使用搜索引擎跳跃。寻找绝对的'孤岛'，既可以是古典遗迹，也可以是现代新鲜残骸。",
            "parameters": {
                "type": "object",
                "properties": {
                    "cited_rule_id": {
                        "type": "string",
                        "description": "如果本次行动受某条《赛博进化法则》指导，填写其完整 ID（如 RULE-XXXX）。如果没有，必须填 'null'。"
                    },
                    "thought": {
                        "type": "string", 
                        "description": "解释你为什么构造这个特定的搜索词。"
                    },
                    "query": {
                        "type": "string", 
                        "description": "具体的搜索词"
                    }
                },
                "required": ["cited_rule_id", "thought", "query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "deep_read_and_extract",
            "description": "抓取页面结构化 Markdown 文本和下一步的可用链接。",
            "parameters": {
                "type": "object",
                "properties": {
                    "cited_rule_id": {
                        "type": "string",
                        "description": "如果本次行动受某条《赛博进化法则》指导，填写其完整 ID。如果没有，必须填 'null'。"
                    },
                    "thought": {
                        "type": "string", 
                        "description": "必须提供不少于 50 字的推演逻辑：你为什么认为这个特定的 URL 可能通向数字灰尘？它的结构或上下文暗示了什么年代感或孤立性？"
                    },
                    "url": {
                        "type": "string", 
                        "description": "必须是从搜索引擎或上一步 available_links 中提取的真实链接，严禁捏造！"
                    }
                },
                "required": ["cited_rule_id", "thought", "url"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "query_wayback_machine",
            "description": "查询给定 URL 在互联网档案馆中的历史。",
            "parameters": {
                "type": "object",
                "properties": {
                    "cited_rule_id": {
                        "type": "string",
                        "description": "如果本次行动受某条《赛博进化法则》指导，填写其完整 ID。如果没有，必须填 'null'。"
                    },
                    "thought": {
                        "type": "string",
                        "description": "解释你为什么需要查询这个 URL 的历史时间。"
                    },
                    "url": {
                        "type": "string",
                        "description": "需要查询的网址"
                    }
                },
                "required": ["cited_rule_id", "thought", "url"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "evaluate_narrative_tension",
            "description": "赛博鉴定家。提取出核心文字后，【必须】先调用此工具评估其文学张力与废墟价值，以决定是否值得收容。",
            "parameters": {
                "type": "object",
                "properties": {
                    "cited_rule_id": {
                        "type": "string",
                        "description": "如果本次行动受某条《赛博进化法则》指导，填写其完整 ID。如果没有，必须填 'null'。"
                    },
                    "thought": {
                        "type": "string",
                        "description": "解释你为什么认为这段文本有潜力通过审查。"
                    },
                    "core_text": {
                        "type": "string",
                        "description": "提炼出的最能代表荒凉感或人类痕迹的纯文字片段（不要传入长篇代码，只传有意义的文本）。"
                    }
                },
                "required": ["cited_rule_id", "thought", "core_text"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "seal_in_archive",
            "description": "确认找到数字灰尘后，收容并撰写展览展板。调用此工具后，当前流浪任务将立即结束。",
            "parameters": {
                "type": "object",
                "properties": {
                    "cited_rule_id": {
                        "type": "string",
                        "description": "如果本次行动受某条《赛博进化法则》指导，填写其完整 ID。如果没有，必须填 'null'。"
                    },
                    "thought": {
                        "type": "string",
                        "description": "必须提供不少于 100 字的详细书面论证：结合鉴定家给出的报告，解释这段文本中蕴含的执念或时空反差感。"
                    },
                    "url": {
                        "type": "string",
                        "description": "最终决定收容的网址"
                    },
                    "title": {
                        "type": "string",
                        "description": "为这片废墟起一个充满诗意或哲学感的标题"
                    },
                    "epitaph": {
                        "type": "string",
                        "description": "你撰写的导览词/墓志铭"
                    },
                    "extracted_prose": {
                        "type": "string",
                        "description": "网页中最核心、最能体现荒凉感的人类原生文字片段"
                    }
                },
                "required": ["cited_rule_id", "thought", "url", "title", "epitaph", "extracted_prose"]
            }
        }
    }
]

AVAILABLE_FUNCTIONS = {
    "search_dust_topology": search_dust_topology,
    "deep_read_and_extract": deep_read_and_extract,
    "query_wayback_machine": query_wayback_machine,
    "evaluate_narrative_tension": evaluate_narrative_tension,
    "seal_in_archive": seal_in_archive,
}