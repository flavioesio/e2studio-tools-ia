---
name: e2-guia
description: >
  This skill should be used when the user asks "como usar o e2studio", "o que o plugin faz",
  "quais comandos tem", "ajuda do manual", "por onde começo", "menu do e2studio", or seems lost
  about which E2Studio IA command fits what they want. It explains the plugin and routes to the right skill.
metadata:
  version: "0.1.6"
---

# Guia do E2Studio IA

Orient the user in Portuguese, in short sentences. The manual's data and rules live in the plugin's `manual/` folder (two levels above this skill's directory): `manual/data/catalog.json` and `manual/CLAUDE.md`.

## What to do

1. Read `manual/data/catalog.json` and count `ferramentas`, `workflows`, `empregos` and `fontes`, and read `atualizado`.
2. Show the menu below with the real counts. Keep it to one table plus one line per example.
3. If the user already said what they want, skip the menu and route directly to the matching skill.
4. End with one question: "O que você quer fazer agora?"

## Menu

| Comando | Para quê | Exemplo de pedido |
|---|---|---|
| `/e2-consultar` | Conselho: qual ferramenta, workflow ou kit usar para um objetivo ou profissão; comparar opções | "qual a melhor ferramenta grátis para legendas?" |
| `/e2-novo-projeto` | Montar um projeto a partir de um workflow, com perguntas, instalação guiada e pasta pronta | "novo projeto: reels sem aparecer" |
| `/e2-proposta` | Transformar o pedido de um cliente em proposta: escopo, ferramentas, custo e prazo | "cliente quer 8 reels por mês" |
| `/e2-adicionar` | Incorporar uma URL nova (GitHub, reel, vídeo, site) ao manual e reestruturar tudo | "adiciona ao manual: <url>" |
| `/e2-revisar` | Conferir o manual: estrelas, links, segurança, lacunas e duplicados | "revisa o manual" |
| `/e2-site` | Gerar, abrir ou publicar o site do manual e mudar o visual | "abre o site do manual" |
| `/e2-publicar` | Gerar nova versão: site, commit no GitHub e novo arquivo do plugin | "publica a versão nova" |

## Rules that apply to every command

- Free and local first; paid only with the cost written and the user's approval.
- Never use tools tied to the user's accounts or credits (ElevenLabs, Higgsfield, Metricool…) without asking first.
- Run SkillSpector (NVIDIA) before installing any third-party skill or plugin.
- Never invent descriptions, stars or repositories.
- Every update to the manual ends with `/e2-publicar`: GitHub + new plugin file.
