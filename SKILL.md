# TuShare 接口精准查询 Skill

## 技能概述

这是一个专业的 TuShare 金融数据查询和分析工具，提供智能 API 查询、自动清理、安全审查等完整工作流。

---

## 核心功能

### 1. 智能 API 查询
- 交互式搜索 TuShare API 接口
- 自动生成代码模板
- 内置完整 API 文档

### 2. 自动临时文件清理
- 自动清理 `tmpclaude-*-cwd` 临时文件
- 保留最新的 3 个文件
- 与主程序逻辑完全分离

### 3. 安全审查
- 自动检测硬编码密钥
- 死代码分析
- 依赖安全扫描

### 4. AI 策略生成
- 集成智谱 AI (GLM-4 Flash)
- 自动生成量化策略逻辑
- 支持可转债、期权等多种策略

---

## 快速开始

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置环境变量

```bash
# 复制配置模板
cp .env.example .env

# 编辑 .env 文件，填入你的 Token
# TUSHARE_TOKEN=your_token_here
# ZHIPU_API_KEY=your_api_key_here
```

### 运行主程序

```bash
# 智能查询助手
python src/smart_query.py

# AI 对话
python src/zhipu_chat.py

# 策略生成测试
python src/test_strategy_gen.py
```

---

## 完整工作流

### 工作流 1: 开发新功能

```bash
# 1. 使用智能查询找到所需 API
python src/smart_query.py
> 搜索: "日线"

# 2. 编写代码（自动清理已集成）
# 在主程序中添加 @auto_cleanup 装饰器

# 3. 运行安全审查
/security-review

# 4. 清理死代码
/refactor-clean

# 5. 提交代码
git add .
git commit -m "feat: 添加新功能"
git push
```

### 工作流 2: 自动清理临时文件

#### 方法 1: 使用装饰器（推荐）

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

#### 方法 2: 手动运行清理工具

```bash
# 查看将要删除的文件（模拟运行）
python scripts/cleanup_temp_files.py --dry-run

# 实际执行清理
python scripts/cleanup_temp_files.py

# 保留最新 5 个文件
python scripts/cleanup_temp_files.py --keep 5

# 静默模式
python scripts/cleanup_temp_files.py --quiet
```

#### 方法 3: 使用 atexit（程序退出时自动执行）

```python
import atexit
from src.utils.auto_cleanup import cleanup_on_exit

# 注册退出时清理
atexit.register(cleanup_on_exit, keep_count=3, quiet=True)

def main():
    # 你的代码...
    pass

if __name__ == "__main__":
    main()
```

### 工作流 3: 安全审查流程

```bash
# 1. 运行安全审查
/security-review

# 2. 查看详细报告
cat .reports/dead-code-analysis.md

# 3. 修复发现的问题
# - 删除硬编码密钥
# - 添加 .gitignore
# - 删除未使用的导入

# 4. 验证修复
/security-review
```

### 工作流 4: 代码清理流程

```bash
# 1. 运行死代码分析
/refactor-clean

# 2. 查看分析报告
cat .reports/dead-code-analysis.md

# 3. 执行安全清理
# - 删除临时文件
# - 删除未使用的导入
# - 添加 .gitignore

# 4. 验证清理结果
ls tmpclaude-*-cwd  # 应该只剩 3 个或更少
```

---

## 项目结构

```
tushare接口精准查询/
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
├── .reports/
│   └── dead-code-analysis.md     # 代码分析报告
├── tests/                         # 测试目录（待添加）
├── .env                          # 环境变量（不提交）
├── .env.example                  # 环境变量模板
├── .gitignore                    # Git 忽略规则
├── requirements.txt              # 项目依赖
└── README.md                     # 项目说明
```

---

## 核心模块说明

### 1. 智能查询模块 (`smart_query.py`)

**功能**:
- 交互式搜索 TuShare API
- 查看 API 详细信息
- 生成代码模板
- 列出所有可用 API

**使用**:
```bash
python src/smart_query.py
```

**命令**:
- 直接输入关键词 - 搜索 API
- `info <API名>` - 查看详细信息
- `code <API名>` - 生成代码模板
- `list` - 查看所有 API
- `help` - 显示帮助
- `exit` - 退出

### 2. 自动清理模块 (`auto_cleanup.py`)

**功能**:
- 自动清理临时文件
- 保留最新的 N 个文件
- 与主程序逻辑分离
- 异常安全

**配置**:
```python
@auto_cleanup(
    keep_count=3,    # 保留文件数量
    quiet=True       # 静默模式
)
```

