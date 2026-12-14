import argparse
import csv
import logging
from pathlib import Path

from wcsv.core import count_lines, scan_python_files

logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """构建命令行参数解析器。"""
    parser = argparse.ArgumentParser(description="扫描目录下Python文件并统计行数，输出CSV报告")
    parser.add_argument("root", type=Path, help="要扫描的目录")
    parser.add_argument("-o", "--output", default="report.csv", help="CSV输出路径，默认 report.csv")
    parser.add_argument("-v", "--verbose", action="store_true", help="开启详细调试日志")
    parser.add_argument("-m", "--min-lines", type=int, default=0, help="只保留行数大于等于该值的文件，默认 0")
    return parser


def main(argv: list[str] | None = None) -> int:
    """wcsv 命令行入口。成功返回 0，失败返回 1。"""
    args = build_parser().parse_args(argv)

    # 设置日志级别
    log_level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(level=log_level, format="%(asctime)s %(levelname)s %(message)s")

    root: Path = args.root
    output: Path = Path(args.output)
    min_lines: int = args.min_lines
    # 校验目录
    if not root.is_dir():
        logger.error(f"目录不存在或者不是目录：%s", root)
        return 1

    # 收集结果：相对路径 + 行数
    rows = []
    for p in scan_python_files(root):
        line_num = count_lines(p)
        if line_num >= min_lines:
            rel_path = p.relative_to(root)
            rows.append([str(rel_path), line_num])
            logger.debug("文件 %s 行数：%d", rel_path, line_num)

    # 写入 csv
    try:
        with output.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["path", "lines"])
            writer.writerows(rows)
        logger.info(f"报告已写入：{output}")
    except Exception as e:
        logger.error(f"写入输出文件失败: {e}", exc_info=False)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
