import os
import json
import anthropic
from config import TOP_N

# 5개 선정 기준 (Claude에게 전달하는 기준)
SELECTION_CRITERIA = """
다음 기준으로 가장 중요한 뉴스 {top_n}개를 선정해줘:

【선정 기준 - 우선순위 순】
1. 산업 파급력: 기업/연구기관의 신규 모델 출시, 중요 기술 발표, 투자/인수합병
2. 기술 혁신성: 기존 한계를 넘는 새로운 연구 결과, 벤치마크 달성, 논문
3. 실용성: 일반 사용자/기업이 바로 활용 가능한 제품/서비스 출시
4. 사회적 영향: AI 규제, 윤리, 안전성 관련 정책/사건
5. 시의성: 최신 이슈일수록 우선 (오래된 배경 기사 제외)

【제외 기준】
- 단순 루머나 추측성 기사
- 동일 사건의 중복 보도 (대표 1개만 선택)
- AI와 직접 관련 없는 일반 테크 뉴스
"""

SYSTEM_PROMPT = """당신은 AI 업계 전문 뉴스 큐레이터입니다.
매일 아침 AI 관련 최신 뉴스를 분석하여 한국어로 요약해드립니다.
독자는 AI 업계에 관심 있는 IT 전문가입니다."""


def summarize(articles: list[dict]) -> list[dict]:
    if not articles:
        return []

    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    articles_text = "\n\n".join([
        f"[{i+1}] 출처: {a['source']}\n제목: {a['title']}\n요약: {a['description']}\nURL: {a['url']}"
        for i, a in enumerate(articles)
    ])

    criteria = SELECTION_CRITERIA.format(top_n=TOP_N)

    user_prompt = f"""아래는 오늘 수집된 AI 관련 뉴스 {len(articles)}개입니다.

{criteria}

=== 뉴스 목록 ===
{articles_text}

=== 출력 형식 ===
반드시 아래 JSON 배열 형식으로만 응답해줘. 다른 텍스트 없이 JSON만:
[
  {{
    "rank": 1,
    "title": "한국어로 번역된 제목",
    "summary": "3문장 이내 핵심 요약. 무엇이 발표/변경되었는지, 왜 중요한지, 어떤 영향이 있는지.",
    "why_important": "10단어 이내로 선정 이유",
    "url": "원문 URL",
    "source": "출처명"
  }}
]"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2000,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_prompt}],
    )

    raw = response.content[0].text.strip()

    # JSON 파싱 (코드블록 감싸진 경우 처리)
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]

    return json.loads(raw.strip())
