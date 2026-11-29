# E2Studio IA

Manual vivo de ferramentas, skills e modelos de IA da E2Studio IA, com workflows por objetivo e kits por profissão.

## Comandos

| Comando | O que faz |
|---|---|
| `/e2-guia` | Mostra o que o plugin faz e qual comando usar |
| `/e2-consultar` | Aconselha ferramentas, workflows e kits; compara opções |
| `/e2-novo-projeto` | Monta um projeto a partir de um workflow, com instalação guiada |
| `/e2-proposta` | Transforma o pedido de um cliente em proposta com ferramentas, custos e prazos |
| `/e2-adicionar` | Incorpora uma URL nova ao manual e reestrutura workflows, profissões e site |
| `/e2-revisar` | Confere estrelas, links, segurança, lacunas e duplicados |
| `/e2-site` | Abre, gera ou redesenha o site do manual |
| `/e2-publicar` | Gera nova versão: site, commit no GitHub e novo arquivo do plugin |

## Pastas

- GitHub `flavioesio/e2studio-tools-ia`: fonte oficial.
- Mac: `~/Documents/esio-estudio-ia/e2studio-tools-ia` (plugins gerados em `dist/`).

## Como as atualizações funcionam

O plugin instalado só é lido. As mudanças acontecem no repositório `flavioesio/e2studio-tools-ia` no GitHub (cópia de trabalho). Cada atualização roda o `/e2-publicar`, que faz o commit, republica o site e gera um novo `e2studio-ia-<versão>.plugin` para instalar.

## Conteúdo

- `skills/`: os 8 comandos.
- `manual/`: o catálogo (`data/catalog.json`), as regras (`CLAUDE.md`), os scripts, o modelo do site e o site gerado (`docs/index.html`, abre sem internet), exceto os arquivos .zip de download das skills sem URL pública: eles ficam no repositório (`docs/assets/downloads/`) e no site publicado, porque o upload de plugins não aceita zip dentro de zip.

## Regras

Grátis e local primeiro. Nada pago ou que gaste créditos sem aprovação. SkillSpector antes de instalar skill ou plugin de terceiros. Nunca inventar dados.
