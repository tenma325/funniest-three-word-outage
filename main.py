"""障害アラートは短さが正義である、という実験の記録。

午前3時の通知欄に長文は要らない。読む側は起きたばかりで、
知りたいのは深刻さの段階だけだ。だから本文は三語に固定し、
動詞・結果・範囲を一語ずつ割り当てた。理由の説明は本文の
仕事ではないので括弧へ追いやり、そこには金曜日という
現場の共通言語を置いた。金曜のデプロイで本番を壊すのは
誰もが一度は通る儀式であり、括弧の「obviously」は説明
ではなく共犯の合図として機能する。プログラムは三語で
あること、括弧の理由が付いていること、全体が140字以内
であることを確かめてから書き出す。
"""

from pathlib import Path

ENTRY = "Deploy Broke Everything (on a Friday, obviously)"


def head_word_total(text: str) -> int:
    """Count the words before the opening parenthesis only.

    The three-word rule governs the alert itself, while the
    bracketed reason is allowed its own small budget, so the
    count must stop where the bracket begins.
    """
    head = text.split("(", 1)[0].strip()
    return len(head.split())


def label_for(text: str = ENTRY) -> str:
    """Compose a label from the head count and total length.

    Any draft that changes the three-word head or stretches
    the reason produces a different label, which keeps the
    experiments distinguishable in a crowded log file.
    """
    return f"alert[{head_word_total(text)}w]total{len(text)}"


def why_friday_works() -> str:
    """Explain the casting choice behind the parenthesis.

    Friday is not decoration: a Friday outage confiscates a
    weekend that had plans, and every engineer reading the
    alert prices that loss instantly, without a single
    extra word of explanation from the sender.
    """
    return "Friday prices the damage for free: everyone counts the lost weekend."


def reply_it_earns() -> str:
    """Predict the first reply this alert will receive.

    Good alerts script their own response, and this one's
    reply is a rollback order followed by a cancelled plan,
    typed in the same flat tone the alert itself used.
    """
    return "Expected reply: rolling back now. Weekend is cancelled. Send coffee."


def main() -> None:
    assert head_word_total(ENTRY) == 3, head_word_total(ENTRY)
    assert "(" in ENTRY and ENTRY.endswith(")")
    assert len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"entry written ({len(ENTRY)} chars, {label_for()})")
    print(why_friday_works())
    print(reply_it_earns())


if __name__ == "__main__":
    main()
