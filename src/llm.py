from typing import Iterable, List, Dict
from openai import OpenAI


def stream_chat(messages: List[Dict[str, str]], model: str, temperature: float) -> Iterable[str]:
    client = OpenAI()
    stream = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        stream=True,
    )
    for chunk in stream:
        delta = chunk.choices[0].delta
        content = delta.content if delta else None
        if content:
            yield content
