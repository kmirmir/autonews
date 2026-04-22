import feedparser
from datetime import datetime, timezone, timedelta
from config import RSS_FEEDS, NEWS_HOURS_BACK, MAX_RAW_ARTICLES


def fetch_articles() -> list[dict]:
    cutoff = datetime.now(timezone.utc) - timedelta(hours=NEWS_HOURS_BACK)
    articles = []

    for feed_info in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_info["url"])
            for entry in feed.entries:
                published = _parse_date(entry)
                if published and published < cutoff:
                    continue

                articles.append({
                    "source": feed_info["name"],
                    "title": entry.get("title", "").strip(),
                    "url": entry.get("link", ""),
                    "description": _clean_text(entry.get("summary", "")),
                    "published": published.isoformat() if published else "",
                })
        except Exception as e:
            print(f"[WARN] {feed_info['name']} 수집 실패: {e}")

    # 최신순 정렬 후 상위 MAX_RAW_ARTICLES개 반환
    articles.sort(key=lambda x: x["published"], reverse=True)
    return articles[:MAX_RAW_ARTICLES]


def _parse_date(entry) -> datetime | None:
    for attr in ("published_parsed", "updated_parsed"):
        t = getattr(entry, attr, None)
        if t:
            try:
                return datetime(*t[:6], tzinfo=timezone.utc)
            except Exception:
                pass
    return None


def _clean_text(text: str) -> str:
    import re
    text = re.sub(r"<[^>]+>", "", text)   # HTML 태그 제거
    text = re.sub(r"\s+", " ", text)
    return text.strip()[:500]              # 500자 이내로 자르기
