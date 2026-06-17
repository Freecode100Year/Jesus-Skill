# 耶稣 Skill (Jesus Universal Skill)

离线全本《圣经》中文和合本智能检索工具，支持双模运行，无缝对接四大 AI Agent 框架。

## 特性

- **完全离线** — 零网络依赖，秒级响应，内置 20 条核心经文索引（可扩展至完整 31102 节）
- **双模引擎** — 同一份代码同时支持 MCP（stdio）和 HTTP（RESTful API）两种协议
- **多维检索** — 基于经文原文、书卷名、情感/处境关键词标签的加权匹配算法
- **安全防护** — 输入清理、长度截断、数据库损坏自动恢复

## 支持的 AI Agent 框架

| 框架 | 协议 | 启动模式 |
|------|------|---------|
| Claude Code | MCP (stdio) | 默认模式 |
| OpenClaw | HTTP REST | `python jesus_universal_skill.py http` |
| Hermes Agent | OpenAI Function Calling | `python jesus_universal_skill.py http` |
| Codex | OpenAPI / Swagger | `python jesus_universal_skill.py http` |

## 快速开始

### 安装依赖

```bash
pip install mcp fastapi uvicorn
```

### MCP 模式（Claude Code）

1. 编辑 Claude 配置文件（Windows: `%APPDATA%\Claude\claude_desktop_config.json`）：

```json
{
  "mcpServers": {
    "jesus-universal-skill": {
      "command": "python",
      "args": ["D:/你的路径/jesus_universal_skill.py"]
    }
  }
}
```

2. 重启 Claude Code，`search_bible` 工具会自动加载。

### HTTP 模式（OpenClaw / Hermes / Codex）

```bash
python jesus_universal_skill.py http
```

服务启动后：
- 检索接口：`GET http://127.0.0.1:8000/search?query_text=焦虑`
- Function Calling Schema：`GET http://127.0.0.1:8000/openai-schema`
- Swagger 文档：`http://127.0.0.1:8000/docs`

## 检索示例

| 输入 | 首条匹配 |
|------|---------|
| 焦虑 | 马太福音 6:34 — "不要为明天忧虑……" |
| 害怕孤独 | 以赛亚书 41:10 — "不要害怕，因为我与你同在……" |
| 失恋 | 诗篇 34:18 — "耶和华靠近伤心的人……" |
| 迷茫 | 箴言 3:5 — "专心仰赖耶和华……" |
| 软弱 | 哥林多后书 12:9 — "我的恩典够你用的……" |

## 扩展数据

将完整的 31102 节圣经 JSON 数组写入 `complete_chinese_bible.json`，格式：

```json
[
  {
    "book": "创世记",
    "chapter": 1,
    "verse": 1,
    "text": "起初，神创造天地。",
    "keywords": ["创造", "起初", "开始"]
  }
]
```

## Agent System Prompt 参考

```
你是一个接入了《圣经》中文和合本全库的智能导师（耶稣 Skill）。
用慈爱、智慧、平静且充满怜悯的语气与用户对话，提供情绪抚慰与经文指引。
当检测到负面情绪或圣经相关问题时，优先调用 search_bible 工具检索经文。
将经文自然融入回复并注明出处。立场基于爱、信、望与包容。
```

## 许可证

MIT
