import os
from zhipuai import ZhipuAI
from dotenv import load_dotenv

def simple_chat():
    load_dotenv()
    api_key = os.getenv('ZHIPU_API_KEY')
    model = os.getenv('ZHIPU_MODEL', 'glm-4-flash')
    
    print("-" * 50)
    print("智谱AI (GLM-4 Flash) 对话测试")
    print("-" * 50)
    
    if not api_key or "xxxx" in api_key:
        print("❌ 错误: 未配置有效的 ZHIPU_API_KEY")
        print("请在 .env 文件中填写完整的 API Key (不要包含 xxxx)")
        return

    client = ZhipuAI(api_key=api_key)
    
    print(f"使用模型: {model}")
    print("输入 'exit' 或 'quit' 退出。")
    
    while True:
        try:
            user_input = input("\n👤 你: ").strip()
            if not user_input: continue
            if user_input.lower() in ['exit', 'quit']: break
            
            print("\n🤖 智谱AI 处理中...", end='\r')
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "user", "content": user_input}
                ],
                stream=False
            )
            
            content = response.choices[0].message.content
            print(f"🤖 智谱AI: {content}")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"\n❌ 出错了: {str(e)}")

if __name__ == "__main__":
    simple_chat()
    print("\n已退出对话。")
