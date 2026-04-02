#!/usr/bin/env python3
"""
Pre-market report skeleton for a-share-trading-sop.

Current purpose:
- provide a deterministic output scaffold
- make cron integration easier
- allow future data-source injection without changing output shape
"""

from datetime import datetime
import json


def build_report():
    now = datetime.now().strftime('%Y-%m-%d %H:%M')
    data = {
        "time": now,
        "summary": "盘前框架已就绪，等待接入真实数据源。",
        "confirmed_facts": [
            "暂未接入实时行情/新闻数据",
            "当前输出为盘前分析骨架",
        ],
        "analysis": [
            "先看隔夜变量、主线预期、板块强弱、候选龙头。",
            "没有真实数据前，不输出具体买卖结论。",
        ],
        "watchlist": [
            {
                "name": "待接入",
                "code": "N/A",
                "reason": "等待真实数据后生成",
                "trigger": "接入实时数据",
                "invalidation": "无",
            }
        ],
        "action": [
            "优先接入可用数据源",
            "数据接通后再输出真实盘前观察池",
        ],
        "risks": [
            "无真实数据时，不能做具体交易判断",
        ],
    }
    return data


def render_text(data):
    lines = []
    lines.append("今日结果")
    lines.append(f"- {data['summary']}")
    lines.append("")
    lines.append("已确认事实")
    for item in data["confirmed_facts"]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("分析判断")
    for item in data["analysis"]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("今日观察池")
    for item in data["watchlist"]:
        lines.append(f"- {item['name']} {item['code']}：{item['reason']}；触发={item['trigger']}；失效={item['invalidation']}")
    lines.append("")
    lines.append("操作建议")
    for item in data["action"]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("风险点")
    for item in data["risks"]:
        lines.append(f"- {item}")
    return "\n".join(lines)


if __name__ == "__main__":
    report = build_report()
    print(render_text(report))
