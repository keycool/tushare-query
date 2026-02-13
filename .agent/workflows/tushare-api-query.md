---
description: 快速查询TuShare API接口和生成示例代码
---

# TuShare API 精准查询工作流

这个workflow帮助你快速找到TuShare的API接口、查看文档并生成示例代码。

## 前置准备

1. 确保已安装依赖：
```bash
pip install -r requirements.txt
```

2. 配置TuShare Token：
```bash
# 复制配置文件
copy .env.example .env
# 编辑.env文件，将your_tushare_token_here替换为你的真实token
# 获取Token: https://tushare.pro/register
```

## 使用场景

### 🚀 推荐方式: 使用智能查询助手

// turbo
**启动智能助手：**
```bash
python src/smart_query.py
```

智能助手提供了更友好的交互界面，支持：
- 直接输入关键词搜索
- 查看详细API信息
- 生成完整代码模板（自动填充你的token）
- 列出所有可用API

**示例交互流程：**
```
🔍 请输入查询 > 可转债

✅ 找到 2 个相关API:

【1】cb_basic - 可转债基本信息
    分类: 可转债
    说明: 获取可转债基本信息
    文档: https://tushare.pro/document/2?doc_id=185

【2】cb_daily - 可转债日线行情
    分类: 可转债
    说明: 获取可转债每日行情
    文档: https://tushare.pro/document/2?doc_id=186

🔍 请输入查询 > info cb_basic

📝 说明:
  获取可转债基本信息

📥 输入参数:
  • ts_code
  • list_date
  • exchange
...

🔍 请输入查询 > code cb_basic

💻 生成完整可运行代码，包含你的token
```

### 场景1: 我想查找某个功能的API
比如你想获取"股票日线数据"，但不知道用哪个接口：

// turbo
1. 运行API查询助手：
```bash
python src/utils/api_helper.py
```

2. 输入搜索命令：
```
search 日线
```

3. 系统会列出所有相关的API，包括：
   - API名称
   - 功能说明
   - 官方文档链接

### 场景2: 我知道API名称，想查看详细信息
比如你知道有个`daily`接口，想了解它的参数和用法：

1. 在API查询助手中输入：
```
info daily
```

2. 系统会显示：
   - 接口说明
   - 输入参数列表
   - 输出字段列表
   - 示例代码
   - 官方文档链接

### 场景3: 我想生成调用代码模板

1. 在API查询助手中输入：
```
generate daily
```

2. 系统会生成完整的Python代码模板，包括：
   - import语句
   - token设置
   - 接口调用示例
   - 结果打印

### 场景4: 我想查看所有可用的API

1. 在API查询助手中输入：
```
list
```

2. 系统会按类别显示所有API：
   - 股票数据
   - 财务数据
   - 市场数据
   - 可转债
   - 基金数据

### 场景5: 我想直接查看本地文档

打开项目中的 `API_REFERENCE.md` 文件，里面包含：
- 常用API分类索引
- 每个接口的文档链接
- 使用场景映射表
- 完整的示例代码

## 快速参考

### 获取股票列表
```python
import tushare as ts
ts.set_token('your_token')
pro = ts.pro_api()

# 获取所有上市股票
df = pro.stock_basic(exchange='', list_status='L')
print(df.head())
```

### 获取日线行情
```python
# 获取某只股票的历史行情
df = pro.daily(ts_code='000001.SZ', 
               start_date='20240101', 
               end_date='20241231')
print(df)
```

### 获取财务数据
```python
# 获取利润表
df = pro.income(ts_code='000001.SZ', period='20231231')
print(df)
```

### 获取可转债数据
```python
# 获取可转债基本信息
df = pro.cb_basic(exchange='SSE')
print(df)

# 获取可转债行情
df = pro.cb_daily(ts_code='127011.SZ', 
                  start_date='20240101', 
                  end_date='20241231')
print(df)
```

## 常见问题

**Q: 如何获取TuShare Token?**
A: 访问 https://tushare.pro/register 注册账号即可获得免费Token

**Q: 为什么调用API报错"token无效"?**
A: 检查.env文件中的TUSHARE_TOKEN是否正确配置

**Q: 如何知道某个接口需要什么权限?**
A: 访问官方文档 https://tushare.pro/document/1?doc_id=108 查看权限说明

**Q: 接口调用频率有限制吗?**
A: 有的，根据积分等级不同有不同的限流策略，建议添加适当延时

## 官方资源

- **主文档**: https://tushare.pro/document/2
- **接口列表**: https://tushare.pro/document/1
- **在线问答**: https://tushare.pro/qa
- **GitHub**: https://github.com/waditu/tushare

## 下一步

使用本workflow查询到所需接口后，可以：
1. 在Jupyter Notebook中进行交互式分析
2. 使用`src/modules/data_fetcher.py`扩展更多数据获取方法
3. 使用`src/modules/data_analyzer.py`进行数据分析和可视化
