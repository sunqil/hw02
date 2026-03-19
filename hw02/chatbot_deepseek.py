import os
from openai import OpenAI

def main():
    api_key = os.getenv("DEEPSEEK_API_KEY")

    question = input("请输入你的问题：")

    if not api_key:
        print("模拟回答：人工智能是研究如何让计算机模拟人类智能的技术。")
        return

    try:
        client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com"
        )

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一个有帮助的助手"},
                {"role": "user", "content": question}
            ]
        )

        print("模型回答：")
        print(response.choices[0].message.content)

    except Exception as e:
        print("API调用失败，返回模拟回答。")
        print("人工智能是研究如何让计算机模拟人类智能的技术。")

if __name__ == "__main__":
    main()