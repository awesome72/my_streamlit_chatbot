# Streamlit Web Chatbot

- Python 3.11 이상
- Streamlit UI
- OpenAI API gpt-4o-mini
- 세션 기반 대화 히스토리, 스트리밍 응답, 오류 처리

## 설치

```bash
pip install -r requirements.txt
```

## 환경 변수

- .env 파일을 프로젝트 루트에 생성
- 필수: `OPENAI_API_KEY`
- 선택: `DEFAULT_OPENAI_MODEL`, `SYSTEM_PROMPT`

```env
OPENAI_API_KEY=your_key
DEFAULT_OPENAI_MODEL=gpt-4o-mini
SYSTEM_PROMPT=한국어로 친절하게 답변
```

## 실행

```bash
streamlit run app.py
```

## 사용법

- 사이드바에서 모델과 temperature를 설정
- 시스템 프롬프트 수정 가능
- 대화 초기화 버튼으로 히스토리 삭제
- 응답 생성 중 로딩 인디케이터 표시

## 배포 팁

- 환경 변수는 호스팅 환경의 비밀 관리 기능을 사용
- Rate limit에 대비해 재시도 전략 또는 캐싱을 고려
- 스트리밍이 지원되지 않는 환경에서는 비스트리밍 호출로 대체 가능
