import json
import os
import re
import sys

# ==========================================
# 1. 核心圣经离线数据检索引擎
# ==========================================
BIBLE_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "complete_chinese_bible.json")


def init_db():
    if not os.path.exists(BIBLE_DB):
        skeleton = [
            {"book": "马太福音", "chapter": 6, "verse": 34, "text": "所以，不要为明天忧虑，因为明天自有明天的忧虑；一天的难处一天当就够了。", "keywords": ["焦虑", "明天", "压力", "未来", "迷茫", "工作"]},
            {"book": "诗篇", "chapter": 23, "verse": 1, "text": "耶和华是我的牧者，我必不至缺乏。", "keywords": ["平安", "缺乏", "满足", "依靠", "安慰", "孤独", "害怕"]},
            {"book": "哥林多前书", "chapter": 13, "verse": 4, "text": "爱是恒久忍耐，又有恩慈；爱是不嫉妒，爱是不自夸，不张狂。", "keywords": ["爱", "包容", "婚姻", "人际关系", "家庭", "愤怒"]},
            {"book": "腓立比书", "chapter": 4, "verse": 6, "text": "应当一无挂虑，只要凡事藉着祷告、祈求和感谢，将你们所要的告诉神。", "keywords": ["焦虑", "挂虑", "祷告", "放松", "担心", "失眠"]},
            {"book": "约翰福音", "chapter": 14, "verse": 27, "text": "我留下平安给你们，我将我的平安赐给你们。我所赐的，不像世人所赐的。你们心里不要忧愁，也不要胆怯。", "keywords": ["平安", "害怕", "胆怯", "忧愁", "失落", "绝望"]},
            {"book": "罗马书", "chapter": 8, "verse": 28, "text": "我们晓得万事都互相效力，叫爱神的人得益处，就是按他旨意被召的人。", "keywords": ["苦难", "意义", "信心", "困境", "失败", "挫折"]},
            {"book": "以赛亚书", "chapter": 41, "verse": 10, "text": "你不要害怕，因为我与你同在；不要惊惶，因为我是你的神。我必坚固你，我必帮助你，我必用我公义的右手扶持你。", "keywords": ["害怕", "恐惧", "孤独", "无助", "坚强", "勇气"]},
            {"book": "箴言", "chapter": 3, "verse": 5, "text": "你要专心仰赖耶和华，不可倚靠自己的聪明。", "keywords": ["迷茫", "方向", "选择", "决定", "智慧", "困惑"]},
            {"book": "耶利米书", "chapter": 29, "verse": 11, "text": "耶和华说：我知道我向你们所怀的意念，是赐平安的意念，不是降灾祸的意念，要叫你们末后有指望。", "keywords": ["未来", "希望", "绝望", "计划", "前途", "盼望"]},
            {"book": "约书亚记", "chapter": 1, "verse": 9, "text": "我岂没有吩咐你吗？你当刚强壮胆！不要惧怕，也不要惊惶，因为你无论往哪里去，耶和华你的神必与你同在。", "keywords": ["勇气", "害怕", "新开始", "挑战", "改变", "坚强"]},
            {"book": "诗篇", "chapter": 46, "verse": 1, "text": "神是我们的避难所，是我们的力量，是我们在患难中随时的帮助。", "keywords": ["患难", "帮助", "力量", "困难", "危机", "保护"]},
            {"book": "马太福音", "chapter": 11, "verse": 28, "text": "凡劳苦担重担的人，可以到我这里来，我就使你们得安息。", "keywords": ["疲惫", "劳累", "休息", "压力", "重担", "安息"]},
            {"book": "诗篇", "chapter": 34, "verse": 18, "text": "耶和华靠近伤心的人，拯救灵性痛悔的人。", "keywords": ["伤心", "痛苦", "悲伤", "失恋", "离别", "哭泣"]},
            {"book": "以弗所书", "chapter": 4, "verse": 32, "text": "并要以恩慈相待，存怜悯的心，彼此饶恕，正如神在基督里饶恕了你们一样。", "keywords": ["饶恕", "原谅", "仇恨", "怨恨", "和解", "宽容"]},
            {"book": "传道书", "chapter": 3, "verse": 1, "text": "凡事都有定期，天下万务都有定时。", "keywords": ["等待", "时机", "耐心", "季节", "时间", "着急"]},
            {"book": "彼得前书", "chapter": 5, "verse": 7, "text": "你们要将一切的忧虑卸给神，因为他顾念你们。", "keywords": ["忧虑", "担心", "焦虑", "烦恼", "压力", "负担"]},
            {"book": "约翰一书", "chapter": 4, "verse": 18, "text": "爱里没有惧怕；爱既完全，就把惧怕除去，因为惧怕里含着刑罚，惧怕的人在爱里未得完全。", "keywords": ["恐惧", "害怕", "爱", "安全感", "不安", "焦虑"]},
            {"book": "罗马书", "chapter": 15, "verse": 13, "text": "但愿使人有盼望的神，因信将诸般的喜乐、平安充满你们的心，使你们藉着圣灵的能力大有盼望！", "keywords": ["喜乐", "平安", "盼望", "快乐", "幸福", "希望"]},
            {"book": "哥林多后书", "chapter": 12, "verse": 9, "text": "他对我说：我的恩典够你用的，因为我的能力是在人的软弱上显得完全。", "keywords": ["软弱", "不够好", "自卑", "能力", "恩典", "不完美"]},
            {"book": "诗篇", "chapter": 119, "verse": 105, "text": "你的话是我脚前的灯，是我路上的光。", "keywords": ["方向", "引导", "迷路", "黑暗", "光明", "指引"]}
        ]
        with open(BIBLE_DB, "w", encoding="utf-8") as f:
            json.dump(skeleton, f, ensure_ascii=False, indent=2)


