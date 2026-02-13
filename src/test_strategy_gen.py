import sys
import os
sys.path.append(os.getcwd())
from src.utils.zhipu_helper import ZhipuHelper

def get_strategy_details():
    helper = ZhipuHelper()
    
    print("🚀 正在请求智谱AI (GLM-4 Flash) 生成 '三低一高' 策略逻辑...")
    
    system_prompt = """你是一个资深的金融量化交易专家，擅长 A 股和可转债策略。
你的任务是根据用户的需求，提供专业、可落地的算法逻辑。输出格式要求清晰，包含：
1. 策略核心逻辑
2. 筛选因子定义（结合 TuShare 接口）
3. 示例代码片段（Python/Pandas）
4. 风险控制建议"""

    user_prompt = """请详细设计可转债'三低一高'轮动策略。
三低：低价格、低溢价率、低评级（例如 A+ 及以下）。
一高：高换手率。
要求结合 TuShare 数据接口（如 cb_basic, cb_daily）进行说明。"""

    response = helper.chat(user_prompt, system_prompt)
    
    print("\n" + "="*50)
    print("智谱AI 策略分析结果已保存至 strategy_draft.txt")
    print("="*50 + "\n")
    
    with open("strategy_draft.txt", "w", encoding="utf-8") as f:
        f.write(response)

if __name__ == "__main__":
    get_strategy_details()
