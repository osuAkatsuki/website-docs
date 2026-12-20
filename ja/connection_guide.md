---
title: "接続方法"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Akatsukiへの接続方法：Patcher

- Akatsuki Patcherを[ここ](https://akatsuki.gg/patcher)からダウンロードします。
- Akatsuki Patcherを起動します。
- Akatsukiでosu!を楽しもう！

Patcherは、[プライバシーポリシー](https://akatsuki.gg/doc/privacy)に記載のとおり、技術的な情報を私たちに送信します。

## Akatsukiへの接続方法：Windowsのショートカット

- パソコン内の`osu!.exe`を探します。
- `osu!.exe`を右クリックし、**ショートカットの作成**を選びます。
- 作成されたショートカットを右クリックし、**プロパティ**を選びます。
- **プロパティ**の**リンク先**欄に`-devserver akatsuki.gg`を追加します。
- **適用**ボタンをクリックして変更を保存します。
- **プロパティ**ウィンドウを閉じます。
- ショートカットからゲームを起動します。
- Akatsukiでosu!を楽しもう！

[ここ](https://youtu.be/vN8zqgmN_kI)では動画での解説も見られます！

## Akatsukiへの接続方法：Linux

- osu!の起動スクリプトを開きます。
- `osu!.exe`の後ろに`"$@"`がまだなければ追加します。たとえば、`wine osu\!.exe`を`wine osu\!.exe "$@"`に変更します。
- スクリプトを起動するときに`-devserver akatsuki.gg`を付けます。たとえば、普段`./osu.sh`でosu!を起動しているなら、`./osu.sh -devserver akatsuki.gg`を実行します。

Akatsukiでしかプレイしないなら、`"$@"`を`-devserver akatsuki.gg`に置き換えてもかまいません。そうすれば、プレイするたびにサーバーのアドレスを入力する必要がなくなります！

## Akatsukiへの接続方法：macOS

### `osu!.exe`を直接起動している場合：
- ファイルのプロパティで**EXE Flags**を探します。
- 引数の入力欄に`-devserver akatsuki.gg`を追加します。
- 変更を保存し、いつもどおり起動します。
- Akatsukiでosu!を楽しもう！

### batファイル（`execute.bat`）から`osu!.exe`を起動している場合：
- **batファイル**をテキストエディタで開きます。
- start `C:\osu!\osu!.exe`と同じ行に`-devserver akatsuki.gg`を追加します。
- 変更を保存し、いつもどおり起動します。
- Akatsukiでosu!を楽しもう！

## Banchoに戻る方法：

- osu!の起動に使っているショートカットから`-devserver akatsuki.gg`を削除します。

[公式サーバー](https://osu.ppy.sh)用とAkatsuki用に、少なくとも2つのショートカットを用意しておくのがおすすめです。セキュリティ上の理由から、サーバーを切り替えるたびにログイン情報を入力し直す必要があります。

## 困ったときは：

- 何か問題があれば、私たちの[Discord](https://akatsuki.gg/discord)で気軽に連絡してください！
