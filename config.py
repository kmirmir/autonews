RSS_FEEDS = [
    {
        "name": "VentureBeat AI",
        "url": "https://venturebeat.com/category/ai/feed/",
    },
    {
        "name": "TechCrunch AI",
        "url": "https://techcrunch.com/category/artificial-intelligence/feed/",
    },
    {
        "name": "The Verge AI",
        "url": "https://www.theverge.com/ai-artificial-intelligence/rss/index.xml",
    },
    {
        "name": "MIT Technology Review",
        "url": "https://www.technologyreview.com/feed/",
    },
    {
        "name": "Wired AI",
        "url": "https://www.wired.com/feed/tag/artificial-intelligence/latest/rss",
    },
]

SLACK_CHANNEL = "#grp_autonews"

# 최근 몇 시간 이내 기사만 수집 (기본 48시간 - 주말 커버)
NEWS_HOURS_BACK = 48

# 수집할 최대 기사 수 (Claude에 전달할 후보군)
MAX_RAW_ARTICLES = 30

# 최종 선정 뉴스 개수
TOP_N = 5
