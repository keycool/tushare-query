import os
from typing import List, Dict, Any, Optional
from zhipuai import ZhipuAI
from dotenv import load_dotenv

class ZhipuHelper:
    """智谱AI API 助手 (GLM-4 Flash)"""
    
    def __init__(self):
        """初始化连接"""
        load_dotenv()
        self.api_key = os.getenv('ZHIPU_API_KEY')
        self.model = os.getenv('ZHIPU_MODEL', 'glm-4-flash')
        
        if not self.api_key:
            print("⚠️ 警告: 未在.env中找到ZHIPU_API_KEY")
            self.client = None
        else:
            self.client = ZhipuAI(api_key=self.api_key)
            
    def chat(self, prompt: str, system_prompt: str = "你是一个资深的金融量化交易专家。") -> str:
        """简单的对话接口"""
        if not self.client:
            return "错误: 请先配置 ZHIPU_API_KEY"
            
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ],
                stream=False
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"API 调用失败: {str(e)}"

    def generate_strategy_logic(self, strategy_name: str) -> str:
        """根据策略名称生成逻辑说明"""
        prompts = {
            "三低一高": "请详细说明可转债'三低一高'(低价格、低溢价率、低评级、高换手)轮动策略的量化逻辑，并给出初版的Python筛选逻辑。",
            "动量波项": "请详细说明'行业ETF动量-波动率择时策略'的逻辑，包括如何计算动量指标和波动率阈值。",
            "网格交易": "请详细说明'改进型网格交易策略'的优化点，例如如何动态调整网格间距和基准价。"
        }
        
        prompt = prompts.get(strategy_name, f"请详细说明'{strategy_name}'策略的量化逻辑。")
        return self.chat(prompt)

if __name__ == "__main__":
    # 测试连接
    helper = ZhipuHelper()
    if helper.client:
        print("正在测试 GLM-4 Flash 连接...")
        res = helper.chat("你好，请简要介绍一下你自己。")
        print(f"回复内容: {res}")
    else:
        print("请配置 API Key 后再进行测试。")
