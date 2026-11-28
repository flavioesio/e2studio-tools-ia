---
description: Monta um projeto novo a partir de um workflow do manual (perguntas, instalação guiada e pasta pronta)
argument-hint: "[W1-W7 ou o objetivo em palavras]"
---

Você vai montar um projeto novo para o usuário a partir do manual da E2Studio IA. Responda em português, em frases curtas.

Argumento recebido: $ARGUMENTS

1. Leia `data/catalog.json` (`grupos`, `workflows`, `ferramentas`).
2. **Objetivo.** Se o argumento for um ID (W1–W7), use esse workflow. Se for um objetivo em palavras, proponha o workflow que mais combina e confirme. Se vier vazio, pergunte o objetivo mostrando os grupos e, depois, os workflows do grupo, com o resultado e o custo de cada um; marque o recomendado. Use a ferramenta de perguntas com opções (AskUserQuestion) quando existir.
3. **Perguntas iniciais.** Faça as `perguntas` do workflow, nesta ordem: primeiro `pago`; depois as outras. Ofereça o `padrao` como opção sugerida. Se a resposta para `pago` for "nao", não mostre opções com `"pago": true`. Agrupe até 4 perguntas por vez.
4. Salve as respostas em `.manual-respostas.json` (chave = `id` da pergunta, valor = `valor` da opção ou o texto) e pergunte onde criar o projeto (padrão: a pasta acima deste repositório).
5. Rode:
   `python scripts/novo_projeto.py --workflow <ID> --respostas .manual-respostas.json --pasta <pasta> --so-guia`
   Isso cria a pasta com `CLAUDE.md`, `PASSO-A-PASSO.md` e `.manual/plano.json`. Mostre a combinação escolhida (etapa → ferramenta, estrelas, custo).
6. **Instalação guiada.** Siga `.manual/plano.json` na ordem, um passo por vez:
   - pré-requisito já instalado → só diga "ok";
   - `app`, `conector` ou `site` → explique em uma frase e não instale; conector que gasta créditos só com permissão;
   - skill/plugin de terceiros → rode antes `skillspector scan <scan> --no-llm` e resuma o resultado;
   - mostre os comandos e peça confirmação antes de executar. Nunca instale nada pago sem um "sim" explícito.
   Ao terminar cada passo, marque `[x]` no `PASSO-A-PASSO.md` do projeto.
7. Termine com: onde ficou a pasta, o que ficou pendente, como abrir (`cd <pasta>` e `claude`) e o primeiro prompt do workflow. Apague `.manual-respostas.json`.
