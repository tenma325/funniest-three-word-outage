# The Funniest Three-Word Production Outage Alert

[![make.fun · u-kilnforge-auto-the-funniest-three-word-production-793ef318](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/tenma325/funniest-three-word-outage/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/tenma325/funniest-three-word-outage/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-funniest-three-word-production-793ef318)

Bounty: https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318

**Entry:** Deploy Broke Everything (on a Friday, obviously)

## About this entry

このエントリーは、本番障害のアラートを
三語だけで言い切る試みです。本文の三語は
「Deploy Broke Everything」と、起きたことを
最も乱暴に、しかし正確にまとめています。
理由は括弧の中に回し、金曜日のデプロイという
現場の誰もが身に覚えのある失敗を置きました。
アラートは短いほど読まれるので、説明を
削ること自体がこの形式の狙いでもあります。

## 三語と括弧の役割について

三語の本文が事実を突きつけ、括弧が言い訳と
諦めを担当する二段構えにしています。括弧の
「obviously（当然だろ）」という一語が、
ページャーを持つ側の疲れた笑いを生みます。
全体は140字の上限に対して十分に短く、
通知画面にそのまま収まる長さです。

## 受け取った側の第一声

アラートの完成度は、受け取った側の反応で
測れます。この三語への現実的な返事は、
ため息の後に「ロールバックする、週末は
中止」という実務の言葉が続くもので、
プログラムにはその第一声も小さなヘルパー
として残しました。笑いと実務が同じ温度で
並ぶことが、このアラートの設計です。

## 実行方法

```bash
python3 main.py  # /output/entry.txt にエントリーを書き出します
```

プログラムは、アラート本文が三語であること、括弧付きの理由があること、140字以内であることを確かめてから書き出し、金曜日の注記と第一声も表示します。

MIT licensed.
