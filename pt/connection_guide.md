---
title: "Como se conectar"
reference_version: 97d1b88975a17b794a7e547469227598
---

## Como se conectar ao Akatsuki: Patcher

- Baixe o Akatsuki Patcher, que você encontra [aqui](https://akatsuki.gg/patcher).
- Abra o Akatsuki Patcher.
- Divirta-se jogando osu! no Akatsuki!

O patcher nos envia informações técnicas, conforme descrito na nossa [política de privacidade](https://akatsuki.gg/doc/privacy).

## Como se conectar ao Akatsuki: Atalho do Windows

- Encontre o aplicativo `osu!.exe` no seu computador.
- Clique com o botão direito no arquivo `osu!.exe` e selecione **Criar atalho**.
- Clique com o botão direito no atalho que você acabou de criar e selecione **Propriedades**.
- Em **Propriedades**, adicione `-devserver akatsuki.gg` ao campo **Destino**.
- Clique no botão **Aplicar** para salvar as alterações.
- Feche a janela **Propriedades**.
- Abra o jogo pelo atalho.
- Divirta-se jogando osu! no Akatsuki!

Também temos um tutorial em vídeo [aqui](https://youtu.be/vN8zqgmN_kI)!

## Como se conectar ao Akatsuki: Linux 

- Abra o script que você usa para iniciar o osu!.
- Se ainda não houver `"$@"` depois de `osu!.exe`, adicione. Por exemplo, mude `wine osu\!.exe` para `wine osu\!.exe "$@"`.
- Ao iniciar o script, adicione `-devserver akatsuki.gg`. Por exemplo, se você costuma usar `./osu.sh` para iniciar o osu!, execute `./osu.sh -devserver akatsuki.gg`.

Se você joga exclusivamente no Akatsuki, pode substituir `"$@"` por `-devserver akatsuki.gg`. Assim, você não precisa digitar o endereço do servidor toda vez que quiser jogar!

## Como se conectar ao Akatsuki: macOS

### Se você executa o `osu!.exe` diretamente: 
- Procure por **EXE Flags** nas propriedades do arquivo.
- Adicione `-devserver akatsuki.gg` à caixa de argumentos.
- Salve as alterações e abra o jogo normalmente.
- Divirta-se jogando osu! no Akatsuki!

### Se você executa o `osu!.exe` por um arquivo bat (`execute.bat`):
- Abra o **arquivo bat** em um editor de arquivos.
- Adicione `-devserver akatsuki.gg` à mesma linha de start `C:\osu!\osu!.exe`.
- Salve as alterações e execute o arquivo normalmente.
- Divirta-se jogando osu! no Akatsuki!

## Como voltar para o Bancho:

- Remova o comando `-devserver akatsuki.gg` do atalho que você usa para iniciar o osu!.

Recomendamos manter pelo menos dois atalhos: um para o [servidor oficial](https://osu.ppy.sh) e outro para o Akatsuki. Por motivos de segurança, toda vez que trocar de servidor, você vai precisar digitar seus dados de login novamente.

## Solução de problemas:

- Se tiver qualquer problema, fique à vontade para falar com a gente no nosso [Discord](https://akatsuki.gg/discord)!
