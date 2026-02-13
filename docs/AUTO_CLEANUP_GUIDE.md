# 临时文件自动清理系统

## 📋 概述

自动清理 `tmpclaude-*-cwd` 临时文件的系统，保留最新的 3 个文件，防止项目目录被临时文件污染。

---

## 🗂️ 文件结构

```
项目根目录/
├── scripts/
│   └── cleanup_temp_files.py    # 独立清理工具
└── src/
    └── utils/
        └── auto_cleanup.py       # 自动清理装饰器
```

---

## 🚀 使用方法

### 方法 1: 使用装饰器（推荐）

在主程序函数上添加 `@auto_cleanup` 装饰器：

```python
from src.utils.auto_cleanup import auto_cleanup

@auto_cleanup(keep_count=3, quiet=True)
def main():
    """你的主程序逻辑"""
    print("执行主程序...")
    # 你的代码
    return "完成"

if __name__ == "__main__":
    main()
    # 程序结束后自动清理临时文件
```

**参数说明**:
- `keep_count`: 保留的最新文件数量（默认: 3）
- `quiet`: 是否静默执行（默认: True，不输出清理信息）

### 方法 2: 手动调用

在程序结束时手动调用清理函数：

```python
from src.utils.auto_cleanup import cleanup_on_exit

def main():
    """你的主程序逻辑"""
    print("执行主程序...")
    # 你的代码

if __name__ == "__main__":
    main()
    cleanup_on_exit(keep_count=3, quiet=False)
```

### 方法 3: 使用 atexit（程序退出时自动执行）

```python
import atexit
from src.utils.auto_cleanup import cleanup_on_exit

# 注册退出时清理
atexit.register(cleanup_on_exit, keep_count=3, quiet=True)

def main():
    """你的主程序逻辑"""
    print("执行主程序...")
    # 你的代码

if __name__ == "__main__":
    main()
    # 程序正常或异常退出时都会自动清理
```

### 方法 4: 独立运行清理工具

直接运行清理脚本：

```bash
# 基本用法（保留最新 3 个）
python scripts/cleanup_temp_files.py

# 保留最新 5 个
python scripts/cleanup_temp_files.py --keep 5

# 模拟运行（不实际删除）
python scripts/cleanup_temp_files.py --dry-run

# 静默模式
python scripts/cleanup_temp_files.py --quiet

# 指定项目目录
python scripts/cleanup_temp_files.py --project-root "E:\vibe coding\CC\tushare接口精准查询"
```

---

## 📝 应用示例

### 示例 1: 修改现有的 smart_query.py

```python
# 在文件开头添加导入
from utils.auto_cleanup import auto_cleanup

# 在 main 函数上添加装饰器
@auto_cleanup(keep_count=3, quiet=True)
def main():
    """主程序入口"""
    assistant = SmartQueryAssistant()
    assistant.interactive_search()

if __name__ == "__main__":
    main()
```

### 示例 2: 修改 zhipu_chat.py

```python
from utils.auto_cleanup import auto_cleanup

@auto_cleanup(keep_count=3, quiet=True)
def simple_chat():
    load_dotenv()
    # ... 原有代码 ...

if __name__ == "__main__":
    simple_chat()
    print("\n已退出对话。")
```

### 示例 3: 修改 test_strategy_gen.py

```python
from src.utils.auto_cleanup import auto_cleanup

@auto_cleanup(keep_count=3, quiet=False)  # 显示清理信息
def get_strategy_details():
    helper = ZhipuHelper()
    # ... 原有代码 ...

if __name__ == "__main__":
    get_strategy_details()
```

---

## ⚙️ 工作原理

1. **检测**: 扫描项目根目录下所有 `tmpclaude-*-cwd` 文件
2. **排序**: 按文件修改时间排序（最新的在前）
3. **判断**: 如果文件数量 > 保留数量（默认 3），触发清理
4. **清理**: 删除最旧的文件，保留最新的 N 个
5. **日志**: 记录清理操作（可选）

---

## 🔧 配置选项

### 全局配置

可以在项目中创建配置文件 `cleanup_config.py`：

```python
# cleanup_config.py
KEEP_COUNT = 3          # 保留文件数量
QUIET_MODE = True       # 静默模式
AUTO_CLEANUP = True     # 是否自动清理
```

### 环境变量配置

```bash
# .env 文件
CLEANUP_KEEP_COUNT=3
CLEANUP_QUIET=true
```

---

## 📊 清理日志示例

### 正常模式输出

