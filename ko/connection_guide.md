---
title: "접속 방법"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Akatsuki 접속 방법: 패처

- Akatsuki 패처를 다운로드하세요. [여기](https://akatsuki.gg/patcher)에서 받을 수 있어요.
- Akatsuki 패처를 실행하세요.
- Akatsuki에서 osu!를 즐겨 보세요!

패처는 [개인정보 처리방침](https://akatsuki.gg/doc/privacy)에 설명된 대로 기술 정보를 저희에게 전송해요.

## Akatsuki 접속 방법: Windows 바로 가기

- 컴퓨터에서 `osu!.exe` 애플리케이션을 찾으세요.
- `osu!.exe` 파일을 마우스 오른쪽 버튼으로 클릭하고 **바로 가기 만들기**를 선택하세요.
- 새로 만든 바로 가기를 마우스 오른쪽 버튼으로 클릭하고 **속성**을 선택하세요.
- **속성** 창의 **대상** 칸에 `-devserver akatsuki.gg`를 추가하세요.
- **적용** 버튼을 클릭해 변경 사항을 저장하세요.
- **속성** 창을 닫으세요.
- 바로 가기로 게임을 실행하세요.
- Akatsuki에서 osu!를 즐겨 보세요!

[여기](https://youtu.be/vN8zqgmN_kI)에서 영상 가이드도 볼 수 있어요!

## Akatsuki 접속 방법: Linux 

- osu! 실행 스크립트를 여세요.
- `osu!.exe` 뒤에 `"$@"`가 없다면 추가하세요. 예를 들어 `wine osu\!.exe`를 `wine osu\!.exe "$@"`로 수정하면 돼요.
- 스크립트를 실행할 때 `-devserver akatsuki.gg`를 추가하세요. 예를 들어 평소에 `./osu.sh`로 osu!를 실행한다면 `./osu.sh -devserver akatsuki.gg`를 실행하세요.

Akatsuki에서만 플레이한다면 `"$@"`를 `-devserver akatsuki.gg`로 바꿔도 돼요. 이렇게 하면 플레이할 때마다 서버 주소를 입력하지 않아도 돼요!

## Akatsuki 접속 방법: macOS

### `osu!.exe`를 직접 실행하는 경우: 
- 파일 속성에서 **EXE Flags**를 찾으세요.
- 인수 입력란에 `-devserver akatsuki.gg`를 추가하세요.
- 변경 사항을 저장한 다음 평소처럼 실행하세요.
- Akatsuki에서 osu!를 즐겨 보세요!

### bat 파일(`execute.bat`)로 `osu!.exe`를 실행하는 경우:
- 파일 편집기에서 **bat 파일**을 여세요.
- start `C:\osu!\osu!.exe`와 같은 줄에 `-devserver akatsuki.gg`를 추가하세요.
- 변경 사항을 저장한 다음 평소처럼 실행하세요.
- Akatsuki에서 osu!를 즐겨 보세요!

## Bancho로 돌아가는 방법:

- osu!를 실행할 때 쓰는 바로 가기에서 `-devserver akatsuki.gg` 명령어를 삭제하세요.

바로 가기를 최소 2개 만들어 두는 걸 추천해요. 하나는 [공식 서버](https://osu.ppy.sh)용, 다른 하나는 Akatsuki용으로요. 보안상의 이유로 서버를 바꿀 때마다 로그인 정보를 다시 입력해야 해요.

## 문제 해결:

- 문제가 있다면 언제든지 [Discord](https://akatsuki.gg/discord)로 문의해 주세요!
