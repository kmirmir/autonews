from news_fetcher import fetch_articles
from summarizer import summarize
from slack_sender import send


def main():
    print("=== AI 뉴스레터 시작 ===")

    print("[1/3] 뉴스 수집 중...")
    articles = fetch_articles()
    print(f"      → {len(articles)}개 기사 수집 완료")

    if not articles:
        print("[WARN] 수집된 기사가 없습니다. 종료합니다.")
        return

    print("[2/3] Claude로 상위 5개 선정 및 요약 중...")
    top5 = summarize(articles)
    print(f"      → {len(top5)}개 선정 완료")

    print("[3/3] Slack 전송 중...")
    send(top5)

    print("=== 완료 ===")


if __name__ == "__main__":
    main()
