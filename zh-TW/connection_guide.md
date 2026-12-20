---
title: "如何連線"
reference_version: 97d1b88975a17b794a7e547469227598
---

## 如何連線到 Akatsuki:Patcher

- 下載 Akatsuki Patcher,可以在[這裡](https://akatsuki.gg/patcher)取得。
- 執行 Akatsuki Patcher。
- 盡情在 Akatsuki 玩 osu! 吧!

Patcher 會傳送技術資訊給我們,詳情請見我們的[隱私權政策](https://akatsuki.gg/doc/privacy)。

## 如何連線到 Akatsuki:Windows 捷徑

- 在電腦上找到 `osu!.exe` 應用程式。
- 在 `osu!.exe` 檔案上按一下滑鼠右鍵,然後選擇**建立捷徑**。
- 在剛建立的捷徑上按一下滑鼠右鍵,然後選擇**內容**。
- 在**內容**視窗的**目標**欄位中加上 `-devserver akatsuki.gg`。
- 按一下**套用**按鈕來儲存變更。
- 關閉**內容**視窗。
- 用這個捷徑啟動遊戲。
- 盡情在 Akatsuki 玩 osu! 吧!

你也可以在[這裡](https://youtu.be/vN8zqgmN_kI)觀看教學影片!

## 如何連線到 Akatsuki:Linux 

- 開啟你的 osu! 啟動腳本。
- 如果 `osu!.exe` 後面還沒有 `"$@"`,請加上去。例如,把 `wine osu\!.exe` 改成 `wine osu\!.exe "$@"`。
- 執行腳本時,加上 `-devserver akatsuki.gg`。例如,如果你平常用 `./osu.sh` 啟動 osu!,就改為執行 `./osu.sh -devserver akatsuki.gg`。

如果你只在 Akatsuki 玩,可以把 `"$@"` 換成 `-devserver akatsuki.gg`。這樣就不用每次要玩的時候都輸入伺服器位址了!

## 如何連線到 Akatsuki:macOS

### 如果你是直接執行 `osu!.exe`: 
- 在檔案屬性中找到 **EXE Flags**。
- 在參數欄位中加上 `-devserver akatsuki.gg`。
- 儲存變更,然後照常執行。
- 盡情在 Akatsuki 玩 osu! 吧!

### 如果你是透過 bat 檔(`execute.bat`)執行 `osu!.exe`:
- 用檔案編輯器開啟 **bat 檔**。
- 在 start `C:\osu!\osu!.exe` 的同一行加上 `-devserver akatsuki.gg`。
- 儲存變更,然後照常執行。
- 盡情在 Akatsuki 玩 osu! 吧!

## 如何回到 Bancho:

- 從你用來啟動 osu! 的捷徑中移除 `-devserver akatsuki.gg` 指令。

建議至少保留兩個捷徑:一個用於[官方伺服器](https://osu.ppy.sh),另一個用於 Akatsuki。基於安全考量,每次切換伺服器時,你都需要重新輸入登入資訊。

## 疑難排解:

- 如果遇到任何問題,歡迎透過我們的 [Discord](https://akatsuki.gg/discord) 聯絡我們!
