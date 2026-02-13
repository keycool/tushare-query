# TuShare API 参考文档

## 📚 官方文档入口
- **主要文档**: https://tushare.pro/document/2
- **注册获取Token**: https://tushare.pro/register
- **接口列表**: https://tushare.pro/document/1

## 🔑 常用API接口分类

### 1. 股票数据
#### 1.1 基础数据
- **股票列表** (`stock_basic`) - https://tushare.pro/document/2?doc_id=25
  - 获取基础信息数据，包括股票代码、名称、上市日期、退市日期等
  - 输入参数: `ts_code`, `name`, `exchange`, `market`, `is_hs`, `list_status`
  - 输出字段: `ts_code`, `symbol`, `name`, `area`, `industry`, `market`, `list_date`

- **交易日历** (`trade_cal`) - https://tushare.pro/document/2?doc_id=26
  - 获取各大交易所交易日历数据
  - 输入参数: `exchange`, `start_date`, `end_date`, `is_open`

#### 1.2 行情数据
- **日线行情** (`daily`) - https://tushare.pro/document/2?doc_id=27
  - 获取股票日线行情数据
  - 输入参数: `ts_code`, `trade_date`, `start_date`, `end_date`
  - 输出字段: `ts_code`, `trade_date`, `open`, `high`, `low`, `close`, `pre_close`, `change`, `pct_chg`, `vol`, `amount`

- **周线行情** (`weekly`) - https://tushare.pro/document/2?doc_id=144
- **月线行情** (`monthly`) - https://tushare.pro/document/2?doc_id=145

#### 1.3 复权数据
- **复权因子** (`adj_factor`) - https://tushare.pro/document/2?doc_id=28
- **前复权行情** - 使用daily接口

### 2. 财务数据
#### 2.1 财务报表
- **利润表** (`income`) - https://tushare.pro/document/2?doc_id=33
  - 获取上市公司利润表数据
  - 输入参数: `ts_code`, `ann_date`, `start_date`, `end_date`, `period`, `report_type`
  - 输出字段: `ts_code`, `ann_date`, `f_ann_date`, `end_date`, `report_type`, `revenue`, `operate_profit`, `total_profit`, `n_income`

- **资产负债表** (`balancesheet`) - https://tushare.pro/document/2?doc_id=36
- **现金流量表** (`cashflow`) - https://tushare.pro/document/2?doc_id=44

#### 2.2 财务指标
- **财务指标数据** (`fina_indicator`) - https://tushare.pro/document/2?doc_id=79
  - 获取上市公司财务指标数据，包括ROE、PE、PB等
  - 输出字段: `ts_code`, `end_date`, `eps`, `dt_eps`, `total_revenue_ps`, `revenue_ps`, `capital_rese_ps`, `roe`, `pb`, `pe`

### 3. 市场参考数据
#### 3.1 指数数据
- **指数基本信息** (`index_basic`) - https://tushare.pro/document/2?doc_id=94
- **指数日线行情** (`index_daily`) - https://tushare.pro/document/2?doc_id=95

#### 3.2 可转债
- **可转债基本信息** (`cb_basic`) - https://tushare.pro/document/2?doc_id=185
- **可转债日线行情** (`cb_daily`) - https://tushare.pro/document/2?doc_id=186

### 4. 基金数据
- **基金基本信息** (`fund_basic`) - https://tushare.pro/document/2?doc_id=19
- **基金净值** (`fund_nav`) - https://tushare.pro/document/2?doc_id=119

### 5. 期货数据
- **期货基本信息** (`fut_basic`) - https://tushare.pro/document/2?doc_id=135
- **期货日线行情** (`fut_daily`) - https://tushare.pro/document/2?doc_id=138

### 6. 期权数据
- **期权合约信息** (`opt_basic`) - https://tushare.pro/document/2?doc_id=158
- **期权日线行情** (`opt_daily`) - https://tushare.pro/document/2?doc_id=159

### 7. 港美股数据
- **港股基础信息** (`hk_basic`) - https://tushare.pro/document/2?doc_id=191
- **美股基础信息** (`us_basic`) - https://tushare.pro/document/2?doc_id=252

### 8. 宏观经济数据
- **Shibor利率** (`shibor`) - https://tushare.pro/document/2?doc_id=150
- **货币供应量** (`cn_m`) - https://tushare.pro/document/2?doc_id=161

### 9. 债券/外汇/现货数据
- **中债收益率曲线** (`yc_cb`) - https://tushare.pro/document/2?doc_id=201
- **外汇日线行情** (`fx_daily`) - https://tushare.pro/document/2?doc_id=178
- **上海黄金基础信息** (`sge_basic`) - https://tushare.pro/document/2?doc_id=284

## 🎯 快速查询指南

### 常见场景映射
| 需求场景 | 使用接口 | 说明 |
|---------|---------|------|
| 获取所有A股列表 | `stock_basic` | exchange='' |
| 获取股票历史行情 | `daily` | 指定ts_code和日期范围 |
| 获取财务报表 | `income/balancesheet/cashflow` | 指定ts_code和报告期 |
| 获取估值指标 | `daily_basic` | 包含PE、PB等 |
| 获取可转债数据 | `cb_basic`, `cb_daily` | 可转债相关 |
| 获取资金流向 | `moneyflow` | 个股资金流向 |

## 💡 使用示例

### 示例1: 获取股票基本信息
```python
import tushare as ts
ts.set_token('your_token')
pro = ts.pro_api()

# 获取当前上市的所有股票
df = pro.stock_basic(exchange='', list_status='L', 
                     fields='ts_code,symbol,name,area,industry,list_date')
print(df.head())
```

### 示例2: 获取日线行情
```python
# 获取某只股票的历史行情
df = pro.daily(ts_code='000001.SZ', start_date='20240101', end_date='20241231')
print(df)
```

### 示例3: 获取财务数据
```python
# 获取利润表数据
df = pro.income(ts_code='000001.SZ', period='20231231')
print(df)
```

## 📖 接口权限说明
TuShare根据用户积分提供不同的接口权限：
- **免费用户**: 基础行情数据、部分指标数据
- **注册用户**: 更多历史数据、更高频率调用
- **付费用户**: 全量数据、实时数据、高频调用

详细权限说明: https://tushare.pro/document/1?doc_id=108

## 🔧 调用限制
- 每分钟调用次数限制（根据积分等级不同）
- 单次返回数据条数限制
- 建议添加适当延时，避免触发限流

## 🆘 获取帮助
- **在线问答**: https://tushare.pro/qa
- **GitHub Issues**: https://github.com/waditu/tushare/issues
- **微信群**: 详见官网