**工作原理**:
1. 主程序执行完成（成功或失败）
2. 自动扫描 `tmpclaude-*-cwd` 文件
3. 如果文件数 > keep_count，触发清理
4. 按修改时间排序，删除最旧的文件
5. 保留最新的 keep_count 个文件

### 3. API 查询助手 (`api_helper.py`)

**功能**:
- 内置 TuShare API 目录
- 支持关键词搜索
- 自动生成调用代码
- 提供参数说明

**API 分类**:
- 股票数据（stock_basic, daily, weekly, monthly）
- 财务数据（income, balancesheet, cashflow）
- 市场数据（index_basic, index_daily, moneyflow）
- 可转债（cb_basic, cb_daily）
- 基金数据（fund_basic, fund_nav）
- 期货/期权（fut_basic, opt_basic）
- 港美股（hk_basic, us_basic）
- 宏观经济（shibor, cn_m）

### 4. 智谱 AI 助手 (`zhipu_helper.py`)

**功能**:
- 集成 GLM-4 Flash 模型
- 生成量化策略逻辑
- 支持自定义 system prompt
- 自动错误处理

**使用**:
```python
from src.utils.zhipu_helper import ZhipuHelper

helper = ZhipuHelper()
response = helper.chat("请解释可转债三低一高策略")
print(response)
```

---

## 配置说明

### 环境变量 (`.env`)

```bash
# TuShare API 配置
TUSHARE_TOKEN=your_tushare_token_here

# 智谱 AI 配置
ZHIPU_API_KEY=your_zhipu_api_key_here
ZHIPU_MODEL=glm-4-flash
```

### 清理配置

在代码中配置：
```python
@auto_cleanup(
    keep_count=3,    # 保留最新 3 个文件
    quiet=True       # 静默模式（不输出清理信息）
)
```

或使用命令行：
```bash
python scripts/cleanup_temp_files.py --keep 5 --quiet
```

---

## 安全最佳实践

### 1. 密钥管理
- ✅ 使用 `.env` 文件存储密钥
- ✅ 将 `.env` 添加到 `.gitignore`
- ✅ 提供 `.env.example` 模板
- ❌ 永远不要硬编码密钥

### 2. 代码清理
- ✅ 定期运行 `/refactor-clean`
- ✅ 删除未使用的导入
- ✅ 清理临时文件
- ✅ 保持代码整洁

### 3. 安全审查
- ✅ 提交前运行 `/security-review`
- ✅ 检查硬编码密钥
- ✅ 验证输入验证
- ✅ 审查错误处理

---

## 常见问题

### Q1: 如何获取 TuShare Token？
访问 https://tushare.pro/register 注册并获取 Token。

### Q2: 临时文件是什么？
`tmpclaude-*-cwd` 是 Claude Code 创建的临时会话文件，记录工作目录路径。

### Q3: 为什么需要自动清理？
防止项目目录被大量临时文件污染，保持项目整洁。

### Q4: 清理会影响主程序吗？
不会。清理逻辑与主程序完全分离，清理失败不会影响主程序执行。

### Q5: 如何自定义保留文件数量？
使用 `@auto_cleanup(keep_count=5)` 或命令行 `--keep 5`。

### Q6: 如何查看清理日志？
使用 `quiet=False` 或不加 `--quiet` 参数。

---

## 开发指南

### 添加新功能

1. 在 `src/` 下创建新模块
2. 添加 `@auto_cleanup` 装饰器
3. 编写单元测试（推荐）
4. 运行安全审查
5. 更新文档

### 集成自动清理

```python
# 方法 1: 装饰器
from src.utils.auto_cleanup import auto_cleanup

@auto_cleanup(keep_count=3, quiet=True)
def main():
    # 你的代码
    pass

# 方法 2: 手动调用
from src.utils.auto_cleanup import cleanup_on_exit

def main():
    # 你的代码
    pass

if __name__ == "__main__":
    main()
    cleanup_on_exit(keep_count=3)

# 方法 3: atexit
import atexit
from src.utils.auto_cleanup import cleanup_on_exit

atexit.register(cleanup_on_exit, keep_count=3, quiet=True)
```

---

## 测试

### 运行测试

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

## 贡献指南

1. Fork 项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: 添加某个功能'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

---

## 更新日志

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

## 许可证

MIT License

---

## 联系方式

- GitHub: https://github.com/keycool/tushare-query
- Issues: https://github.com/keycool/tushare-query/issues

---

**最后更新**: 2026-02-13
