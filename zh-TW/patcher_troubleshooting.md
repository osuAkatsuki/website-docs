---
title: "Patcher 疑難排解"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## 使用 Patcher 時,無法啟用 Relax 的 Miss/失敗功能!
如果你在選項選單最上方沒有看到兩個「Akatsuki」選項,就表示 Patcher 其實沒有載入到遊戲中。這通常是因為 Windows Defender 把 Patcher 的檔案誤判為惡意程式。這件事我們能做的不多,唯一的解決方法是**暫時**關閉 Windows Defender:

- 開啟**開始功能表**,輸入「Windows 安全性」,打開 **Windows 安全性**設定選單。
- 選擇**病毒與威脅防護**。
- 在**病毒與威脅防護設定**下方,選擇**管理設定**。
- 關閉**即時保護**。
- 從[官方下載頁面](https://akatsuki.gg/patcher)重新下載 Patcher。

請注意,即時保護過一段時間後會自動重新開啟。為了避免問題再次發生,建議你把 Patcher 的檔案加入 Windows Defender 的排除項目:

- 在同一個**病毒與威脅防護設定**選單中往下捲動,直到看到**排除項目**。
- 選擇**新增或移除排除項目**(你可能需要允許應用程式使用系統管理員權限)。
- 選擇**新增排除項目** > **檔案**,然後選取 Patcher 的執行檔。
- 你可能還需要排除暫存資料夾,因為裡面也有 Patcher 需要的檔案:
- 選擇**新增排除項目** > **資料夾**,然後在上方的網址列輸入 `%temp%`。
- 點選**選擇資料夾**。

## 使用 Patcher 時,什麼圖譜都不能玩!(「Beatmap could not be loaded successfully」)
要解決這個問題,你必須用 Patcher 重新指定 osu! 資料夾的位置:

- 開啟 Patcher 的執行檔。
- 點選 **Locate**(尋找)選項,然後前往你的 osu! 資料夾。
- 點選**選擇資料夾**。
- 用 Patcher 啟動 osu!。

## 我無法啟動 Patcher!(OS Error 10061)
你啟動的是已經不再支援的舊版 Patcher。請從[官方下載頁面](https://akatsuki.gg/patcher)下載最新版的 Patcher。

## 我還是有問題!
如果你照著這份指南操作後還是有問題,請在我們的 [Discord](https://akatsuki.gg/discord) 開啟客服單(ticket),並描述你遇到的問題。我們會盡力幫忙!
