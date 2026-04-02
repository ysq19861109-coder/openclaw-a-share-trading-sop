#!/usr/bin/env python3
"""
Post-market review skeleton for a-share-trading-sop.

Current purpose:
- provide a stable review template
- make end-of-day workflow deterministic
"""

from datetime import datetime


def build_report():
    now = datetime.now().strftime('%Y-%m-%d %H:%M')
    data = {
        "time": now,
        "summary": "收盘复盘框架已就绪，等待接入真实市场数据。",
        "confirmed_facts": [
            "暂未接入指数、涨跌停、板块和个股实时收盘数据",
            "当前输出为收盘复盘骨架",
        ],
        "analysis": [
            "收盘后应先看主线，再看情绪，再看龙头，再推导明日重点。",
            "没有真实数据前，不输出具体主线判断。",
        ],
        "tomorrow": [
            "接入真实市场结构数据后，输出明日主看方向",
            "补充龙头、梯队和风险主题判断",
        ],
        "actions": [
            "优先打通收盘后可读取的数据源",
            "让复盘结果直接服务明日观察池",
        ],
    }
    return data


def render_text(data):
    lines = []
    lines.append("核心结论")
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
    lines.append("明日影响")
    for item in data["tomorrow"]:
        lines.append(f"- {item}")
    lines.append("")
    lines.append("操作建议")
    for item in data["actions"]:
        lines.append(f"- {item}")
    return "\n".join(lines)


if __name__ == "__main__":
    report = build_report()
    print(render_text(report))
