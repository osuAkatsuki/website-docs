---
title: "Solução de problemas do patcher"
reference_version: 2c257c8d4d199d982d9d25a02b0fb2fa
---

## Não consigo ativar os misses no relax/o fail no relax usando o patcher!
Se você não vê as duas opções "Akatsuki" no topo do menu de opções, é porque o patcher não foi realmente carregado no jogo. Isso geralmente acontece porque o Windows Defender identifica por engano os arquivos do patcher como maliciosos. Como não há muito que a gente possa fazer para resolver isso, a única forma de corrigir o problema é desativar o Windows Defender **temporariamente**:

- Abra as configurações da **Segurança do Windows**: abra o **Menu Iniciar** e digite "Segurança do Windows".
- Selecione **Proteção contra vírus e ameaças**.
- Em **Configurações de proteção contra vírus e ameaças**, selecione **Gerenciar configurações**.
- Desative a **Proteção em tempo real**.
- Baixe o patcher de novo na [página oficial de download](https://akatsuki.gg/patcher).

Vale lembrar que a proteção em tempo real será reativada automaticamente depois de algum tempo. Por isso, para evitar que o problema volte a acontecer, recomendamos excluir o arquivo do patcher da verificação do Windows Defender:

- No mesmo menu **Configurações de proteção contra vírus e ameaças**, role para baixo até encontrar **Exclusões**.
- Selecione **Adicionar ou remover exclusões** (talvez você precise conceder privilégios de administrador ao aplicativo).
- Selecione **Adicionar uma exclusão** > **Arquivo** e escolha o arquivo executável do patcher.
- Talvez você também precise excluir da verificação a pasta temporária, que também contém arquivos necessários para o patcher:
- Selecione **Adicionar uma exclusão** > **Pasta** e digite `%temp%` na barra de endereços, no topo.
- Clique em **Selecionar pasta**.

## Não consigo jogar nenhum beatmap usando o patcher! ("Beatmap could not be loaded successfully")
Para corrigir esse problema, você precisa localizar de novo a pasta do osu! pelo patcher:

- Abra o arquivo executável do patcher.
- Clique na opção **Locate** (localizar) e navegue até a pasta do osu!.
- Clique em **Selecionar pasta**.
- Inicie o osu! pelo patcher.

## Não consigo abrir o patcher! (OS Error 10061)
Você está tentando abrir uma versão antiga do patcher, que não tem mais suporte. Baixe a versão mais recente do patcher na [página oficial de download](https://akatsuki.gg/patcher).

## Ainda estou com problemas!
Se você ainda estiver com problemas depois de seguir este guia, abra um ticket no nosso [Discord](https://akatsuki.gg/discord) e descreva o problema. Faremos o possível para ajudar!
