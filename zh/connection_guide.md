---
title: "如何连接"
reference_version: 97d1b88975a17b794a7e547469227598
---

## 如何连接到 Akatsuki:补丁程序

- 下载 Akatsuki 补丁程序,可以在[这里](https://akatsuki.gg/patcher)找到。
- 运行 Akatsuki 补丁程序。
- 尽情在 Akatsuki 上玩 osu! 吧!

补丁程序会向我们发送技术信息,详见我们的[隐私政策](https://akatsuki.gg/doc/privacy)。

## 如何连接到 Akatsuki:Windows 快捷方式

- 在电脑上找到 `osu!.exe` 应用程序。
- 右键点击 `osu!.exe` 文件,选择**创建快捷方式**。
- 右键点击刚创建的快捷方式,选择**属性**。
- 在**属性**窗口中,将 `-devserver akatsuki.gg` 添加到**目标**栏的末尾。
- 点击**应用**按钮保存更改。
- 关闭**属性**窗口。
- 通过这个快捷方式启动游戏。
- 尽情在 Akatsuki 上玩 osu! 吧!

你也可以在[这里](https://youtu.be/vN8zqgmN_kI)观看视频教程!

## 如何连接到 Akatsuki:Linux

- 打开你的 osu! 启动脚本。
- 如果 `osu!.exe` 后面还没有 `"$@"`,请加上。例如,将 `wine osu\!.exe` 改为 `wine osu\!.exe "$@"`。
- 运行脚本时,加上 `-devserver akatsuki.gg`。例如,如果你平时用 `./osu.sh` 启动 osu!,就运行 `./osu.sh -devserver akatsuki.gg`。

如果你只在 Akatsuki 上玩,可以把 `"$@"` 替换为 `-devserver akatsuki.gg`。这样就不用每次玩的时候都输入服务器地址了!

## 如何连接到 Akatsuki:macOS

### 如果你直接运行 `osu!.exe`:
- 在文件属性中找到 **EXE Flags**。
- 在参数框中添加 `-devserver akatsuki.gg`。
- 保存更改,然后照常运行。
- 尽情在 Akatsuki 上玩 osu! 吧!

### 如果你通过 bat 文件(`execute.bat`)运行 `osu!.exe`:
- 用文件编辑器打开这个 **bat 文件**。
- 在 start `C:\osu!\osu!.exe` 所在的那一行添加 `-devserver akatsuki.gg`。
- 保存更改,然后照常运行。
- 尽情在 Akatsuki 上玩 osu! 吧!

## 如何返回 Bancho:

- 从你用来启动 osu! 的快捷方式中删除 `-devserver akatsuki.gg` 命令。

建议至少保留两个快捷方式:一个用于[官方服务器](https://osu.ppy.sh),另一个用于 Akatsuki。出于安全原因,每次切换服务器时,你都需要重新输入登录信息。

## 疑难解答:

- 如果遇到任何问题,欢迎通过我们的 [Discord](https://akatsuki.gg/discord) 联系我们!
