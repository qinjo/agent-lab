import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.environ.get("DEEPSEEK_API_KEY")

if not api_key:
    raise ValueError("请先配置 DEEPSEEK_API_KEY 环境变量")

# 1. 初始化客户端：整个程序复用一个 client
client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com",
)

DEFAULT_OPTIONS = {
    "model": "deepseek-flash",
    "stream": False,
    "reasoning_effort": "high",
    "thinking": {"type": "enabled"},
    "prompt": "Hello",
    "system_prompt": "You are a helpful assistant",
}


# 2. 封装对话函数
def chat_with_assistant(options):
    options = options or {}

    # 外部配置覆盖默认配置
    config = {**DEFAULT_OPTIONS, **options}

    response = client.chat.completions.create(
        model=config["model"],
        messages=[
            {"role": "system", "content": config["system_prompt"]},
            {"role": "user", "content": config["prompt"]},
        ],
        stream=config["stream"],
        reasoning_effort=config["reasoning_effort"],
        extra_body={"thinking": config["thinking"]},
    )
    return response.choices[0].message.content or ""


if __name__ == "__main__":
    response = chat_with_assistant()
    print(response)
