#!/usr/bin/env python3
"""
临时文件自动清理工具
Automatic Cleanup Utility for Temporary Files

功能：
- 自动清理 tmpclaude-* 开头的临时文件
- 保留最新的 3 个文件
- 当临时文件超过 3 个时自动触发清理

作者：Claude Code
创建日期：2026-02-13
"""

import os
import glob
from pathlib import Path
from typing import List, Tuple
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class TempFileCleanup:
    """临时文件清理器"""

    def __init__(self, project_root: str = None, keep_count: int = 3):
        """
        初始化清理器

        Args:
            project_root: 项目根目录，默认为当前目录
            keep_count: 保留的最新文件数量，默认为 3
        """
        self.project_root = Path(project_root) if project_root else Path.cwd()
        self.keep_count = keep_count
        self.pattern = "tmpclaude-*-cwd"

    def get_temp_files(self) -> List[Tuple[Path, float]]:
        """
        获取所有临时文件及其修改时间

        Returns:
            [(文件路径, 修改时间)] 的列表
        """
        temp_files = []
        pattern_path = self.project_root / self.pattern

        for file_path in glob.glob(str(pattern_path)):
            path = Path(file_path)
            if path.is_file():
                mtime = path.stat().st_mtime
                temp_files.append((path, mtime))

        # 按修改时间降序排序（最新的在前）
        temp_files.sort(key=lambda x: x[1], reverse=True)
        return temp_files

    def cleanup(self, dry_run: bool = False) -> dict:
        """
        执行清理操作

        Args:
            dry_run: 如果为 True，只显示将要删除的文件，不实际删除

        Returns:
            清理结果统计
        """
        temp_files = self.get_temp_files()
        total_count = len(temp_files)

        result = {
            'total_files': total_count,
            'kept_files': 0,
            'deleted_files': 0,
            'deleted_list': [],
            'kept_list': []
        }

        # 如果文件数量不超过保留数量，不需要清理
        if total_count <= self.keep_count:
            logger.info(f"临时文件数量 ({total_count}) 未超过阈值 ({self.keep_count})，无需清理")
            result['kept_files'] = total_count
            result['kept_list'] = [str(f[0].name) for f in temp_files]
            return result

        # 保留最新的文件
        files_to_keep = temp_files[:self.keep_count]
        files_to_delete = temp_files[self.keep_count:]

        result['kept_files'] = len(files_to_keep)
        result['deleted_files'] = len(files_to_delete)
        result['kept_list'] = [str(f[0].name) for f in files_to_keep]
        result['deleted_list'] = [str(f[0].name) for f in files_to_delete]

        logger.info(f"发现 {total_count} 个临时文件，将保留最新的 {self.keep_count} 个")

        # 删除旧文件
        for file_path, _ in files_to_delete:
            if dry_run:
                logger.info(f"[DRY RUN] 将删除: {file_path.name}")
            else:
                try:
                    file_path.unlink()
                    logger.info(f"已删除: {file_path.name}")
                except Exception as e:
                    logger.error(f"删除失败 {file_path.name}: {e}")
                    result['deleted_files'] -= 1

        # 显示保留的文件
        if files_to_keep:
            logger.info(f"保留的文件:")
            for file_path, _ in files_to_keep:
                logger.info(f"  ✓ {file_path.name}")

        return result

    def should_cleanup(self) -> bool:
        """
        检查是否需要执行清理

        Returns:
            如果临时文件数量超过阈值，返回 True
        """
        temp_files = self.get_temp_files()
        return len(temp_files) > self.keep_count


def main():
    """主函数 - 可以独立运行"""
    import argparse

    parser = argparse.ArgumentParser(
        description='清理 tmpclaude-* 临时文件，保留最新的几个'
    )
    parser.add_argument(
        '--keep',
        type=int,
        default=3,
        help='保留的最新文件数量（默认: 3）'
    )
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='模拟运行，不实际删除文件'
    )
    parser.add_argument(
        '--project-root',
        type=str,
        default=None,
        help='项目根目录（默认: 当前目录）'
    )
    parser.add_argument(
        '--quiet',
        action='store_true',
        help='静默模式，只输出错误'
    )

    args = parser.parse_args()

    # 设置日志级别
    if args.quiet:
        logger.setLevel(logging.ERROR)

    # 创建清理器并执行
    cleaner = TempFileCleanup(
        project_root=args.project_root,
        keep_count=args.keep
    )

    # 检查是否需要清理
    if not cleaner.should_cleanup():
        if not args.quiet:
            print(f"✓ 临时文件数量正常，无需清理")
        return 0

    # 执行清理
    result = cleaner.cleanup(dry_run=args.dry_run)

    # 输出摘要
    if not args.quiet:
        print(f"\n{'='*50}")
        print(f"清理摘要:")
        print(f"  总文件数: {result['total_files']}")
        print(f"  保留文件: {result['kept_files']}")
        print(f"  删除文件: {result['deleted_files']}")
        print(f"{'='*50}")

    return 0


if __name__ == "__main__":
    exit(main())
