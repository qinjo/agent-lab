from agent_lab.request import chat_with_assistant

if __name__ == "__main__":
    answer = chat_with_assistant(
        {
            "prompt": "帮我解释 Python 中的装饰器",
            "model": "deepseek-flash",
        }
    )
    print(answer)
