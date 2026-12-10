"""The Printer Excuse Open 一行文案入口。

把一句打印机借口写入输出文件，无尾换行。文案只有一句话：
先立住设定（打印机能闻到截止日期），再用意外反转收尾
（它偏偏在最后五分钟忘了纸长什么样），避开卡纸、墨粉、
错误代码这类人人听过的老梗，口吻像站在机器前脱口而出的话。
输出须过 gate：UTF-8 文本、1-160 字符、非纯空白、单行。
"""

from pathlib import Path

LINE = (
    "My printer can smell a deadline, so it waits until the last "
    "five minutes to forget what paper looks like."
)


def _check(text: str) -> None:
    # 非空、非纯空白
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    # 单行：不含换行符
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # 恰好一个句号，且以句号结尾
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # 1-160 字符
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters")


def main() -> None:
    _check(LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
