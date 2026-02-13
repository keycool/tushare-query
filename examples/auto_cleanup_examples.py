"""
示例：如何在主程序中集成自动清理功能
Example: How to integrate auto-cleanup in your main program
"""

import sys
import os
from pathlib import Path

# 添加项目根目录到路径
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.utils.auto_cleanup import auto_cleanup


# ============================================
# 示例 1: 使用装饰器（最简单）
# ============================================

@auto_cleanup(keep_count=3, quiet=True)
def example_1_with_decorator():
    """使用装饰器的示例"""
    print("示例 1: 使用装饰器")
    print("执行主程序逻辑...")

    # 你的主程序代码
    for i in range(3):
        print(f"  步骤 {i+1}")

    print("主程序完成！")
    return "成功"


# ============================================
# 示例 2: 手动调用清理
# ============================================

def example_2_manual_cleanup():
    """手动调用清理的示例"""
    from src.utils.auto_cleanup import cleanup_on_exit

    print("\n示例 2: 手动调用清理")
    print("执行主程序逻辑...")

    try:
        # 你的主程序代码
        for i in range(3):
            print(f"  步骤 {i+1}")

        print("主程序完成！")

    finally:
        # 无论成功或失败，都执行清理
        cleanup_on_exit(keep_count=3, quiet=False)


# ============================================
# 示例 3: 使用 atexit（程序退出时自动执行）
# ============================================

def example_3_with_atexit():
    """使用 atexit 的示例"""
    import atexit
    from src.utils.auto_cleanup import cleanup_on_exit

    # 注册退出时清理（只需注册一次）
    atexit.register(cleanup_on_exit, keep_count=3, quiet=True)

    print("\n示例 3: 使用 atexit")
    print("执行主程序逻辑...")

    # 你的主程序代码
    for i in range(3):
        print(f"  步骤 {i+1}")

    print("主程序完成！")
    print("（程序退出时会自动清理）")


# ============================================
# 示例 4: 条件清理（只在特定情况下清理）
# ============================================

@auto_cleanup(keep_count=5, quiet=False)  # 保留 5 个，显示清理信息
def example_4_conditional():
    """条件清理的示例"""
    print("\n示例 4: 条件清理")
    print("执行主程序逻辑...")

    # 你的主程序代码
    for i in range(3):
        print(f"  步骤 {i+1}")

    print("主程序完成！")


# ============================================
# 示例 5: 集成到现有的 smart_query.py
# ============================================

def example_5_integrate_smart_query():
    """展示如何集成到 smart_query.py"""
    print("\n示例 5: 集成到 smart_query.py")
    print("=" * 60)
    print("修改前的代码:")
    print("-" * 60)
    print("""
def main():
    assistant = SmartQueryAssistant()
    assistant.interactive_search()

if __name__ == "__main__":
    main()
    """)

    print("\n" + "=" * 60)
    print("修改后的代码:")
    print("-" * 60)
    print("""
from utils.auto_cleanup import auto_cleanup

@auto_cleanup(keep_count=3, quiet=True)
def main():
    assistant = SmartQueryAssistant()
    assistant.interactive_search()

if __name__ == "__main__":
    main()
    """)
    print("=" * 60)
    print("\n只需添加 2 行代码即可！")


# ============================================
# 示例 6: 异常处理（清理不影响主程序）
# ============================================

@auto_cleanup(keep_count=3, quiet=False)
def example_6_with_exception():
    """展示异常处理"""
    print("\n示例 6: 异常处理")
    print("执行主程序逻辑...")

    try:
        for i in range(3):
            print(f"  步骤 {i+1}")
            if i == 2:
                raise ValueError("模拟错误")
    except ValueError as e:
        print(f"  捕获异常: {e}")
        print("  即使出错，清理仍会执行")
        raise  # 重新抛出异常


# ============================================
# 主函数：运行所有示例
# ============================================

def main():
    """运行所有示例"""
    print("=" * 60)
    print("临时文件自动清理 - 使用示例")
    print("=" * 60)

    # 示例 1
    result = example_1_with_decorator()
    print(f"返回值: {result}\n")

    # 示例 2
    example_2_manual_cleanup()

    # 示例 3
    example_3_with_atexit()

    # 示例 4
    example_4_conditional()

    # 示例 5
    example_5_integrate_smart_query()

    # 示例 6（会抛出异常，但清理仍会执行）
    try:
        example_6_with_exception()
    except ValueError:
        print("  异常已处理，程序继续运行\n")

    print("=" * 60)
    print("所有示例运行完成！")
    print("=" * 60)


if __name__ == "__main__":
    main()
