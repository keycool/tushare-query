"""
TuShare API 查询工具
提供便捷的接口查询和代码生成功能
"""

from typing import Dict, List, Optional

class TushareAPIHelper:
    """TuShare API查询助手"""
    
    def __init__(self):
        """初始化API信息库"""
        self.api_catalog = {
            "股票数据": {
                "stock_basic": {
                    "name": "股票列表",
                    "doc_url": "https://tushare.pro/document/2?doc_id=25",
                    "description": "获取基础信息数据，包括股票代码、名称、上市日期、退市日期等",
                    "input_params": ["ts_code", "name", "exchange", "market", "is_hs", "list_status"],
                    "output_fields": ["ts_code", "symbol", "name", "area", "industry", "market", "list_date"],
                    "example": """pro.stock_basic(exchange='', list_status='L', 
                     fields='ts_code,symbol,name,area,industry,list_date')"""
                },
                "daily": {
                    "name": "日线行情",
                    "doc_url": "https://tushare.pro/document/2?doc_id=27",
                    "description": "获取股票日线行情数据",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "open", "high", "low", "close", "pre_close", "change", "pct_chg", "vol", "amount"],
                    "example": """pro.daily(ts_code='000001.SZ', start_date='20240101', end_date='20241231')"""
                },
                "weekly": {
                    "name": "周线行情",
                    "doc_url": "https://tushare.pro/document/2?doc_id=144",
                    "description": "获取股票周线行情数据",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "open", "high", "low", "close", "pre_close", "change", "pct_chg", "vol", "amount"],
                    "example": """pro.weekly(ts_code='000001.SZ', start_date='20240101', end_date='20241231')"""
                },
                "monthly": {
                    "name": "月线行情",
                    "doc_url": "https://tushare.pro/document/2?doc_id=145",
                    "description": "获取股票月线行情数据",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "open", "high", "low", "close", "pre_close", "change", "pct_chg", "vol", "amount"],
                    "example": """pro.monthly(ts_code='000001.SZ', start_date='20240101', end_date='20241231')"""
                },
                "adj_factor": {
                    "name": "复权因子",
                    "doc_url": "https://tushare.pro/document/2?doc_id=28",
                    "description": "获取股票复权因子",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "adj_factor"],
                    "example": """pro.adj_factor(ts_code='000001.SZ', start_date='20240101', end_date='20241231')"""
                },
                "daily_basic": {
                    "name": "每日指标",
                    "doc_url": "https://tushare.pro/document/2?doc_id=32",
                    "description": "获取股票每日重要的基本面指标，包括PE、PB等",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "close", "turnover_rate", "volume_ratio", "pe", "pe_ttm", "pb", "ps", "ps_ttm", "total_share", "float_share", "free_share", "total_mv", "circ_mv"],
                    "example": """pro.daily_basic(ts_code='000001.SZ', start_date='20240101', end_date='20241231')"""
                }
            },
            "财务数据": {
                "income": {
                    "name": "利润表",
                    "doc_url": "https://tushare.pro/document/2?doc_id=33",
                    "description": "获取上市公司利润表数据",
                    "input_params": ["ts_code", "ann_date", "start_date", "end_date", "period", "report_type", "comp_type"],
                    "output_fields": ["ts_code", "ann_date", "f_ann_date", "end_date", "report_type", "comp_type", "basic_eps", "diluted_eps", "total_revenue", "revenue", "operate_profit", "total_profit", "n_income", "n_income_attr_p"],
                    "example": """pro.income(ts_code='000001.SZ', period='20231231', 
                fields='ts_code,ann_date,end_date,revenue,operate_profit,n_income')"""
                },
                "balancesheet": {
                    "name": "资产负债表",
                    "doc_url": "https://tushare.pro/document/2?doc_id=36",
                    "description": "获取上市公司资产负债表数据",
                    "input_params": ["ts_code", "ann_date", "start_date", "end_date", "period", "report_type", "comp_type"],
                    "output_fields": ["ts_code", "ann_date", "end_date", "report_type", "total_assets", "total_liab", "total_hldr_eqy_exc_min_int"],
                    "example": """pro.balancesheet(ts_code='000001.SZ', period='20231231')"""
                },
                "cashflow": {
                    "name": "现金流量表",
                    "doc_url": "https://tushare.pro/document/2?doc_id=44",
                    "description": "获取上市公司现金流量表数据",
                    "input_params": ["ts_code", "ann_date", "start_date", "end_date", "period", "report_type"],
                    "output_fields": ["ts_code", "ann_date", "end_date", "report_type", "n_cashflow_act", "n_cashflow_inv_act", "n_cash_flows_fnc_act"],
                    "example": """pro.cashflow(ts_code='000001.SZ', period='20231231')"""
                },
                "fina_indicator": {
                    "name": "财务指标",
                    "doc_url": "https://tushare.pro/document/2?doc_id=79",
                    "description": "获取上市公司财务指标数据",
                    "input_params": ["ts_code", "ann_date", "start_date", "end_date", "period"],
                    "output_fields": ["ts_code", "end_date", "eps", "dt_eps", "roe", "roe_waa", "roe_dt", "roa", "grossprofit_margin", "debt_to_assets", "current_ratio"],
                    "example": """pro.fina_indicator(ts_code='000001.SZ', period='20231231')"""
                }
            },
            "市场数据": {
                "index_basic": {
                    "name": "指数基本信息",
                    "doc_url": "https://tushare.pro/document/2?doc_id=94",
                    "description": "获取指数基础信息",
                    "input_params": ["market", "publisher", "category"],
                    "output_fields": ["ts_code", "name", "market", "publisher", "category", "base_date", "base_point", "list_date"],
                    "example": """pro.index_basic(market='SSE')"""
                },
                "index_daily": {
                    "name": "指数日线行情",
                    "doc_url": "https://tushare.pro/document/2?doc_id=95",
                    "description": "获取指数每日行情",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "close", "open", "high", "low", "pre_close", "change", "pct_chg", "vol", "amount"],
                    "example": """pro.index_daily(ts_code='000001.SH', start_date='20240101', end_date='20241231')"""
                },
                "moneyflow": {
                    "name": "个股资金流向",
                    "doc_url": "https://tushare.pro/document/2?doc_id=170",
                    "description": "获取个股资金流向数据",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "buy_sm_vol", "buy_sm_amount", "sell_sm_vol", "sell_sm_amount", "buy_md_vol", "buy_md_amount", "sell_md_vol", "sell_md_amount", "buy_lg_vol", "buy_lg_amount", "sell_lg_vol", "sell_lg_amount", "buy_elg_vol", "buy_elg_amount", "sell_elg_vol", "sell_elg_amount", "net_mf_vol", "net_mf_amount"],
                    "example": """pro.moneyflow(ts_code='000001.SZ', start_date='20240101', end_date='20241231')"""
                }
            },
            "可转债": {
                "cb_basic": {
                    "name": "可转债基本信息",
                    "doc_url": "https://tushare.pro/document/2?doc_id=185",
                    "description": "获取可转债基本信息",
                    "input_params": ["ts_code", "list_date", "exchange"],
                    "output_fields": ["ts_code", "bond_short_name", "stk_code", "stk_short_name", "maturity", "par_value", "issue_price", "issue_size", "remain_size", "conv_start_date", "conv_end_date", "conv_stop_date", "first_conv_price", "conv_price", "list_date", "delist_date"],
                    "example": """pro.cb_basic(exchange='SSE')"""
                },
                "cb_daily": {
                    "name": "可转债日线行情",
                    "doc_url": "https://tushare.pro/document/2?doc_id=186",
                    "description": "获取可转债每日行情",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "pre_close", "open", "high", "low", "close", "change", "pct_chg", "vol", "amount"],
                    "example": """pro.cb_daily(ts_code='127011.SZ', start_date='20240101', end_date='20241231')"""
                }
            },
            "基金数据": {
                "fund_basic": {
                    "name": "基金基本信息",
                    "doc_url": "https://tushare.pro/document/2?doc_id=19",
                    "description": "获取基金基本信息",
                    "input_params": ["market", "status"],
                    "output_fields": ["ts_code", "name", "management", "custodian", "fund_type", "found_date", "due_date", "list_date", "issue_date", "delist_date", "issue_amount", "m_fee", "c_fee", "duration_year", "p_value", "min_amount", "benchmark", "status"],
                    "example": """pro.fund_basic(market='E')"""
                },
                "fund_nav": {
                    "name": "基金净值",
                    "doc_url": "https://tushare.pro/document/2?doc_id=119",
                    "description": "获取基金净值数据",
                    "input_params": ["ts_code", "nav_date", "market", "start_date", "end_date"],
                    "output_fields": ["ts_code", "ann_date", "nav_date", "unit_nav", "accum_nav", "accum_div", "net_asset", "total_netasset", "adj_nav"],
                    "example": """pro.fund_nav(ts_code='110022.OF')"""
                }
            },
            "期货数据": {
                "fut_basic": {
                    "name": "期货合约信息",
                    "doc_url": "https://tushare.pro/document/2?doc_id=135",
                    "description": "获取期货合约列表数据",
                    "input_params": ["exchange", "fut_type"],
                    "output_fields": ["ts_code", "symbol", "name", "list_date", "delist_date"],
                    "example": """pro.fut_basic(exchange='CFFEX')"""
                },
                "fut_daily": {
                    "name": "期货日线行情",
                    "doc_url": "https://tushare.pro/document/2?doc_id=138",
                    "description": "获取期货日线行情数据",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "open", "high", "low", "close", "pre_close", "change", "pct_chg", "vol", "amount"],
                    "example": """pro.fut_daily(ts_code='IF2403.CFX', start_date='20240101', end_date='20240331')"""
                }
            },
            "期权数据": {
                "opt_basic": {
                    "name": "期权合约信息",
                    "doc_url": "https://tushare.pro/document/2?doc_id=158",
                    "description": "获取期权合约列表数据",
                    "input_params": ["exchange", "call_put"],
                    "output_fields": ["ts_code", "symbol", "name", "list_date", "delist_date"],
                    "example": """pro.opt_basic(exchange='SSE')"""
                },
                "opt_daily": {
                    "name": "期权日线行情",
                    "doc_url": "https://tushare.pro/document/2?doc_id=159",
                    "description": "获取期权日线行情数据",
                    "input_params": ["ts_code", "trade_date", "start_date", "end_date"],
                    "output_fields": ["ts_code", "trade_date", "open", "high", "low", "close", "pre_close", "change", "pct_chg", "vol", "amount"],
                    "example": """pro.opt_daily(ts_code='10006001.SH')"""
                }
            },
            "港美股数据": {
                "hk_basic": {
                    "name": "港股基础信息",
                    "doc_url": "https://tushare.pro/document/2?doc_id=191",
                    "description": "获取港股列表基础信息",
                    "input_params": ["ts_code", "list_status"],
                    "output_fields": ["ts_code", "symbol", "name", "enname", "curr_type"],
                    "example": """pro.hk_basic(list_status='L')"""
                },
                "us_basic": {
                    "name": "美股基础信息",
                    "doc_url": "https://tushare.pro/document/2?doc_id=252",
                    "description": "获取美股列表基础信息",
                    "input_params": ["ts_code", "list_status"],
                    "output_fields": ["ts_code", "symbol", "name", "enname", "curr_type"],
                    "example": """pro.us_basic(list_status='L')"""
                }
            },
            "宏观经济": {
                "shibor": {
                    "name": "Shibor利率",
                    "doc_url": "https://tushare.pro/document/2?doc_id=150",
                    "description": "获取Shibor利率数据",
                    "input_params": ["date", "start_date", "end_date"],
                    "output_fields": ["date", "on", "1w", "2w", "1m", "3m", "6m", "9m", "1y"],
                    "example": """pro.shibor(start_date='20240101', end_date='20240331')"""
                },
                "cn_m": {
                    "name": "中国货币供应量",
                    "doc_url": "https://tushare.pro/document/2?doc_id=161",
                    "description": "获取中国货币供应量数据",
                    "input_params": ["month", "start_month", "end_month"],
                    "output_fields": ["month", "m0", "m0_yoy", "m1", "m1_yoy", "m2", "m2_yoy"],
                    "example": """pro.cn_m(start_month='202301', end_month='202312')"""
                }
            }
        }
    
    def search_api(self, keyword: str) -> List[Dict]:
        """根据关键词搜索API
        
        Args:
            keyword: 搜索关键词
            
        Returns:
            匹配的API列表
        """
        results = []
        keyword = keyword.lower()
        
        for category, apis in self.api_catalog.items():
            for api_name, api_info in apis.items():
                if (keyword in api_name.lower() or 
                    keyword in api_info['name'].lower() or 
                    keyword in api_info['description'].lower()):
                    results.append({
                        "category": category,
                        "api_name": api_name,
                        **api_info
                    })
        
        return results
    
    def get_api_info(self, api_name: str) -> Optional[Dict]:
        """获取指定API的详细信息
        
        Args:
            api_name: API名称
            
        Returns:
            API详细信息
        """
        for category, apis in self.api_catalog.items():
            if api_name in apis:
                return {
                    "category": category,
                    "api_name": api_name,
                    **apis[api_name]
                }
        return None
    
    def list_all_apis(self) -> Dict[str, List[str]]:
        """列出所有可用的API
        
        Returns:
            按类别分组的API列表
        """
        result = {}
        for category, apis in self.api_catalog.items():
            result[category] = list(apis.keys())
        return result
    
    def generate_code(self, api_name: str, **kwargs) -> str:
        """生成调用代码示例
        
        Args:
            api_name: API名称
            **kwargs: API参数
            
        Returns:
            生成的代码
        """
        api_info = self.get_api_info(api_name)
        if not api_info:
            return f"未找到API: {api_name}"
        
        # 构建参数字符串
        params = []
        for key, value in kwargs.items():
            if isinstance(value, str):
                params.append(f"{key}='{value}'")
            else:
                params.append(f"{key}={value}")
        
        param_str = ", ".join(params) if params else ""
        
        code = f"""# {api_info['name']}
# 文档: {api_info['doc_url']}

import tushare as ts
ts.set_token('your_token_here')
pro = ts.pro_api()

# 调用接口
df = pro.{api_name}({param_str})
print(df)
"""
        return code

