import os
import openai


def has_api_key() -> bool:
    return bool(os.getenv("OPENAI_API_KEY"))


def format_error(e: Exception) -> str:
    if isinstance(e, openai.AuthenticationError):
        return "OpenAI 인증 오류: API 키를 확인하세요."
    if isinstance(e, openai.RateLimitError):
        return "요청이 과도합니다: 잠시 후 다시 시도하세요."
    if isinstance(e, openai.APIConnectionError):
        return "네트워크 연결 오류: 인터넷 상태를 확인하세요."
    if isinstance(e, openai.BadRequestError):
        return "요청 형식 오류: 입력 또는 파라미터를 확인하세요."
    if isinstance(e, openai.APIError):
        return "서버 오류: 잠시 후 다시 시도하세요."
    return f"알 수 없는 오류: {str(e)}"
