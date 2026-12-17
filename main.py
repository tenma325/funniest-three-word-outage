"""本番障害を三語のアラートで伝える試みの記録。

深夜の障害通知は、長ければ長いほど誰も読まない。
そこでアラート本文は三語だけに絞り、理由は括弧の中に
短く押し込める形にした。三語で「何が起きたか」を
突きつけ、括弧で「なぜか」を落とす二段構えである。
金曜日のデプロイという、誰もが一度はやらかす
定番の失敗を選んだのは、笑いが現場の実感から
生まれるからだ。プログラムは三語であること、
括弧付きの理由があること、140字以内であることを
確かめてから /output/entry.txt に書き出す。
開始後の再著者化では、このアラートを受け取った
オンコールの第一声を想像するヘルパーを加えた。
"""

from pathlib import Path

ENTRY = "Deploy Broke Everything (on a Friday, obviously)"


def alert_word_count(text: str) -> int:
    """Count only the words in the alert before the parenthesis.

    The bounty fixes the alert itself at three words, while
    the parenthetical reason is allowed to run a little
    longer, so the count must stop at the opening bracket
    rather than measuring the whole printed line.
    """
    head = text.split("(", 1)[0].strip()
    return len(head.split())


def outage_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the alert's shape.

    The signature mixes the alert word count with the total
    character length, so a draft that changes either the
    three-word head or the reason produces a new label.
    """
    return f"outage-{alert_word_count(text)}w-{len(text)}c"


def reason_note() -> str:
    """Return a short note on why Friday carries the joke.

    A deploy that breaks production is funnier, and more
    painfully familiar, when it lands on a Friday, because
    the weekend it ruins is the one everyone was counting
    on. The parenthesis therefore stays dry and obvious,
    as if the pager itself had given up explaining.
    """
    return "Friday is doing the heavy lifting in the parenthesis, as always."


def first_response() -> str:
    """Imagine the on-call engineer's first spoken response.

    Three-word alerts earn a three-beat reply in practice:
    a sigh, a laptop opening, and the rollback command. The
    imagined response keeps the same dry register as the
    alert itself, because nobody pages back in full sentences
    at the hour this alert is designed to arrive.
    """
    return "On-call replies: rolling back now, cancelling the weekend, in that order."


def main() -> None:
    # Verify the three-word head, the bracketed reason and the cap.
    assert alert_word_count(ENTRY) == 3, alert_word_count(ENTRY)
    assert "(" in ENTRY and ENTRY.endswith(")")
    assert len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars)")
    print(reason_note())
    print(first_response())


if __name__ == "__main__":
    main()
