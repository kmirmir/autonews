import os
import requests
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
RANK_EMOJI = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣"]


def send(top5: list[dict]) -> None:
    webhook_url = os.environ["SLACK_WEBHOOK_URL"]
    today = datetime.now(KST).strftime("%Y-%m-%d")

    blocks = [
        {
            "type": "header",
            "text": {
                "type": "plain_text",
                "text": f"📰 오늘의 AI 뉴스 — {today}",
            },
        },
        {"type": "divider"},
    ]

    for item in top5:
        rank = item.get("rank", 1) - 1
        emoji = RANK_EMOJI[rank] if rank < len(RANK_EMOJI) else "🔹"

        blocks.append({
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": (
                    f"{emoji} *{item['title']}*\n"
                    f"{item['summary']}\n"
                    f"💡 _{item.get('why_important', '')}_ | 📌 {item.get('source', '')} | <{item['url']}|원문 보기>"
                ),
            },
        })
        blocks.append({"type": "divider"})

    blocks.append({
        "type": "context",
        "elements": [
            {
                "type": "mrkdwn",
                "text": "🤖 Powered by Claude Sonnet | Sources: VentureBeat · TechCrunch · The Verge · MIT TR · Wired",
            }
        ],
    })

    resp = requests.post(
        webhook_url,
        json={"blocks": blocks},
        timeout=10,
    )
    resp.raise_for_status()
    print(f"[OK] Slack 전송 완료 ({resp.status_code})")
