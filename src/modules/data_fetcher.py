import tushare as ts
import pandas as pd
from typing import List, Dict, Any
import os
from dotenv import load_dotenv

class TushareDataFetcher:
    """TuShare数据获取类
    
    用于从TuShare获取各类金融数据的工具类。使用前需要设置TuShare的token。
    """
    
    def __init__(self):
        """初始化TuShare接口
        
        从环境变量中读取TUSHARE_TOKEN，如果没有找到会抛出异常
        """
        load_dotenv()  # 加载.env文件中的环境变量
        self.token = os.getenv('TUSHARE_TOKEN')
        if not self.token:
            raise ValueError("请在.env文件中设置TUSHARE_TOKEN")
        
        # 初始化tushare
        ts.set_token(self.token)
        self.pro = ts.pro_api()
    
    def get_stock_basic(self) -> pd.DataFrame:
        """获取股票基础信息
        
        Returns:
            pd.DataFrame: 包含股票代码、名称等基本信息的DataFrame
        """
        return self.pro.stock_basic(
            exchange='',
            list_status='L',
            fields='ts_code,symbol,name,area,industry,list_date'
        )
    
    def get_daily_data(self, ts_code: str, start_date: str, end_date: str) -> pd.DataFrame:
        """获取股票的日线数据
        
        Args:
            ts_code (str): 股票代码（如：000001.SZ）
            start_date (str): 开始日期（格式：YYYYMMDD）
            end_date (str): 结束日期（格式：YYYYMMDD）
            
        Returns:
            pd.DataFrame: 包含日线数据的DataFrame
        """
        return self.pro.daily(
            ts_code=ts_code,
            start_date=start_date,
            end_date=end_date
        )
    
    def get_financial_data(self, ts_code: str, period: str) -> pd.DataFrame:
        """获取财务数据
        
        Args:
            ts_code (str): 股票代码（如：000001.SZ）
            period (str): 报告期（如：20201231）
            
        Returns:
            pd.DataFrame: 包含财务数据的DataFrame
        """
        return self.pro.income(
            ts_code=ts_code,
            period=period,
            fields='ts_code,ann_date,f_ann_date,end_date,report_type,comp_type,basic_eps,diluted_eps,revenue,operate_profit,total_profit,n_income,n_income_attr_p'
        )

if __name__ == '__main__':
    # 使用示例
    try:
        fetcher = TushareDataFetcher()
        
        # 获取股票基本信息
        stock_basic = fetcher.get_stock_basic()
        print("股票基本信息示例：")
        print(stock_basic.head())
        
        # 获取某只股票的日线数据
        daily_data = fetcher.get_daily_data('000001.SZ', '20240101', '20240120')
        print("\n日线数据示例：")
        print(daily_data.head())
        
    except Exception as e:
        print(f"发生错误：{str(e)}")