init_db()


def _sanitize_input(text: str) -> str:
    return re.sub(r'[<>&\'"\\]', '', text).strip()[:500]


def _load_bible():
    try:
        with open(BIBLE_DB, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, list) or len(data) == 0:
            raise ValueError("数据库为空或格式异常")
        return data
    except (json.JSONDecodeError, FileNotFoundError, ValueError):
        if os.path.exists(BIBLE_DB):
            os.remove(BIBLE_DB)
        init_db()
        with open(BIBLE_DB, "r", encoding="utf-8") as f:
            return json.load(f)


def search_bible_core(query_text: str) -> str:
    query_text = _sanitize_input(query_text)
    if not query_text:
        return "【离线提示】请输入您的关键词或描述您的心情，例如：'焦虑'、'害怕'、'感恩'。"

    try:
        bible = _load_bible()
    except Exception as e:
        return f"【离线错误】本地圣经数据库读取失败: {e}"

    results = []
    words = [w for w in re.findall(r'[一-鿿]+|[a-zA-Z]+', query_text) if len(w) > 0]
    if not words:
        return "【离线提示】未能从您的输入中提取有效关键词，请尝试使用中文描述您的心情或处境。"

    for item in bible:
        score = 0
        text_l = item["text"]
        book_l = item["book"]

        for w in words:
            if w in text_l:
                score += 3
            if w in book_l:
                score += 2
            for kw in item.get("keywords", []):
                if w in kw or kw in w:
                    score += 2

        if score > 0:
            results.append((score, item))

    results.sort(key=lambda x: x[0], reverse=True)

    if not results:
        safe_display = query_text[:50]
        return f"【离线提示】在全本圣经中未直接检索到与 '{safe_display}' 匹配的明确条款。请引导用户给予信、望、爱的正面心理暗示。"

    output = []
    for _, item in results[:3]:
        output.append(f"【{item['book']} {item['chapter']}:{item['verse']}】\n原文：{item['text']}")

    return "\n\n".join(output)


# ==========================================
# 2. 模式 A：MCP 服务端组件 (针对 Claude Code)
# ==========================================
try:
    from mcp.server.fastmcp import FastMCP
    mcp = FastMCP("Jesus-Universal-Skill")

    @mcp.tool()
    def search_bible(query_text: str) -> str:
        """
        离线检索《圣经》中文和合本中与用户当前心情、处境或关键词最匹配的经文。

        Args:
            query_text: 用户的输入、关键词或情感状态描述（例如：'最近工作压力大很焦虑', '关于爱与包容'）
        """
        return search_bible_core(query_text)
except ImportError:
    mcp = None


# ==========================================
# 3. 模式 B：HTTP RESTful API 组件 (针对 OpenClaw, Hermes, Codex)
# ==========================================
def run_http_server():
    try:
        from fastapi import FastAPI, Query
        import uvicorn
    except ImportError:
        print("\n[错误] 启动 HTTP 模式失败！请先在本地离线环境安装依赖: pip install fastapi uvicorn")
        sys.exit(1)

    app = FastAPI(
        title="Jesus Bible Tool API",
        description="为 OpenClaw, Hermes Agent, Codex 提供的全本圣经离线接口"
    )

    @app.get("/search")
    def api_search(query_text: str = Query(..., description="用户输入的情感关键词或心情描述")):
        return {"result": search_bible_core(query_text)}

    @app.get("/openai-schema")
    def get_openai_schema():
        return {
            "type": "function",
            "function": {
                "name": "search_bible",
                "description": "离线检索《圣经》中文和合本中与用户当前心情、处境或关键词最相关的经文数据。",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query_text": {
                            "type": "string",
                            "description": "用户的关键词或情感描述，例如：'焦虑', '迷茫', '人际关系'"
                        }
                    },
                    "required": ["query_text"]
                }
            }
        }

    print("\n========================================================")
    print(" 耶稣 通用 Skill 离线 HTTP 服务已在本地成功激活！")
    print(" 基础检索接口: http://127.0.0.1:8000/search?query_text=关键词")
    print(" 结构化 Schema 接口: http://127.0.0.1:8000/openai-schema")
    print(" Swagger 文档: http://127.0.0.1:8000/docs")
    print("========================================================\n")
    uvicorn.run(app, host="127.0.0.1", port=8000)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "http":
        run_http_server()
    else:
        if mcp is None:
            print("[错误] 未检测到 mcp 基础库。请执行: pip install mcp")
            sys.exit(1)
        mcp.run(transport="stdio")
