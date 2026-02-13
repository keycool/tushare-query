# TuShare 接口精准查询

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![TuShare](https://img.shields.io/badge/TuShare-Pro-orange.svg)](https://tushare.pro)

> 专业的 TuShare 金融数据查询和分析工具，提供智能 API 查询、自动清理、安全审查等完整工作流。

---

## ✨ 核心特性

- 🔍 **智能 API 查询** - 交互式搜索 TuShare API，自动生成代码模板
- 🧹 **自动文件清理** - 智能清理临时文件，保持项目整洁
- 🛡️ **安全审查工具** - 自动检测密钥泄露、死代码分析
- 🤖 **AI 策略生成** - 集成智谱 AI，自动生成量化策略
- 📊 **数据分析工具** - 内置数据分析和可视化功能
- 📝 **完整文档** - 详细的使用说明和示例代码

---

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/keycool/tushare-query.git
cd tushare-query
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

```bash
# 复制配置模板
cp .env.example .env

# 编辑 .env 文件，填入你的 Token
# TUSHARE_TOKEN=your_token_here
# ZHIPU_API_KEY=your_api_key_here
```

**获取 Token**:
- TuShare Token: https://tushare.pro/register
- 智谱 AI Key: https://open.bigmodel.cn

### 4. 运行程序

```bash
# 智能查询助手
python src/smart_query.py

# AI 对话工具
python src/zhipu_chat.py

# 策略生成测试
python src/test_strategy_gen.py
```

---

## 📖 主要功能

### 1. 智能 API 查询

交互式搜索 TuShare API，快速找到所需接口：

```bash
$ python src/smart_query.py

🔍 请输入查询 > 日线

✅ 找到 3 个相关API:

【1】daily - 日线行情
    分类: 股票数据
    说明: 获取股票日线行情数据
    文档: https://tushare.pro/document/2?doc_id=27

💡 提示: 使用 'info daily' 查看详细信息
```

**支持的命令**:
- 直接输入关键词 - 搜索 API
- `info <API名>` - 查看详细信息
- `code <API名>` - 生成代码模板
- `list` - 查看所有 API
- `help` - 显示帮助
- `exit` - 退出

### 2. 自动临时文件清理

智能清理 `tmpclaude-*-cwd` 临时文件，保持项目整洁：

**方法 1: 使用装饰器（推荐）**

```python
from src.utils.auto_cleanup import auto_cleanup

@auto_cleanup(keep_count=3, quiet=True)
def main():
    """你的主程序逻辑"""
    # 执行代码...
    pass

if __name__ == "__main__":
    main()
    # 程序结束后自动清理临时文件
```

**方法 2: 手动运行清理工具**

```bash
# 查看将要删除的文件
python scripts/cleanup_temp_files.py --dry-run

# 实际执行清理
python scripts/cleanup_temp_files.py

# 保留最新 5 个文件
python scripts/cleanup_temp_files.py --keep 5
```

**特性**:
- ✅ 自动触发（文件数 > 3 时）
- ✅ 保留最新文件
- ✅ 非侵入式（不影响主程序）
- ✅ 异常安全

### 3. AI 策略生成

使用智谱 AI (GLM-4 Flash) 生成量化策略：

```python
from src.utils.zhipu_helper import ZhipuHelper

helper = ZhipuHelper()
response = helper.chat("请详细说明可转债'三低一高'策略")
print(response)
```

**支持的策略**:
- 可转债三低一高轮动策略
- 行业 ETF 动量-波动率择时
- 改进型网格交易策略
- 自定义策略生成

### 4. 数据分析工具

内置数据分析和可视化功能：

```python
from src.modules.data_analyzer import DataAnalyzer

analyzer = DataAnalyzer(df)

# 基础统计分析
stats = analyzer.basic_statistics(['close', 'volume'])

# 绘制折线图
analyzer.plot_line('date', 'close', '价格走势')

# 相关性分析
analyzer.correlation_matrix()

# 聚类分析
labels = analyzer.perform_clustering(['pe', 'pb', 'roe'])
```

---

## 📂 项目结构

```
tushare-query/
├── src/
│   ├── modules/
│   │   ├── data_analyzer.py      # 数据分析工具
│   │   └── data_fetcher.py       # 数据获取工具
│   ├── utils/
│   │   ├── api_helper.py         # API 查询助手
│   │   ├── zhipu_helper.py       # 智谱 AI 助手
│   │   └── auto_cleanup.py       # 自动清理装饰器
│   ├── examples/
│   │   └── query_atm_options.py  # 期权查询示例
│   ├── smart_query.py            # 智能查询主程序
│   ├── zhipu_chat.py             # AI 对话工具
│   └── test_strategy_gen.py      # 策略生成测试
├── scripts/
│   └── cleanup_temp_files.py     # 独立清理工具
├── docs/
│   └── AUTO_CLEANUP_GUIDE.md     # 清理系统文档
├── examples/
│   └── auto_cleanup_examples.py  # 清理使用示例
├── .env.example                  # 环境变量模板
├── .gitignore                    # Git 忽略规则
├── requirements.txt              # 项目依赖
├── SKILL.md                      # 完整技能文档
└── README.md                     # 项目说明
```

---

## 🔧 API 覆盖范围

### 股票数据
- `stock_basic` - 股票列表
- `daily` / `weekly` / `monthly` - 日/周/月线行情
- `adj_factor` - 复权因子
- `daily_basic` - 每日指标（PE、PB 等）

### 财务数据
- `income` - 利润表
- `balancesheet` - 资产负债表
- `cashflow` - 现金流量表
- `fina_indicator` - 财务指标

### 市场数据
- `index_basic` / `index_daily` - 指数数据
- `moneyflow` - 个股资金流向

### 可转债
- `cb_basic` - 可转债基本信息
- `cb_daily` - 可转债日线行情

### 基金数据
- `fund_basic` - 基金基本信息
- `fund_nav` - 基金净值

### 期货/期权
- `fut_basic` / `fut_daily` - 期货数据
- `opt_basic` / `opt_daily` - 期权数据

### 港美股
- `hk_basic` - 港股基础信息
- `us_basic` - 美股基础信息

### 宏观经济
- `shibor` - Shibor 利率
- `cn_m` - 中国货币供应量

---

## 📚 使用示例

### 示例 1: 查询股票日线数据

```python
import tushare as ts
import os
from dotenv import load_dotenv

load_dotenv()
ts.set_token(os.getenv('TUSHARE_TOKEN'))
pro = ts.pro_api()

# 查询平安银行日线数据
df = pro.daily(ts_code='000001.SZ', start_date='20240101', end_date='20241231')
print(df.head())
```

### 示例 2: 查询财务数据

```python
# 查询利润表
df = pro.income(
    ts_code='000001.SZ',
    period='20231231',
    fields='ts_code,ann_date,end_date,revenue,operate_profit,n_income'
)
print(df)
```

### 示例 3: 使用智能查询

```python
from src.utils.api_helper import TushareAPIHelper

helper = TushareAPIHelper()

# 搜索 API
results = helper.search_api('可转债')

# 获取 API 信息
info = helper.get_api_info('cb_basic')

# 生成代码
code = helper.generate_code('cb_basic', exchange='SSE')
print(code)
```

### 示例 4: 集成自动清理

```python
from src.utils.auto_cleanup import auto_cleanup

@auto_cleanup(keep_count=3, quiet=True)
def analyze_stock_data():
    """分析股票数据"""
    # 你的分析代码
    df = fetch_data()
    result = analyze(df)
    return result

if __name__ == "__main__":
    result = analyze_stock_data()
    # 程序结束后自动清理临时文件
```

---

## 🛡️ 安全特性

### 1. 密钥管理
- ✅ 使用 `.env` 文件存储密钥
- ✅ `.env` 已添加到 `.gitignore`
- ✅ 提供 `.env.example` 模板
- ❌ 永远不要硬编码密钥

### 2. 自动安全审查
运行安全审查工具：
```bash
# 使用 Claude Code
/security-review

# 查看报告
cat .reports/dead-code-analysis.md
```

### 3. 代码清理
定期清理死代码：
```bash
# 使用 Claude Code
/refactor-clean

# 手动清理临时文件
python scripts/cleanup_temp_files.py
```

---

## 🧪 测试

```bash
# 测试清理功能
python scripts/cleanup_temp_files.py --dry-run

# 测试装饰器
python examples/auto_cleanup_examples.py

# 测试 API 查询
python src/smart_query.py

# 测试 AI 对话
python src/zhipu_chat.py
```

---

## 📖 文档

- [完整技能文档](SKILL.md) - 详细的功能说明和工作流
- [自动清理指南](docs/AUTO_CLEANUP_GUIDE.md) - 清理系统完整文档
- [API 参考](API_REFERENCE.md) - TuShare API 快速参考
- [快速开始](QUICK_START.md) - 快速上手指南

---

## 🤝 贡献

欢迎贡献代码、报告问题或提出建议！

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: 添加某个功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 📝 更新日志

### v1.0.0 (2026-02-13)

**新增功能**:
- ✨ 智能 API 查询系统
- ✨ 自动临时文件清理
- ✨ 安全审查工具
- ✨ 智谱 AI 集成
- ✨ 完整的使用文档

**改进**:
- 🔒 添加 `.gitignore` 防止密钥泄露
- 🧹 删除未使用的导入
- 📝 完善项目文档
- 🛡️ 增强安全性

**修复**:
- 🐛 修复临时文件累积问题
- 🐛 修复未使用导入警告

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

## 🔗 相关链接

- [TuShare 官方文档](https://tushare.pro/document/2)
- [智谱 AI 开放平台](https://open.bigmodel.cn)
- [项目 Issues](https://github.com/keycool/tushare-query/issues)
- [项目 Wiki](https://github.com/keycool/tushare-query/wiki)

---

## 💬 联系方式

- GitHub: [@keycool](https://github.com/keycool)
- Issues: [提交问题](https://github.com/keycool/tushare-query/issues)

---

## ⭐ Star History

如果这个项目对你有帮助，请给它一个 Star ⭐

---

**最后更新**: 2026-02-13