```
2026-02-13 18:30:45 - INFO - 发现 8 个临时文件，将保留最新的 3 个
2026-02-13 18:30:45 - INFO - 已删除: tmpclaude-0369-cwd
2026-02-13 18:30:45 - INFO - 已删除: tmpclaude-0483-cwd
2026-02-13 18:30:45 - INFO - 已删除: tmpclaude-0af3-cwd
2026-02-13 18:30:45 - INFO - 已删除: tmpclaude-19ff-cwd
2026-02-13 18:30:45 - INFO - 已删除: tmpclaude-2305-cwd
2026-02-13 18:30:45 - INFO - 保留的文件:
2026-02-13 18:30:45 - INFO -   ✓ tmpclaude-c49a-cwd
2026-02-13 18:30:45 - INFO -   ✓ tmpclaude-9a0f-cwd
2026-02-13 18:30:45 - INFO -   ✓ tmpclaude-6790-cwd

==================================================
清理摘要:
  总文件数: 8
  保留文件: 3
  删除文件: 5
==================================================
```

### 静默模式输出

```
[自动清理] 已删除 5 个旧临时文件
```

---

## 🛡️ 安全特性

1. **非侵入式**: 清理失败不会影响主程序执行
2. **异常处理**: 所有清理操作都有异常捕获
3. **日志记录**: 记录所有清理操作，便于追踪
4. **模拟模式**: 支持 `--dry-run` 预览将要删除的文件
5. **独立运行**: 清理逻辑与主程序完全分离

---

## 🧪 测试

### 测试清理功能

```bash
# 1. 创建测试文件
touch tmpclaude-test1-cwd tmpclaude-test2-cwd tmpclaude-test3-cwd tmpclaude-test4-cwd tmpclaude-test5-cwd

# 2. 运行清理（模拟）
python scripts/cleanup_temp_files.py --dry-run

# 3. 实际清理
python scripts/cleanup_temp_files.py

# 4. 验证结果
ls tmpclaude-*-cwd
```

### 测试装饰器

```python
# test_auto_cleanup.py
from src.utils.auto_cleanup import auto_cleanup

@auto_cleanup(keep_count=3, quiet=False)
def test_function():
    print("测试函数执行中...")
    return "测试完成"

if __name__ == "__main__":
    result = test_function()
    print(f"返回值: {result}")
```

---

## 📌 注意事项

1. **首次使用**: 第一次运行时，如果临时文件 ≤ 3 个，不会触发清理
2. **文件命名**: 只清理 `tmpclaude-*-cwd` 格式的文件
3. **保留策略**: 基于文件修改时间，保留最新的文件
4. **权限问题**: 确保程序有删除文件的权限
5. **并发安全**: 如果多个程序同时运行，可能会有竞争条件

---

## 🔄 定期清理（可选）

### 使用 Windows 任务计划程序

1. 打开"任务计划程序"
2. 创建基本任务
3. 触发器：每天或每周
4. 操作：启动程序
   - 程序：`python`
   - 参数：`scripts/cleanup_temp_files.py --quiet`
   - 起始于：项目根目录

### 使用 cron（Linux/Mac）

```bash
# 每天凌晨 2 点清理
0 2 * * * cd /path/to/project && python scripts/cleanup_temp_files.py --quiet
```

---

## 🆘 故障排除

### 问题 1: 导入失败

**错误**: `ModuleNotFoundError: No module named 'cleanup_temp_files'`

**解决**:
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / 'scripts'))
```

### 问题 2: 权限错误

**错误**: `PermissionError: [WinError 32] 另一个程序正在使用此文件`

**解决**: 确保没有其他程序正在使用这些临时文件

### 问题 3: 清理不生效

**检查**:
1. 确认临时文件数量 > 保留数量
2. 检查文件命名是否匹配 `tmpclaude-*-cwd`
3. 运行 `--dry-run` 查看将要删除的文件

---

## 📚 API 参考

### TempFileCleanup 类

```python
class TempFileCleanup:
    def __init__(self, project_root: str = None, keep_count: int = 3)
    def get_temp_files(self) -> List[Tuple[Path, float]]
    def cleanup(self, dry_run: bool = False) -> dict
    def should_cleanup(self) -> bool
```

### auto_cleanup 装饰器

```python
@auto_cleanup(keep_count=3, quiet=True)
def your_function():
    pass
```

### cleanup_on_exit 函数

```python
cleanup_on_exit(keep_count=3, quiet=True)
```

---

## 📄 许可证

本清理系统作为项目的一部分，遵循项目的许可证。

---

**最后更新**: 2026-02-13
