import tushare as ts
import pandas as pd
import os
from dotenv import load_dotenv

def get_atm_options(underlying_code='510050.SH', exchange='SSE'):
    """
    获取指定标的的平值期权
    
    参数:
    underlying_code: 标的代码 (例如 50ETF: 510050.SH)
    exchange: 交易所 (SSE: 上交所)
    """
    # 加载 token
    load_dotenv()
    token = os.getenv('TUSHARE_TOKEN')
    if not token or token == 'your_tushare_token_here':
        print("错误: 请在 .env 文件中配置有效的 TUSHARE_TOKEN")
        return None
        
    ts.set_token(token)
    pro = ts.pro_api()

    # 1. 获取标的资产的最新价格 (以上一个交易日的收盘价为例)
    # 如果是 50ETF，使用 daily 接口；如果是指数，使用 index_daily
    if underlying_code.endswith('.SH') or underlying_code.endswith('.SZ'):
        df_underlying = pro.daily(ts_code=underlying_code, count=1)
    else:
        df_underlying = pro.index_daily(ts_code=underlying_code, count=1)
    
    if df_underlying.empty:
        print(f"未能获取到标的 {underlying_code} 的行情数据")
        return None
        
    current_price = df_underlying.iloc[0]['close']
    print(f"标的代码: {underlying_code}, 当前收盘价: {current_price}")

    # 2. 获取该标的下的所有正在上市的期权合约
    # 注意：opt_basic 接口中，call_put 字段为 CALL 或 PUT
    df_options = pro.opt_basic(exchange=exchange, list_status='L')
    
    # 筛选该标的的合约
    # TuShare 的 opt_basic 返回的标的字段在不同时期或品种可能叫 underlying_index, underlying_code 或 opt_code
    possible_fields = ['underlying_index', 'underlying_code', 'opt_code']
    df_target_options = pd.DataFrame()
    
    for field in possible_fields:
        if field in df_options.columns:
            matches = df_options[df_options[field] == underlying_code]
            if not matches.empty:
                df_target_options = matches.copy()
                print(f"匹配成功，使用字段: {field}")
                break

    if df_target_options.empty:
        print(f"未找到标的 {underlying_code} 相关的期权合约")
        return None

    # 3. 计算行权价与当前价的差值，找到平值期权
    # 计算行权价 (exercise_price) 与当前价的绝对差值
    df_target_options['diff'] = (df_target_options['exercise_price'] - current_price).abs()
    
    # 按照月份分组，找到每个到期月份中 diff 最小的合约
    # 这样可以获取到当月、次月、当季、隔季的所有平值期权
    atm_options = df_target_options.sort_values('diff').groupby(['maturity_date', 'call_put']).first().reset_index()
    
    # 格式化输出
    result = atm_options[['ts_code', 'name', 'exercise_price', 'maturity_date', 'call_put', 'diff']]
    return result

if __name__ == "__main__":
    # 以 50ETF 期权为例
    print("正在查询 50ETF 的平值期权...")
    atm_df = get_atm_options(underlying_code='510050.SH', exchange='SSE')
    
    if atm_df is not None:
        print("\n找到的平值期权列表:")
        print(atm_df.sort_values(['maturity_date', 'call_put']))
        
        # 提示：可以在此基础上继续调用 opt_daily 获取行情
        # codes = atm_df['ts_code'].tolist()
        # df_daily = pro.opt_daily(ts_code=','.join(codes), trade_date='20240322')