def main():
    """交互式查询工具"""
    helper = TushareAPIHelper()
    
    print("=" * 60)
    print("TuShare API 查询工具")
    print("=" * 60)
    print("\n可用命令:")
    print("1. search <关键词> - 搜索API")
    print("2. info <API名称> - 查看API详情")
    print("3. list - 列出所有API")
    print("4. generate <API名称> - 生成代码示例")
    print("5. exit - 退出")
    print("\n官方文档: https://tushare.pro/document/2")
    print("=" * 60)
    
    while True:
        try:
            cmd = input("\n请输入命令: ").strip()
            
            if cmd == "exit":
                print("再见!")
                break
            
            elif cmd == "list":
                apis = helper.list_all_apis()
                for category, api_list in apis.items():
                    print(f"\n【{category}】")
                    for api in api_list:
                        api_info = helper.get_api_info(api)
                        print(f"  - {api}: {api_info['name']}")
            
            elif cmd.startswith("search "):
                keyword = cmd[7:].strip()
                results = helper.search_api(keyword)
                
                if not results:
                    print(f"未找到包含 '{keyword}' 的API")
                else:
                    print(f"\n找到 {len(results)} 个相关API:")
                    for r in results:
                        print(f"\n【{r['category']}】{r['api_name']}")
                        print(f"  名称: {r['name']}")
                        print(f"  说明: {r['description']}")
                        print(f"  文档: {r['doc_url']}")
            
            elif cmd.startswith("info "):
                api_name = cmd[5:].strip()
                info = helper.get_api_info(api_name)
                
                if not info:
                    print(f"未找到API: {api_name}")
                else:
                    print(f"\n【{info['category']}】{info['api_name']}")
                    print(f"名称: {info['name']}")
                    print(f"说明: {info['description']}")
                    print(f"文档: {info['doc_url']}")
                    print(f"\n输入参数: {', '.join(info['input_params'])}")
                    print(f"输出字段: {', '.join(info['output_fields'][:5])}{'...' if len(info['output_fields']) > 5 else ''}")
                    print(f"\n示例代码:")
                    print(f"```python")
                    print(f"{info['example']}")
                    print(f"```")
            
            elif cmd.startswith("generate "):
                api_name = cmd[9:].strip()
                code = helper.generate_code(api_name)
                print(f"\n{code}")
            
            else:
                print("未知命令，请重新输入")
        
        except KeyboardInterrupt:
            print("\n\n再见!")
            break
        except Exception as e:
            print(f"发生错误: {str(e)}")

if __name__ == "__main__":
    main()
