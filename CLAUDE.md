# E2Studio IA — Ferramentas & Workflows: instruções para o Claude

Este repositório é o catálogo vivo de ferramentas, skills e modelos de IA da E2Studio IA, estúdio de IA e consultoria.
Responda sempre em português.

- **Fonte única:** `data/catalog.json`. Nunca edite `docs/index.html` nem `README.md` à mão: eles são gerados.
- **Gerar:** `python scripts/build.py` (valida os dados e regera o site e o README).
- **Estrelas:** `python scripts/update_github_stats.py` (a Action `update-stats` roda toda segunda).
- **Ficha a partir de um repo:** `python scripts/add_repo.py dono/repo --cat skill --area B --fonte R16 --write`.

## Regras de escolha
1. Grátis e local primeiro; pago só com o custo escrito.
2. O que já está instalado vem antes de instalar algo novo.
3. Antes de instalar skill ou plugin de terceiros, rode o SkillSpector (NVIDIA) nele e leia o repositório.
3b. Nunca instale, conecte ou gaste créditos (ElevenLabs, Higgsfield etc.) sem aprovação.
4. Nunca invente descrição, estrelas ou repositório.
5. **Só entra no catálogo o que foi compartilhado de verdade**: repositório, site, link ou ferramenta identificável que se possa usar. Se o vídeo só cita um nome (ou manda por DM) e não dá para achar a ferramenta, ela vai para `descartados` (id, nome, motivo, data), não para `ferramentas`. Uma fonte sem nenhuma ferramenta aproveitável também vai para `descartados`.
6. **Antes de descartar, procure de verdade**: (a) volte aos quadros do vídeo e leia a URL ou o nome do repositório que aparece na tela; (b) busque no GitHub (`/search/repositories`) com variações do nome; (c) faça uma busca na web (marketplaces de skills e plugins, inclusive o oficial da Anthropic). Só descarte se nada bater, e registre no motivo o que foi buscado.

## Quando o usuário mandar uma URL nova ("adiciona ao manual")
1. Leia `data/catalog.json` para saber o que já existe e qual é o próximo ID de fonte (R15, R16…).
2. Abra a URL:
   - **Repositório do GitHub:** rode `scripts/add_repo.py` (estrelas, licença, datas, criador, imagens do README).
   - **Reel ou vídeo (Instagram, TikTok, Facebook, YouTube):** use o navegador integrado. Legenda: `meta[property="og:description"]`
     (no Instagram, `fetch('/reel/<id>/')` numa aba do instagram.com traz várias de uma vez). Se a legenda não nomeia as
     ferramentas, extraia quadros do `<video>` (pause, mude `currentTime`, desenhe num canvas em grade, mostre e tire screenshot;
     recorte a área do texto quando for pequeno). Depois, ache o repositório oficial de cada ferramenta (busca do GitHub) e trate
     como no item anterior. Salve 1 quadro útil (sem rosto de pessoas) em `docs/assets/refs/rNN-<assunto>.jpg`.
   - **Site ou post:** WebFetch; confirme no site oficial.
3. Registre a fonte em `fontes` (id, data, autor, perfil, url, plataforma, engajamento, resumo, imagem).
4. Para cada ferramenta: se já existe, acrescente o ID da fonte em `fontes` e atualize os dados; se é nova, crie a ficha (esquema abaixo).
5. **Reestruture o cenário:** releia os workflows. Se a ferramenta nova for melhor numa etapa (mais grátis, mais estrelas,
   mais ativa, já instalada), troque-a no workflow e mencione a antiga nos passos como alternativa. Crie área de uso ou workflow
   novo se nenhum servir. Atualize `status` de ferramentas que mudaram.
6. Rode `scripts/build.py`, confira o site e rode o `/e2-publicar` (commit `Adiciona RNN: <resumo>`, push e novo `.plugin`).
7. Responda em poucas linhas: o que entrou, o que mudou nos workflows, o que ficou "Só no vídeo".

## Quando o usuário disser "novo projeto: <objetivo>"
Use o comando `/e2-novo-projeto` do plugin ou `python scripts/novo_projeto.py`. Ao mudar workflows, mantenha em cada um: `grupo`, `etapas` (principal + alternativas), `perguntas` (com `escolhe`), `pastas`, `passos` e `prompt`. Toda ferramenta nova precisa do campo `instalacao` com o comando oficial do README.

