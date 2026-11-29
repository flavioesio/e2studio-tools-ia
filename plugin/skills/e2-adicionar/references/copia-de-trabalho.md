# Cópia de trabalho do manual

Os arquivos de um plugin instalado não podem ser editados. Toda mudança no manual acontece numa **cópia de trabalho**: o clone do repositório GitHub `flavioesio/e2studio-tools-ia`.

## Como achar ou criar a cópia

1. **Pasta atual:** se a pasta de trabalho tem `data/catalog.json` e `e2studio.json`, ela é a cópia. Use-a.
2. **Pasta padrão:** procure `~/e2studio-tools-ia` e, se houver pastas conectadas do computador do usuário, procure `e2studio-tools-ia` nelas.
3. **Clonar:** leia `manual/e2studio.json` do plugin. Se `repositorio` estiver preenchido, clone com `git clone <repositorio> e2studio-tools-ia` (use o acesso ao GitHub disponível na sessão: `gh`, a ferramenta de repositórios da sessão ou o git já autenticado).
4. **Repositório ainda não existe** (`repositorio` vazio):
   - Copie a pasta `manual/` do plugin para `e2studio-ia/`, rode `git init` e faça o primeiro commit.
   - Peça ao usuário para criar um repositório **privado** e vazio chamado `e2studio-ia` no GitHub e mandar a URL. Se o `gh` estiver autenticado, ofereça criar com `gh repo create e2studio-ia --private --source . --push`, só depois de um "sim".
   - Grave a URL em `e2studio.json` → `repositorio` e faça o push.

## Antes de mudar

- `git pull` para pegar a versão mais nova.
- Confira se a cópia está limpa (`git status`). Se tiver mudanças de outra pessoa, pergunte antes de seguir.

## Nunca

- Editar os arquivos dentro da pasta do plugin instalado.
- Forçar push (`--force`) ou reescrever o histórico.
- Commitar arquivos com senhas ou chaves.
