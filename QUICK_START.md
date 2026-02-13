# 快速开始指南

## 第一次使用？跟着这个指南走！

### Step 1: 配置环境

1. **复制配置文件**
```bash
copy .env.example .env
```

2. **获取TuShare Token**
   - 访问 https://tushare.pro/register 注册账号
   - 登录后在个人中心获取Token
   - 打开`.env`文件，将`your_tushare_token_here`替换为你的Token

3. **安装依赖**
```bash
pip install -r requirements.txt
```

### Step 2: 开始查询API

**方式一：智能查询助手（推荐）**

运行智能查询助手：
```bash
python src/smart_query.py
```

然后直接输入你想查询的内容，比如：
- `可转债` - 查找可转债相关API
- `info cb_basic` - 查看可转债基本信息接口详情
- `code cb_basic` - 生成可运行的代码模板
- `list` - 查看所有API

**方式二：传统查询工具**

```bash
python src/utils/api_helper.py
```

**方式三：查看本地文档**

打开 `API_REFERENCE.md` 文件，里面有完整的API分类和示例。

### Step 3: 编写你的第一个查询

1. **创建新的Python文件或Jupyter Notebook**

2. **复制以下模板代码**

```python
import tushare as ts
import pandas as pd
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()
token = os.getenv('TUSHARE_TOKEN')

# 设置token
ts.set_token(token)
pro = ts.pro_api()

# 示例1: 获取所有可转债
cb_list = pro.cb_basic(exchange='')
print("可转债数量:", len(cb_list))
print(cb_list.head())

# 示例2: 获取某个可转债的行情
cb_daily = pro.cb_daily(ts_code='127011.SZ', 
                        start_date='20240101', 
                        end_date='20241231')
print("\n可转债行情:")
print(cb_daily.head())

# 示例3: 获取股票基本信息
stock_list = pro.stock_basic(exchange='', list_status='L')
print("\n股票数量:", len(stock_list))
print(stock_list.head())
```

3. **运行代码**

### Step 4: 进行数据分析

使用项目提供的数据分析工具：

```python
from src.modules.data_analyzer import DataAnalyzer

# 假设你已经获取了数据
df = pro.daily(ts_code='000001.SZ', 
               start_date='20240101', 
               end_date='20241231')

# 创建分析器
analyzer = DataAnalyzer(df)

# 基本统计
stats = analyzer.basic_statistics(['close', 'vol'])
print(stats)

# 绘制价格走势图
analyzer.plot_line('trade_date', 'close', '价格走势')

# 相关性分析
analyzer.correlation_matrix()
```

## 常见应用场景

### 场景1: 可转债"三低一高"策略筛选

```python
# 获取所有可转债基本信息
cb_basic = pro.cb_basic(exchange='')

# 获取可转债行情（最新）
import datetime
today = datetime.datetime.now().strftime('%Y%m%d')
cb_prices = pro.cb_daily(trade_date=today)

# 合并数据
df = cb_basic.merge(cb_prices, on='ts_code', how='left')

# 筛选条件：
# 1. 转股溢价率低
# 2. 价格低
# 3. 双低值低
# 4. 成交量高

# 这里你需要进一步计算转股溢价率等指标
# 可以使用DataAnalyzer进行分析
```

### 场景2: 获取行业ETF数据

```python
# 获取基金列表
fund_list = pro.fund_basic(market='E')  # E代表ETF

# 筛选行业ETF
industry_etf = fund_list[fund_list['name'].str.contains('ETF')]

print("行业ETF数量:", len(industry_etf))
print(industry_etf[['ts_code', 'name', 'fund_type']].head(20))

# 获取某个ETF的净值数据
etf_code = '510300.SH'  # 沪深300ETF
nav_data = pro.fund_nav(ts_code=etf_code)
print(nav_data.head())
```

### 场景3: 获取股票财务数据分析

```python
# 获取某只股票的财务指标
ts_code = '000001.SZ'

# 利润表
income = pro.income(ts_code=ts_code, start_date='20200101', end_date='20241231')

# 资产负债表
balance = pro.balancesheet(ts_code=ts_code, start_date='20200101', end_date='20241231')

# 现金流量表
cashflow = pro.cashflow(ts_code=ts_code, start_date='20200101', end_date='20241231')

# 财务指标
indicators = pro.fina_indicator(ts_code=ts_code, start_date='20200101', end_date='20241231')

print("利润表数据:")
print(income[['end_date', 'revenue', 'operate_profit', 'n_income']].head())

print("\n财务指标:")
print(indicators[['end_date', 'eps', 'roe', 'roa', 'grossprofit_margin']].head())
```

## 进阶技巧

### 1. 批量获取数据

```python
import time

# 获取多只股票的数据
stock_codes = ['000001.SZ', '000002.SZ', '600000.SH']
all_data = []

for code in stock_codes:
    df = pro.daily(ts_code=code, start_date='20240101', end_date='20241231')
    all_data.append(df)
    time.sleep(0.3)  # 避免触发限流

# 合并数据
import pandas as pd
combined = pd.concat(all_data, ignore_index=True)
```

### 2. 数据缓存

```python
import pickle
import os

def get_data_with_cache(func, cache_file, *args, **kwargs):
    """带缓存的数据获取"""
    if os.path.exists(cache_file):
        with open(cache_file, 'rb') as f:
            return pickle.load(f)
    
    data = func(*args, **kwargs)
    with open(cache_file, 'wb') as f:
        pickle.dump(data, f)
    
    return data

# 使用示例
cb_basic = get_data_with_cache(
    pro.cb_basic, 
    'cache/cb_basic.pkl',
    exchange=''
)
```

### 3. 数据可视化

```python
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# 获取数据
df = pro.daily(ts_code='000001.SZ', start_date='20240101', end_date='20241231')

# 绘制K线图
from src.modules.data_analyzer import DataAnalyzer
analyzer = DataAnalyzer(df)

# 注意：需要先安装mplfinance
# pip install mplfinance
analyzer.plot_candlestick('trade_date', 'open', 'high', 'low', 'close')
```

## 遇到问题？

### Q1: Token无效或未配置
检查`.env`文件中的`TUSHARE_TOKEN`是否正确

### Q2: 接口调用失败
- 检查网络连接
- 查看是否触发限流（建议添加延时）
- 确认接口权限（有些接口需要积分）

### Q3: 数据为空
- 检查日期格式（YYYYMMDD）
- 检查股票代码格式（带后缀，如.SZ、.SH）
- 某些历史数据可能需要更高权限

### Q4: 找不到某个接口
使用智能查询助手搜索：
```bash
python src/smart_query.py
```
然后输入关键词搜索

## 获取帮助

- **官方文档**: https://tushare.pro/document/2
- **在线问答**: https://tushare.pro/qa
- **本地文档**: 查看 `API_REFERENCE.md`
- **智能助手**: 运行 `python src/smart_query.py`

## 下一步

1. 熟悉常用API接口
2. 尝试使用Jupyter Notebook进行交互式分析
3. 开发自己的量化策略
4. 参考 `src/notebooks/数据分析示例.ipynb`

祝你使用愉快！🚀