Leia o catálogo e devolva o portfólio: objetivo, entregável, workflow base (W1–W10) e adaptações, ferramentas por etapa
(com estrelas, custo e status), alternativas descartadas, o que instalar/aprovar, custo estimado e o primeiro passo com prompt pronto.

## Categorias (o que a ferramenta É) — fixas
skill · plugin · conector (MCP) · agente / pipeline · modelo de IA · motor / biblioteca · aplicativo · infraestrutura.
Pacotes de skills e catálogos de skills ficam em `skill` (com a tag `pacote` ou `catálogo`). "Instalado" é status, não categoria.
A **área de uso** (`areas`, A–M: vídeo, voz, Instagram, design…) diz para que serve e é só filtro secundário. Crie área nova se nenhuma servir; categoria nova só com o usuário.

## Esquema de uma ficha (`ferramentas[]`)
```json
{
 "id": "slug-unico", "nome": "Nome",
 "categoria": "skill | plugin | conector | agente | modelo | motor | aplicativo | infra",
 "area": "A–M (área de uso, ver `areas`)",
 "descricao": "1–2 frases em português, do que faz e para quê",
 "custo": "Grátis | Grátis local | Freemium | Pago | Desconhecido", "custo_detalhe": "licença ou preço",
 "onde_roda": "Claude Code | Claude | PC | Navegador | Conector…", "status": "Instalado | Conectado | Novo | Avaliar | Referência | Descartado",
 "confianca": "Verificado | Provável | Só no vídeo", "fontes": ["R1"], "workflows": ["W2"],
 "github": {"repo": "dono/repo", "url": "…", "stars": 0, "forks": 0, "license": "MIT", "updated": "AAAA-MM-DD", "created": "AAAA-MM-DD",
            "owner": "dono", "owner_url": "…", "owner_type": "User | Organization", "homepage": "…", "checked": "AAAA-MM-DD"},
 "site": "…", "criador": {"nome": "…", "url": "…"}, "instalar": "comando", "imagens": ["assets/img/x-1.jpg"], "tags": []
}
```

## Itens sem URL de referência
Se um item não tem repositório nem site, mas temos o arquivo (skill ou plugin instalado na conta, arquivo enviado pelo usuário), ele entra com download direto:
- empacote a pasta em `docs/assets/downloads/<id>.zip` (a pasta da skill na raiz do zip, com o SKILL.md dentro);
- preencha `download{arquivo, tipo: skill|plugin, pasta, arquivos, tamanho, como}` na ficha;
- o build recusa ficha sem URL e sem arquivo. Se não houver nem URL nem arquivo, o item vai para `descartados`.

## Empregos
`empregos` liga as ferramentas às profissões atendidas pelo estúdio (Marketing, Programação, Arquitetura, Fashion, Studio, Criador de Conteúdo, Marca, Influencer). Cada emprego tem `porque`, `rotina`, `nucleo` (kit essencial), `extras`, `workflows`, `primeiro_passo` e `lacuna`.
- Ao adicionar uma ferramenta nova, veja em quais empregos ela entra e escreva o `papel` dela ali (uma linha).
- Se uma URL nova cobre uma `lacuna`, atualize ou remova a lacuna.
- O campo `empregos` de cada ferramenta é recalculado pelo script; não edite à mão.

## Pastas
- Fonte oficial: GitHub `flavioesio/e2studio-tools-ia`.
- Pasta única no Mac: `~/Documents/e2studio-tools-ia`; plugins gerados em `dist/`.
- É um projeto separado: não coloque o manual nem `.plugin` dentro de outro repositório (como `~/Documents/esio-estudio-ia`).
- Sempre `git pull` antes de mudar; detalhes em `plugin/skills/e2-adicionar/references/copia-de-trabalho.md`.

## Plugin e2studio-ia
O repositório é a fonte do plugin. As skills ficam em `plugin/skills/` e o manifesto em `plugin/.claude-plugin/plugin.json`.
- `python scripts/empacotar_plugin.py --versao X.Y.Z` monta `dist/e2studio-ia-X.Y.Z.plugin` (skills + o manual inteiro em `manual/`).
- A versão fica em `e2studio.json` → `versao_plugin`. Patch para dados e URLs novas; minor para workflows, profissões, comandos ou layout.
- `dist/` não vai para o Git.
