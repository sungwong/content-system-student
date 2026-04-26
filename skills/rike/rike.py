#!/usr/bin/env python3
"""
系列写作助手 - 管理系列文章编号和格式
路径从 ~/.baoyu-skills/rike/config.md 读取
"""

import os
import glob
import re
from datetime import datetime


def load_config():
    """从配置文件读取设置"""
    config_path = os.path.expanduser("~/.baoyu-skills/rike/config.md")
    defaults = {
        "SERIES_DIR": None,
        "SERIES_NAME": "日课",
        "AUTHOR": "",
        "FILE_PATTERN": "{SERIES_NAME}{NUMBER}-{DATE}-{KEYWORD}.md",
        "HEADER_FORMAT": "#{SERIES_NAME} 今天是{DATE}，{AUTHOR}{SERIES_NAME}第{NUMBER}篇，关键词：{KEYWORD}。",
    }
    if not os.path.exists(config_path):
        return defaults

    with open(config_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            for key in defaults:
                if line.startswith(f"{key}:"):
                    value = line[len(key) + 1:].strip().strip('"').strip("'")
                    defaults[key] = value
    return defaults


def get_series_dir():
    config = load_config()
    path = config.get("SERIES_DIR")
    if not path:
        raise RuntimeError(
            "未配置 SERIES_DIR。请在 ~/.baoyu-skills/rike/config.md 中设置系列文章目录路径。"
        )
    return os.path.expanduser(path)


def get_latest_number():
    """扫描目录，获取最大编号"""
    series_dir = get_series_dir()
    config = load_config()
    series_name = config["SERIES_NAME"]
    files = glob.glob(os.path.join(series_dir, f"{series_name}*.md"))

    max_num = 0
    for f in files:
        basename = os.path.basename(f)
        match = re.search(r'(\d+)', basename)
        if match:
            num = int(match.group(1))
            if num > max_num:
                max_num = num
    return max_num


def get_next_number():
    return get_latest_number() + 1


def format_header(number, keyword):
    config = load_config()
    today = datetime.now()
    date_str = f"{today.year}-{today.month}-{today.day}"
    template = config["HEADER_FORMAT"]
    return (
        template
        .replace("{DATE}", date_str)
        .replace("{NUMBER}", str(number))
        .replace("{SERIES_NAME}", config["SERIES_NAME"])
        .replace("{AUTHOR}", config["AUTHOR"])
        .replace("{KEYWORD}", keyword)
    )


def create_filename(number, keyword):
    config = load_config()
    today = datetime.now()
    date_str = f"{today.year}{today.month:02d}{today.day:02d}"
    template = config["FILE_PATTERN"]
    return (
        template
        .replace("{DATE}", date_str)
        .replace("{NUMBER}", str(number))
        .replace("{SERIES_NAME}", config["SERIES_NAME"])
        .replace("{KEYWORD}", keyword)
    )


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("用法: rike <命令> [参数]")
        print("命令:")
        print("  latest              — 显示最新编号")
        print("  next                — 显示下一个编号")
        print("  header  <关键词>    — 生成标准开头")
        print("  filename <关键词>   — 生成文件名")
        sys.exit(1)

    cmd = sys.argv[1]

    try:
        if cmd == "latest":
            print(get_latest_number())
        elif cmd == "next":
            print(get_next_number())
        elif cmd == "header" and len(sys.argv) >= 3:
            keyword = sys.argv[2]
            next_num = get_next_number()
            print(format_header(next_num, keyword))
        elif cmd == "filename" and len(sys.argv) >= 3:
            keyword = sys.argv[2]
            next_num = get_next_number()
            print(create_filename(next_num, keyword))
        else:
            print("未知命令或参数不足")
    except RuntimeError as e:
        print(f"错误：{e}")
        sys.exit(1)
