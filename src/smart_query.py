"""
TuShare智能查询助手
结合本地知识库和在线文档查询
"""

import os
import sys
from typing import List, Dict, Optional
from dotenv import load_dotenv

# 添加父目录到路径
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.api_helper import TushareAPIHelper

class SmartQueryAssistant:
    """智能查询助手"""
    
    def __init__(self):
        """初始化助手"""
        self.api_helper = TushareAPIHelper()
        load_dotenv()
        self.token = os.getenv('TUSHARE_TOKEN', '')
        
    def interactive_search(self):
        """交互式搜索界面"""
        print("=" * 70)
        print(" " * 20 + "TuShare智能查询助手")
        print("=" * 70)
        print("\n🎯 快速开始:")
        print("  输入关键词搜索API，例如: '日线'、'财务'、'可转债'")
        print("\n📖 官方文档: https://tushare.pro/document/2")
        print("🔑 获取Token: https://tushare.pro/register")
        
        if not self.token or self.token == 'your_tushare_token_here':
            print("\n⚠️  警告: 未检测到有效的TUSHARE_TOKEN")
            print("   请在.env文件中配置你的Token")
        else:
            print(f"\n✅ Token已配置: {self.token[:10]}...")
        
        print("=" * 70)
        print("\n💡 可用命令:")
        print("  • 直接输入关键词 - 搜索相关API")
        print("  • info <API名> - 查看详细信息")
        print("  • code <API名> - 生成代码模板")
        print("  • list - 查看所有API")
        print("  • help - 显示帮助")
        print("  • exit - 退出")
        print("=" * 70)
        
        while True:
            try:
                user_input = input("\n🔍 请输入查询 > ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() == 'exit':
                    print("\n👋 再见！")
                    break
                
                elif user_input.lower() == 'help':
                    self._show_help()
                
                elif user_input.lower() == 'list':
                    self._list_all_apis()
                
                elif user_input.lower().startswith('info '):
                    api_name = user_input[5:].strip()
                    self._show_api_info(api_name)
                
                elif user_input.lower().startswith('code '):
                    api_name = user_input[5:].strip()
                    self._generate_code(api_name)
                
                else:
                    # 默认搜索
                    self._search_apis(user_input)
            
            except KeyboardInterrupt:
                print("\n\n👋 再见！")
                break
            except Exception as e:
                print(f"\n❌ 发生错误: {str(e)}")
    
    def _search_apis(self, keyword: str):
        """搜索API"""
        results = self.api_helper.search_api(keyword)
        
        if not results:
            print(f"\n❌ 未找到包含 '{keyword}' 的API")
            print("\n💡 建议:")
            print("  • 尝试使用其他关键词")
            print("  • 使用 'list' 命令查看所有可用API")
            print("  • 访问官方文档: https://tushare.pro/document/2")
            return
        
        print(f"\n✅ 找到 {len(results)} 个相关API:\n")
        
        for idx, api in enumerate(results, 1):
            print(f"【{idx}】{api['api_name']} - {api['name']}")
            print(f"    分类: {api['category']}")
            print(f"    说明: {api['description']}")
            print(f"    文档: {api['doc_url']}")
            
            if idx < len(results):
                print()
        
        # 如果只有一个结果，询问是否查看详情
        if len(results) == 1:
            print(f"\n💡 提示: 使用 'info {results[0]['api_name']}' 查看详细信息")
    
    def _show_api_info(self, api_name: str):
        """显示API详细信息"""
        info = self.api_helper.get_api_info(api_name)
        
        if not info:
            print(f"\n❌ 未找到API: {api_name}")
            return
        
        print(f"\n{'=' * 70}")
        print(f"API名称: {info['api_name']}")
        print(f"中文名: {info['name']}")
        print(f"分类: {info['category']}")
        print(f"{'=' * 70}")
        
        print(f"\n📝 说明:")
        print(f"  {info['description']}")
        
        print(f"\n📥 输入参数:")
        for param in info['input_params']:
            print(f"  • {param}")
        
        print(f"\n📤 输出字段 (部分):")
        for field in info['output_fields'][:8]:
            print(f"  • {field}")
        if len(info['output_fields']) > 8:
            print(f"  ... 还有 {len(info['output_fields']) - 8} 个字段")
        
        print(f"\n💻 示例代码:")
        print("```python")
        print(f"{info['example']}")
        print("```")
        
        print(f"\n📖 官方文档: {info['doc_url']}")
        print(f"\n💡 提示: 使用 'code {api_name}' 生成完整代码模板")
    
    def _generate_code(self, api_name: str):
        """生成代码模板"""
        info = self.api_helper.get_api_info(api_name)
        
        if not info:
            print(f"\n❌ 未找到API: {api_name}")
            return
        
        print(f"\n{'=' * 70}")
        print(f"代码模板: {info['name']} ({api_name})")
        print(f"{'=' * 70}")
        
        # 生成完整代码
        token_value = self.token if self.token and self.token != 'your_tushare_token_here' else 'your_token_here'
        
        code = f"""# {info['name']}
# 文档: {info['doc_url']}
# 功能: {info['description']}

import tushare as ts
import pandas as pd

# 设置token
ts.set_token('{token_value}')
pro = ts.pro_api()

# 调用接口
df = {info['example']}

# 查看数据
print("数据形状:", df.shape)
print("\\n前5行数据:")
print(df.head())

# 查看列名
print("\\n可用字段:", df.columns.tolist())

# 数据信息
print("\\n数据信息:")
print(df.info())
"""
        
        print("\n```python")
        print(code)
        print("```")
        
        # 询问是否保存
        print(f"\n💡 提示: 可以将代码复制到Jupyter Notebook中运行")
    
    def _list_all_apis(self):
        """列出所有API"""
        apis = self.api_helper.list_all_apis()
        
        print(f"\n{'=' * 70}")
        print("所有可用API接口")
        print(f"{'=' * 70}\n")
        
        for category, api_list in apis.items():
            print(f"【{category}】")
            for api in api_list:
                api_info = self.api_helper.get_api_info(api)
                print(f"  • {api:<20} - {api_info['name']}")
            print()
    
    def _show_help(self):
        """显示帮助信息"""
        print(f"\n{'=' * 70}")
        print("帮助信息")
        print(f"{'=' * 70}\n")
        
        print("🔍 搜索API:")
        print("  直接输入关键词，例如:")
        print("    > 日线")
        print("    > 财务")
        print("    > 可转债\n")
        
        print("📖 查看详细信息:")
        print("  info <API名称>，例如:")
        print("    > info daily")
        print("    > info income\n")
        
        print("💻 生成代码:")
        print("  code <API名称>，例如:")
        print("    > code daily")
        print("    > code cb_basic\n")
        
        print("📋 查看所有API:")
        print("  > list\n")
        
        print("❓ 显示帮助:")
        print("  > help\n")
        
        print("🚪 退出:")
        print("  > exit\n")
        
        print("📚 官方资源:")
        print("  • 主文档: https://tushare.pro/document/2")
        print("  • 注册Token: https://tushare.pro/register")
        print("  • 在线问答: https://tushare.pro/qa")

def main():
    """主程序入口"""
    assistant = SmartQueryAssistant()
    assistant.interactive_search()

if __name__ == "__main__":
    main()
