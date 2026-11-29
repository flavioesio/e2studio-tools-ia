# Pastas do projeto E2Studio Tools IA

Há um só lugar oficial e uma só pasta no computador. Não crie outras cópias.

| O quê | Onde |
|---|---|
| Fonte oficial | GitHub `flavioesio/e2studio-tools-ia` (privado) |
| Pasta do projeto no Mac | `~/Documents/esio-estudio-ia/e2studio-tools-ia` |
| Arquivos do plugin gerados | `~/Documents/esio-estudio-ia/e2studio-tools-ia/dist/` (fora do Git) |
| Plugin instalado | Conta Claude do usuário (só leitura; atualizado por upload do `.plugin`) |

A pasta `~/Documents/esio-estudio-ia` é outro repositório, **público** (`esio-estudio-ia`). O `.gitignore` dela ignora `e2studio-tools-ia/` e `*.plugin`; nunca comite o manual nem plugins lá.

## Onde trabalhar (nesta ordem)

1. **Pasta atual**: se tem `data/catalog.json` e `e2studio.json`, é a cópia de trabalho.
2. **Pasta do projeto no Mac** `~/Documents/esio-estudio-ia/e2studio-tools-ia`:
   - no Claude Code ou terminal do Mac, use-a direto;
   - numa conversa na nuvem com o computador conectado, a shell do computador não tem as credenciais do GitHub: trabalhe no clone da nuvem (passo 3) e no fim copie o `.plugin` para `dist/` da pasta do Mac (pedindo acesso à pasta se preciso).
3. **Clone na sessão**: leia `repositorio` em `e2studio.json` (no plugin: `manual/e2studio.json`) e clone com o acesso ao GitHub da sessão (`gh`, ferramenta de repositórios da sessão ou git autenticado).

## Antes de mudar

- `git pull` (o GitHub é a verdade; a pasta do Mac ou o clone podem estar atrás).
- `git status` limpo. Se houver mudanças locais que não são suas, pergunte antes de seguir.

## Depois de mudar

Sempre `/e2-publicar`: commit + push, novo `.plugin` em `dist/` e na conversa. Se a mudança foi feita na nuvem, a pasta do Mac fica atrás até o próximo `git pull` lá; avise o usuário em uma linha.

## Nunca

- Editar os arquivos do plugin instalado.
- Forçar push (`--force`) ou reescrever o histórico.
- Commitar senhas, chaves ou arquivos `.plugin`.
