"""
主程序包装器 - 自动清理临时文件
Main Program Wrapper with Automatic Cleanup

这个模块提供了一个装饰器，可以在任何主程序执行后自动清理临时文件。
使用方法：在主程序函数上添加 @auto_cleanup 装饰器即可。
"""

import functools
import sys
from pathlib import Path

# 添加 scripts 目录到路径
sys.path.insert(0, str(Path(__file__).parent.parent / 'scripts'))

try:
    from cleanup_temp_files import TempFileCleanup
except ImportError:
    # 如果导入失败，提供一个空的清理器
    class TempFileCleanup:
        def __init__(self, *args, **kwargs):
            pass

        def should_cleanup(self):
            return False

        def cleanup(self, *args, **kwargs):
            return {'deleted_files': 0}


def auto_cleanup(keep_count=3, quiet=True):
    """
    自动清理装饰器

    在被装饰的函数执行完成后，自动清理临时文件。

    Args:
        keep_count: 保留的最新文件数量（默认: 3）
        quiet: 是否静默执行（默认: True）

    使用示例:
        @auto_cleanup(keep_count=3)
        def main():
            # 你的主程序逻辑
            pass
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # 执行主程序
            result = None
            exception = None

            try:
                result = func(*args, **kwargs)
            except Exception as e:
                exception = e

            # 无论主程序是否成功，都尝试清理临时文件
            try:
                cleaner = TempFileCleanup(keep_count=keep_count)

                if cleaner.should_cleanup():
                    cleanup_result = cleaner.cleanup(dry_run=False)

                    if not quiet and cleanup_result['deleted_files'] > 0:
                        print(f"\n[自动清理] 已删除 {cleanup_result['deleted_files']} 个旧临时文件")
            except Exception as cleanup_error:
                # 清理失败不应该影响主程序
                if not quiet:
                    print(f"\n[警告] 临时文件清理失败: {cleanup_error}")

            # 如果主程序抛出异常，重新抛出
            if exception:
                raise exception

            return result

        return wrapper
    return decorator


# 提供一个简单的函数接口
def cleanup_on_exit(keep_count=3, quiet=True):
    """
    在程序退出时清理临时文件

    可以在主程序的最后调用此函数，或使用 atexit 注册。

    Args:
        keep_count: 保留的最新文件数量（默认: 3）
        quiet: 是否静默执行（默认: True）
    """
    try:
        cleaner = TempFileCleanup(keep_count=keep_count)

        if cleaner.should_cleanup():
            cleanup_result = cleaner.cleanup(dry_run=False)

            if not quiet and cleanup_result['deleted_files'] > 0:
                print(f"\n[自动清理] 已删除 {cleanup_result['deleted_files']} 个旧临时文件")
    except Exception as e:
        if not quiet:
            print(f"\n[警告] 临时文件清理失败: {e}")


if __name__ == "__main__":
    # 测试装饰器
    @auto_cleanup(keep_count=3, quiet=False)
    def test_main():
        print("主程序执行中...")
        return "完成"

    result = test_main()
    print(f"主程序返回: {result}")
