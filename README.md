# E2Studio IA — Ferramentas & Workflows

Catálogo vivo de ferramentas, skills e modelos de IA para os projetos do estúdio. **97 ferramentas · 10 workflows · 24 URLs analisadas** · atualizado em 2026-12-07.

**Navegar:** abra `docs/index.html` no navegador (funciona offline) ou publique `docs/` no GitHub Pages.

**Atualizar:** cole uma URL no Claude e escreva "adiciona ao manual". Veja `CLAUDE.md`.

## Começar um projeto (um comando)

```bash
python scripts/novo_projeto.py            # pergunta o objetivo
python scripts/novo_projeto.py --workflow W2
```
Com o plugin **e2studio-ia** instalado: `/e2-novo-projeto` (ou `/e2-novo-projeto W2`). Todos os comandos: `/e2-guia`.

## Ferramentas por emprego

O catálogo é organizado pelo que cada coisa é (skill, plugin, modelo…) e os workflows pelo que você quer entregar. Esta seção cruza as duas coisas com quem faz o trabalho. A mesma ferramenta muda de papel conforme a profissão: o Photoshooting é lookbook para a moda, ensaio de produto para a marca e foto de perfil para o influencer. Separar por emprego serve para três coisas: mostrar só o que importa para aquela rotina, em vez de 86 opções; dar um kit inicial pronto para cada cliente ou vaga que o estúdio atender; e deixar claro onde o catálogo ainda não cobre a área.

### Marketing

Marketing vive de mensagem, pesquisa e número. Aqui ficam as ferramentas que posicionam a oferta, escrevem no formato certo, pesquisam o público e medem o resultado, sem as de produção pesada de vídeo.

**Rotina:** Posicionamento, campanhas, SEO, funil, conversão e relatório.  
**Workflows:** W8, W5, W7, W10  
**Primeiro passo:** Rode a product-marketing do marketing-skills-ch para criar o arquivo do negócio. Todo o resto usa esse arquivo.

| Kit | Ferramenta | Papel |
|---|---|---|
| Essencial | Marketing Skills (Corey Haines) | Arquivo do negócio, pesquisa de cliente, CRO e copy |
| Essencial | Marketing (Anthropic) | Plano de campanha, conteúdo por formato e revisão de marca |
| Essencial | OpenSEO | SEO sem pagar Semrush/Ahrefs |
| Essencial | Agent Reach | Pesquisa de público no Reddit, YouTube e X |
| Essencial | Metricool (conector) | Agenda e métricas das redes |
| Essencial | gravity-blueprint | Painel de linhas editoriais e conteúdos líderes |
| Para ir além | Sales (Anthropic) | Concorrentes e preparo de reunião |
| Para ir além | Zapier (plugin) | Liga Gmail, Planilhas e WhatsApp |
| Para ir além | Chatwoot | Atendimento multicanal |
| Para ir além | Cal.diy | Agenda de reuniões com leads |
| Para ir além | Hypit | Testar várias versões de um anúncio em vídeo |
| Para ir além | Arcads (conector + skills) | Anúncios em vídeo e imagem com IA e espionagem de anúncios dos concorrentes (pago) |
| Para ir além | Claude YouTube | Auditoria e ideias para YouTube |
| Para ir além | Claude no Chrome | Opera sites e gera imagens com as contas que você já usa |

### Programação

Quem programa precisa de um agente que escreva menos código e erre menos, memória entre sessões, custo de modelo baixo e segurança antes de instalar qualquer coisa. Por isso essa área junta produtividade do Claude Code, infraestrutura e construção de apps.

**Rotina:** Construir sites e apps, clonar produtos, corrigir bugs e automatizar o próprio fluxo.  
**Workflows:** W6, W9  
**Primeiro passo:** Instale o SkillSpector e o claude-mem, depois rode /novo-projeto W6.

| Kit | Ferramenta | Papel |
|---|---|---|
| Essencial | replica-skill (pacote) | Do mapeamento do app original ao deploy do clone |
| Essencial | Engineering (Anthropic) | Conserto guiado e documentação |
| Essencial | Product Management (Anthropic) | Especificação antes de construir |
| Essencial | Ponytail | Código só do tamanho necessário |
| Essencial | Claude-Mem | Memória entre sessões |
| Essencial | SkillSpector (NVIDIA) | Scanner de segurança antes de instalar |
| Para ir além | frontend-design | Direção visual da interface |
| Para ir além | UI Craft (Eduardo Calvo) | Telas sem cara de IA |
| Para ir além | Headroom | Comprime contexto e economiza tokens |
| Para ir além | FreeLLMAPI | Modelos grátis atrás de um endereço só, para testes e tarefas de apoio |
| Para ir além | OmniRoute | Gateway para centenas de provedores |
| Para ir além | Claude Code Setup (plugin oficial) | Recomenda automações para o projeto |
| Para ir além | Task Observer | Transforma correções repetidas em skills |
| Para ir além | Pixel Agents | Vê os terminais trabalhando |
| Para ir além | RTK (Rust Token Killer) | Menos tokens na saída dos comandos do terminal |
| Para ir além | Context Mode | Arquivos e saídas pesadas fora da conversa |

### Arquitetura

Arquitetura e interiores vendem pelo visual do espaço: croqui, perspectiva, passeio de câmera e portfólio. O catálogo ainda não tem CAD nem BIM, então essa área reúne o que ajuda a apresentar e vender o projeto.

**Rotina:** Apresentação de projeto, moodboard, passeio animado, portfólio e gestão de obra.  
**Workflows:** W6, W4, W7  
**Primeiro passo:** Comece pelo humanblender-camera com um modelo do Blender para gerar o passeio do ambiente.

| Kit | Ferramenta | Papel |
|---|---|---|
| Essencial | humanblender-camera | Passeio de câmera no Blender e prompt de vídeo |
| Essencial | claude-drawing-skill | Croqui em aquarela, nanquim e outros estilos |
| Essencial | Personagens com cara de filme | Prompts de locação e ambiente com luz de cinema |
| Essencial | LTX 2.5 (Lightricks) | Vídeo do ambiente gerado localmente |
| Essencial | OpenProject | Cronograma de obra em Gantt |
| Essencial | UI Craft (Eduardo Calvo) | Site de portfólio |
| Para ir além | storyboard-cinematografico | Sequência de apresentação do projeto |
| Para ir além | Open-Higgsfield-AI | Estúdio de imagem e vídeo |
| Para ir além | Cal.diy | Agenda de visitas e reuniões |
| Para ir além | Chatwoot | Atendimento de clientes |

> Falta: Faltam ferramentas de CAD/BIM e render arquitetônico. Mande URLs dessa área para entrar no manual.

### Fashion

Moda depende de consistência: o mesmo modelo, a mesma peça e o mesmo visual em várias fotos e vídeos. Essa área junta o que mantém rosto, roupa e produto fiéis e o que transforma isso em campanha.

**Rotina:** Lookbook, campanha, ficha de modelo, conferência de peça e redes da marca.  
**Workflows:** W7, W4, W5  
**Primeiro passo:** Faça a ficha do modelo no character-sheet-studio e use no Photoshooting.

| Kit | Ferramenta | Papel |
|---|---|---|
| Essencial | Photoshooting | Ensaio e lookbook com visual travado |
| Essencial | Character Sheet Studio | Ficha do modelo com o rosto real |
| Essencial | Revisor de Produto (ficha de produto) | Confere se a peça da arte bate com a oficial |
| Essencial | Wan Scene Director | Recria vídeo com novos modelos e figurinos |
| Essencial | diretor-de-cinema | Filme de campanha com cara de filmado |
| Essencial | Trapper Aesthetic (ideias visuais) | Conceitos de estética urbana e luxo de rua |
| Para ir além | Personagens com cara de filme | Key art e pôster |
| Para ir além | Open-Higgsfield-AI | Estúdio de imagem e cinema |
| Para ir além | instagram-agent-skill | Operação do Instagram |
| Para ir além | Metricool (conector) | Agenda e métricas |
| Para ir além | Arcads (conector + skills) | Anúncios UGC e try-on com atores de IA (pago) |

> Falta: Faltam provador virtual e modelagem de roupa (molde). Mande URLs dessa área.

### Studio

Um estúdio de produção entrega vídeo do roteiro ao arquivo final, para vários clientes ao mesmo tempo. Aqui fica a esteira completa: roteiro, storyboard, geração, edição, voz, legenda e gestão das entregas.

**Rotina:** Produção de vídeo para clientes: comerciais, aulas, Reels, trailers e animação.  
**Workflows:** W1, W3, W4, W2, W10  
**Primeiro passo:** Monte a esteira com /novo-projeto W4 e padronize as entregas no openproject.

| Kit | Ferramenta | Papel |
|---|---|---|
| Essencial | OpenMontage | Estúdio completo dentro do Claude Code |
| Essencial | storyboard-cinematografico | Roteiro vira storyboard |
| Essencial | da-historia-aos-clipes | Roteiro vira clipes com prompt |
| Essencial | diretor-de-cinema | Cena com cara de filmado |
| Essencial | human-edit | Edição de vídeo falado em 9:16 |
| Essencial | FFmpeg | Corte, conversão e exportação |
| Essencial | Whisper (OpenAI) | Transcrição e legenda local |
| Essencial | VoiceStudio | Voz e dublagem local |
| Para ir além | diretor-de-animacao | Animação 2D |
| Para ir além | Herk Edit Kit (Nate Herk) | Edição guiada pela transcrição |
| Para ir além | Remotion | Vídeo em código |
| Para ir além | HyperFrames (HeyGen) | Vídeo em HTML |
| Para ir além | LTX 2.5 (Lightricks) | Vídeo 4K local |
| Para ir além | Cap | Gravação de tela |
| Para ir além | OpenProject | Gestão das entregas |
| Para ir além | Operations (Anthropic) | Processo e rotina do estúdio |
| Para ir além | Hypit | Produção de variações a partir de um vídeo de referência |
| Para ir além | FreeLLMAPI | Modelos grátis para roteiros, legendas e descrições em volume |
| Para ir além | Arcads (conector + skills) | Anúncios para clientes que já têm conta Arcads (pago) |
| Para ir além | edge-tts | Voz grátis para rascunhos e testes |
| Para ir além | Seedance 2.5 (ByteDance) | Gerador de vídeo pago para os prompts das skills de direção |
| Para ir além | fichas-flow-google | Fichas validadas para gerar no Google Flow |
| Para ir além | Google Flow (Nano Banana, Gemini Omni, Veo 3.1) | Imagem e vídeo do Google com plano grátis diário |

### Criador de Conteúdo

O criador publica com frequência e muitas vezes sozinho. Precisa de ideia, roteiro, vídeo rápido (com ou sem aparecer), legenda e saber o que funcionou. Aqui o foco é volume com qualidade e pouco custo.

**Rotina:** Ideias, roteiros, Reels, Shorts, vídeos longos e análise do que funcionou.  
**Workflows:** W2, W1, W3, W7, W10  
**Primeiro passo:** Crie o arquivo de voz no social-media-skills e rode /novo-projeto W2.

| Kit | Ferramenta | Papel |
|---|---|---|
| Essencial | Social Media Skills (Charlie Hills) | Ganchos, roteiros e posts na sua voz |
| Essencial | HyperFrames (HeyGen) | Vídeo animado sem aparecer |
| Essencial | vox-director | Explicativo em colagem |
| Essencial | human-edit | Edição do vídeo falado |
| Essencial | Whisper (OpenAI) | Legendas |
| Essencial | gravity-blueprint | O que funcionou e por quê |
| Essencial | Hypit | Clona a estrutura de vídeos virais e gera variações |
| Essencial | Claude YouTube | Métricas do canal e ideias de vídeo com base nos dados |
| Para ir além | bang-motion | Aberturas e vinhetas |
| Para ir além | Herk Edit Kit (Nate Herk) | Cortes guiados pela transcrição |
| Para ir além | LongCat Video Avatar | Avatar falando a partir de foto |
| Para ir além | VoiceStudio | Narração local |
| Para ir além | Agent Reach | Pesquisa do que está em alta |
| Para ir além | Metricool (conector) | Agenda e métricas |
| Para ir além | YouTube Research (Head of Content) | Vídeos fora da curva do nicho |
| Para ir além | edge-tts | Voz grátis para rascunhos |
| Para ir além | Google Flow (Nano Banana, Gemini Omni, Veo 3.1) | Vídeo com IA sem pagar, no plano grátis |
| Para ir além | Claude no Chrome | Gera imagens no seu ChatGPT pelo navegador, sem API |

### Marca

Marca é identidade: posicionamento, voz, visual e coerência em tudo que sai. Essa área reúne o que define e protege a identidade, separada do marketing, que cuida da distribuição e da venda.

**Rotina:** Posicionamento, identidade visual, guia de marca, lançamento e revisão de peças.  
**Workflows:** W8, W7, W6  
**Primeiro passo:** Defina posicionamento e voz com o marketing-skills-ch e grave as cores e fontes em marca.md no projeto.

| Kit | Ferramenta | Papel |
|---|---|---|
| Essencial | Marketing Skills (Corey Haines) | Posicionamento e arquivo do negócio |
| Essencial | Marketing (Anthropic) | Revisão de marca nas peças |
| Essencial | Impeccable | Vocabulário e revisão de design |
| Essencial | Taste Skill | Direção de arte e referências |
| Essencial | Design (Anthropic) | Textos da interface e acessibilidade |
| Essencial | Revisor de Produto (ficha de produto) | Produto fiel nas artes |
| Para ir além | UI Craft (Eduardo Calvo) | Brief, tokens e páginas da marca |
| Para ir além | Product Launch Motion | Vídeo de lançamento |
| Para ir além | Motion Design Skills | Fundamentos de motion da marca |
| Para ir além | Lottie Web | Animações leves do logo e ícones |
| Para ir além | claude-drawing-skill | Ilustrações em estilo próprio |

### Influencer

O influencer é a própria marca e vive de constância, relacionamento e parcerias. Diferente do criador, o centro aqui é a conta: agenda, imagem pessoal consistente, respostas e métricas para mostrar às marcas.

**Rotina:** Operação diária do perfil, imagem pessoal, publis, parcerias e relatório para marcas.  
**Workflows:** W5, W1, W7  
**Primeiro passo:** Ligue o Metricool e rode /novo-projeto W5 para colocar o perfil em piloto automático com aprovação.

| Kit | Ferramenta | Papel |
|---|---|---|
| Essencial | instagram-agent-skill | Reels, ganchos e operação da conta |
| Essencial | Social Media Skills (Charlie Hills) | Posts na sua voz |
| Essencial | Metricool (conector) | Agenda e relatório de métricas |
| Essencial | Photoshooting | Fotos consistentes de perfil e publi |
| Essencial | human-edit | Edição do vídeo falado |
| Essencial | gravity-blueprint | Comentários e perfis que mais interagem |
| Para ir além | Character Sheet Studio | Sua ficha para gerar imagens fiéis |
| Para ir além | LongCat Video Avatar | Vídeo seu a partir de foto e áudio |
| Para ir além | VoiceStudio | Clone da sua voz, local |
| Para ir além | Cal.diy | Agenda de publis e reuniões |
| Para ir além | Zapier (plugin) | Leva propostas para planilha e WhatsApp |
| Para ir além | Hypit | Variações de vídeos no formato que já viralizou |
| Para ir além | Arcads (conector + skills) | Variações de publi com o produto da marca (pago) |
| Para ir além | Claude YouTube | Auditoria e ideias para YouTube |

## Workflows por objetivo

### Vídeos para redes sociais

**W2 — Reels e Shorts animados, sem aparecer** ★ recomendado · Grátis · setup 1 tarde  
Vídeo curto pronto (9:16 e/ou 16:9) com texto animado, visual da marca, legenda e narração opcional.  
_Use quando quiser volume rápido e grátis, só com texto, animação e a marca, sem gravar nada._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Roteiro | O próprio Claude escreve a partir do tema. | — |
| Motor de vídeo | HyperFrames (HeyGen) | Remotion, Hypit |
| Estilo e animação | Lemo Opuscar | bang-motion, Motion Graphics Skills, claude-drawing-skill, Animate, Lottie Motion Design Skill (LottieFiles) |
| Qualidade visual | Impeccable | Taste Skill |
| Narração (opcional) | opcional | VoiceStudio, ElevenLabs (conector), edge-tts |
| Legendas | Whisper (OpenAI) | — |
| Exportar e converter | FFmpeg | — |

Começar: `python scripts/novo_projeto.py --workflow W2`

**W1 — Reels editados a partir de gravação** · Grátis · setup 1 tarde  
Vídeo editado em 9:16 com o seu estilo salvo como skill para os próximos.  
_Use quando você já gravou a tela, a voz ou o rosto e só precisa da edição._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Edição guiada | Herk Edit Kit (Nate Herk) | human-edit, Claude Remotion Skill |
| Motor de vídeo | HyperFrames (HeyGen) | Remotion, Hypit |
| Legendas | Whisper (OpenAI) | — |
| Baixar referências | yt-dlp | — |
| Cortar e exportar | FFmpeg | — |

Começar: `python scripts/novo_projeto.py --workflow W1`

**W4 — Cena cinematográfica e trailer com IA** · Grátis local com GPU, ou gerador pago · setup Imediato (app) / 1 dia (local)  
Clipes de até 15 s gerados por IA e montados num vídeo curto.  
_Use para uma cena ou trailer curto de impacto, sem passar pelo processo completo._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Storyboard | storyboard-cinematografico | — |
| Prompts de cena | diretor-de-cinema | diretor-de-animacao, da-historia-aos-clipes, fichas-flow-google |
| Personagem fixo | Character Sheet Studio | Personagens com cara de filme, GTA Scene Director, Wan Scene Director |
| Geração de vídeo | LTX 2.5 (Lightricks) | Seedance 2.5 (ByteDance), Open-Higgsfield-AI, Arcads (conector + skills), Google Flow (Nano Banana, Gemini Omni, Veo 3.1) |
| Montagem | FFmpeg | Remotion |

Começar: `python scripts/novo_projeto.py --workflow W4`

### Produção para clientes

**W10 — Produção de vídeo com IA de ponta a ponta** ★ recomendado · Misto: grátis até a voz; ElevenLabs e Seedance pagos (pede aprovação), com opções grátis · setup Imediato (app) / 1 dia com geração local  
Vídeo pronto para publicar e uma pasta com análise, proposta, roteiro, storyboard, personagens, decupagem, falas e clipes.  
_Use quando for um vídeo de IA com personagens e falas, para um cliente ou para uma campanha que precisa atrair clientes._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Análise de concorrência e inovação | Agent Reach | Marketing Skills (Corey Haines), Sales (Anthropic), Claude YouTube |
| Proposta do vídeo | Comando /e2-proposta do próprio plugin: objetivo, escopo, entregas, custo e prazo. Sai em proposta/proposta.md para aprovar ou enviar ao cliente. | — |
| Roteiro e storyboard | storyboard-cinematografico | Social Media Skills (Charlie Hills) |
| Personagens e cenários | Character Sheet Studio | Personagens com cara de filme, Photoshooting |
| Decupagem em clipes | da-historia-aos-clipes | diretor-de-cinema, diretor-de-animacao, fichas-flow-google |
| Falas e voz | ElevenLabs (conector) | edge-tts, VoiceStudio |
| Geração do vídeo | Seedance 2.5 (ByteDance) | LTX 2.5 (Lightricks), Open-Higgsfield-AI, ElevenLabs (conector), Google Flow (Nano Banana, Gemini Omni, Veo 3.1) |
| Montagem | Remotion | FFmpeg, human-edit |
| Legendas | Whisper (OpenAI) | — |
| Publicar e medir | Metricool (conector) | gravity-blueprint |

Começar: `python scripts/novo_projeto.py --workflow W10`

### Vídeo longo e aulas

**W3 — Vídeo longo ou aula com avatar e voz** ★ recomendado · Grátis local (com GPU) ou grátis no navegador · setup 1 a 2 dias  
Vídeo de vários minutos com narração na sua voz, avatar nas partes-chave e cenas de apoio.  
_Use para aula ou vídeo longo do YouTube sem aparecer na câmera._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Dados e ideias do canal | Claude YouTube | Agent Reach, Metricool (conector), YouTube Research (Head of Content) |
| Produção completa | OpenMontage | — |
| Avatar falante | LongCat Video Avatar | LTX 2.5 (Lightricks) |
| Voz | VoiceStudio | ElevenLabs (conector), edge-tts |
| Legendas | Whisper (OpenAI) | — |
| Montagem final | FFmpeg | — |

Começar: `python scripts/novo_projeto.py --workflow W3`

### Imagens e posts

**W7 — Carrosséis, thumbnails e posts** ★ recomendado · Grátis · setup 1 hora  
Imagens PNG prontas (carrossel 1080×1350, story 1080×1920, thumbnail 1280×720).  
_Use para peças estáticas: carrossel, capa, thumbnail ou post único._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Layout e render | Remotion | HyperFrames (HeyGen) |
| Briefing de capa (opcional) | opcional | Social Media Skills (Charlie Hills) |
| Qualidade visual | Impeccable | Taste Skill |
| Ilustração em código (opcional) | opcional | claude-drawing-skill, huashu-art-motion |
| Fotos, personagens e produtos com IA (opcional) | opcional | Photoshooting, Character Sheet Studio, Personagens com cara de filme, Trapper Aesthetic (ideias visuais), Claude no Chrome |
| Conferir produto na arte (opcional) | opcional | Revisor de Produto (ficha de produto) |

Começar: `python scripts/novo_projeto.py --workflow W7`

### Sites e apps

**W6 — Site, landing page ou app** ★ recomendado · Grátis até o deploy · setup Por projeto  
Projeto no ar com design próprio, agenda/atendimento open source e vídeo de lançamento.  
_Use quando o entregável é um site, uma landing page ou um app._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Configurar o Claude Code | Claude Code Setup (plugin oficial) | — |
| Especificar o que construir | Product Management (Anthropic) | — |
| Construir a primeira versão | UI Craft (Eduardo Calvo) | Agent Skills (Anthropic), replica-skill (pacote) |
| Tirar a cara de IA | Impeccable | UI Craft (Eduardo Calvo), Taste Skill, Design (Anthropic), frontend-design |
| Testar antes de mostrar | Design (Anthropic) | Agent Skills (Anthropic), UI Craft (Eduardo Calvo) |
| Consertar e documentar | Engineering (Anthropic) | — |
| Economia de tokens | RTK (Rust Token Killer) | Context Mode, Ponytail, Headroom, Claude-Mem, FreeLLMAPI |
| Serviços prontos (opcional) | opcional | Cal.diy, Chatwoot, OpenProject, AppFlowy |
| Vídeo de lançamento (opcional) | opcional | Product Launch Motion |

Começar: `python scripts/novo_projeto.py --workflow W6`

### Negócios e vendas

**W8 — Posicionar, precificar e vender** ★ recomendado · Grátis · setup 1 tarde  
Arquivo do negócio, oferta e preço decididos, página revisada, lista de prospects, funil organizado e respostas de atendimento.  
_Use antes de divulgar: para definir oferta, preço e como achar e reter clientes._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Arquivo do negócio | Marketing Skills (Corey Haines) | — |
| Entender o mercado | Marketing Skills (Corey Haines) | Sales (Anthropic), Agent Reach |
| Oferta e preço | Marketing Skills (Corey Haines) | — |
| Trazer clientes | Marketing Skills (Corey Haines) | Marketing (Anthropic), Arcads (conector + skills) |
| Conduzir a venda | Sales (Anthropic) | — |
| Atender e reter | Customer Support (Anthropic) | Marketing Skills (Corey Haines) |

Começar: `python scripts/novo_projeto.py --workflow W8`

### Automação e rotina

**W9 — Automatizar rotinas e processos** ★ recomendado · Grátis (Zapier com plano grátis) · setup 1 tarde  
Memória do trabalho, processos escritos, a primeira automação rodando nos seus apps e a revisão semanal.  
_Use quando uma tarefa se repete toda semana e pode rodar sozinha._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Memória do seu trabalho | Productivity (Anthropic) | — |
| Escrever o processo | Operations (Anthropic) | — |
| Ligar seus apps | Zapier (plugin) | — |
| Modelos grátis para as automações (opcional) | opcional | FreeLLMAPI, OmniRoute |
| Virar skill ou plugin seu | Agent Skills (Anthropic) | Plugin Management (Anthropic), skill-creator |
| Manter rodando | Productivity (Anthropic) | Operations (Anthropic) |

Começar: `python scripts/novo_projeto.py --workflow W9`

### Gestão de redes sociais

**W5 — Instagram no piloto automático, com aprovação** ★ recomendado · Grátis + plano Metricool · setup 1 tarde  
7 posts por semana planejados com base em tendências e nas suas métricas, agendados no Metricool.  
_Use para manter o perfil ativo toda semana: planejar, produzir, agendar e medir._

| Etapa | Recomendado | Alternativas |
| --- | --- | --- |
| Segurança | SkillSpector (NVIDIA) | — |
| Voz da marca | Social Media Skills (Charlie Hills) | — |
| Pesquisa de tendências | Agent Reach | — |
| Estratégia e roteiros | instagram-agent-skill | Social Media Skills (Charlie Hills) |
| Produção | HyperFrames (HeyGen) | Remotion, Arcads (conector + skills) |
| Agendar e medir | Metricool (conector) | — |
| Painel de inteligência | opcional | gravity-blueprint |

Começar: `python scripts/novo_projeto.py --workflow W5`

## Skill

Instruções e receitas (SKILL.md, às vezes com scripts) que ensinam o Claude a fazer uma tarefa bem. Não roda sozinha: o Claude lê e executa.

| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Design e qualidade visual | Grátis | 129k | 2026-12-13 | Novo | Dá "bom gosto" ao agente: direção de arte, imagens de referência e conferência no navegador, em vez de páginas genéricas de IA. |
| [Impeccable](https://github.com/pbakaus/impeccable) | Design e qualidade visual | Grátis | 123.5k | 2026-12-07 | Novo | Vocabulário de design para o agente: comandos para polir e ousar, revisão com critique e audit, e regras que barram visual genérico de IA antes de publicar. |
| [Hypit](https://github.com/hypit-ai/hypit) | Produção completa | Grátis | 32.7k | 2026-12-07 | Novo | Clona a estrutura de um vídeo viral com o agente: assiste a referência, entende por que prende a atenção e remonta tudo (roteiro, legendas, B-roll, efeitos) para gerar variações. Também cria do zero a partir de modelos. |
| [Lemo Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Skills de motion e animação | Grátis | 26.7k | 2026-11-26 | Novo | Caixa de estilos de filme feitos em código para o Claude Code: 99 estilos prontos (aquarela, cinema, colagem…) e a opção de criar o seu. Cada estilo é um prompt de estilo + um filme demo feito só com código, sem modelo de vídeo. |
| [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | Instagram e distribuição | Grátis | 12.6k | 2026-09-13 | Novo | Treze skills que tocam uma conta de Instagram: Reels a partir de 26 fórmulas de gancho pontuadas, pesquisa viral, revisor de legenda e humanizador de texto. |
| [Remotion Skills (oficial)](https://github.com/remotion-dev/skills) | Skills de motion e animação | Grátis | 9k | 2026-12-07 | Instalado (parcial) | Skills oficiais de agente do Remotion. O plugin remotion instalado aqui já cobre a maior parte. |
| [huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | Skills de motion e animação | Grátis | 8.4k | 2026-12-05 | Novo | Anima obras de arte com código: 35 estilos artísticos e 9 formatos de narração (repositório em chinês). |
| [Lottie Motion Design Skill (LottieFiles)](https://github.com/LottieFiles/motion-design-skill) | Skills de motion e animação | Grátis | 4.3k | 2026-11-23 | Novo | Princípios universais de motion design para agentes: tempo, easing, coreografia e os princípios de animação da Disney adaptados para interface. Feita pela LottieFiles. |
| [Task Observer](https://github.com/rebelytics/one-skill-to-rule-them-all) | Produtividade do Claude Code | Grátis | 4.1k | 2026-12-04 | Avaliar | Meta-skill que observa as sessões e transforma correções e fluxos repetidos em propostas de skill, cada uma com evidência. Nada muda sem a sua aprovação. |
| [bang-motion](https://github.com/bangtutorial/bang-motion) | Skills de motion e animação | Grátis | 3.6k | 2026-09-15 | Novo | Motion graphics no navegador: aberturas, promos, vinhetas, tipografia cinética e cinco estilos de vídeo explicativo que se movem como vídeo, não como slide. Gera um único index.html. |
| [vox-director](https://github.com/Alisa0808/vox-director) | Skills de motion e animação | Freemium | 3.5k | 2026-10-05 | Avaliar | Transforma um tema em vídeo explicativo pronto no estilo colagem de papel da Vox, de ponta a ponta, usando Atlas Cloud + FFmpeg. |
| [Herk Edit Kit (Nate Herk)](https://github.com/nateherkai/herk-edit-kit) | Skills de motion e animação | Grátis | 3.4k | 2026-10-14 | Novo | Edita vídeos, Reels e Shorts com Claude Code ou Codex: 15 skills, cortes guiados pela transcrição, storytelling, 406 cards de motion graphics e templates de HyperFrames. |
| [Animate](https://github.com/cth9191/animate) | Skills de motion e animação | Grátis | 2.8k | 2026-10-05 | Novo | Animação procedural em qualquer estilo: vídeos curtos em um único arquivo canvas, com história, visual e storyboard aprovados por etapas. Tem 7 estilos prontos ou um copiado das suas referências, sincroniza com a sua música e gera todos os formatos a partir de uma peça. |
| [Motion Graphics (Barty-Bart)](https://github.com/Barty-Bart/motion-graphics) | Skills de motion e animação | Grátis | 1.7k | 2026-10-13 | Novo | Skills de motion graphics para Claude Code e Codex, com imagens de apoio. |
| [Claude Remotion Skill](https://github.com/haidrrrry/claude-remotion-skill) | Skills de motion e animação | Grátis | 1.6k | 2026-08-12 | Novo | Ensina o Claude a criar e editar vídeos de motion graphics no Remotion: B-roll, legendas e design de som a partir de um prompt. |
| [Claude YouTube](https://github.com/AgriciDaniel/claude-youtube) | Instagram e distribuição | Grátis | 956 | 2026-04-10 | Novo | Skill para criadores do YouTube: auditoria do canal com seus dados (views, retenção, CTR), pesquisa de concorrentes do nicho, análise de métricas, ganchos e roteiros com foco em retenção, thumbnails e 10 ideias de vídeo ranqueadas a partir dos dados. Tudo grátis com a YouTube Data API. |
| [Claude Motion Design](https://github.com/howseen-ai/claude-motion-design) | Skills de motion e animação | Grátis | 937 | 2026-10-04 | Novo | Vídeos de motion design só com código: HTML + Playwright + FFmpeg. Sem After Effects e sem licença do Remotion. |
| [Motion Graphics Skills](https://github.com/charlie947/motion-graphics-skills) | Skills de motion e animação | Grátis | 937 | 2026-10-11 | Novo | 13 skills de motion graphics para lançamentos, em que cada quadro é código. Sem After Effects e sem gerador de vídeo. |
| [claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill) | Skills de motion e animação | Grátis local | 594 | 2026-11-08 | Novo | O Claude pinta com código em 83 estilos (aquarela, nanquim, ukiyo-e, vitral, livro infantil...) e gera GIFs do desenho sendo feito. Não usa modelo de imagem: só CPU. |
| [Product Launch Motion](https://github.com/AbubakrChan/product-launch-motion) | Skills de motion e animação | Grátis | 590 | 2026-10-21 | Novo | Vídeos de lançamento de produto nível Dribbble, feitos em código: uma forma que nunca corta, molas, um cursor guiando cada mudança e efeitos sonoros na batida. |
| [YouTube Research (Head of Content)](https://github.com/bradautomates/head-of-content) | Instagram e distribuição | Pago | 346 | 2026-01-23 | Avaliar | Acha os vídeos fora da curva do seu nicho pela base da TubeLab, baixa transcrições, analisa ganchos e formatos com Gemini e transforma isso em ideias. Pago: depende da API da TubeLab (plano Pro). Alternativa grátis: Claude YouTube (/youtube competitor) + Agent Reach. |
| [Awesome Motion Design Agent Skills](https://github.com/frankxai/awesome-motion-design-agent-skills) | Skills de motion e animação | Grátis | 341 | 2026-12-07 | Referência | Lista curada de skills de motion design (GSAP, Motion, Remotion, Lottie, Rive), boa para descobrir novas. |
| [Motion Design Skills](https://github.com/iart-ai/motion-design-skills) | Skills de motion e animação | Grátis | 309 | 2026-11-11 | Novo | Fundamentos de motion design como skills: ritmo, tipografia, cor, composição, After Effects, Remotion, logos e fundos. |
| [Motion Dev Animations](https://github.com/199-biotechnologies/motion-dev-animations-skill) | Skills de motion e animação | Grátis | 249 | 2026-03-30 | Novo | Skill para a biblioteca Motion.dev: animações a 120 fps, física de mola, efeitos de rolagem e gestos. |
| [HyperFrames Motion Reel](https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill) | Skills de motion e animação | Grátis | 224 | 2026-09-29 | Novo | Reels de motion com cara de showreel e sincronizados com a batida (120 BPM / 60 FPS), feitos no HyperFrames. |
| [Klik Anim](https://github.com/t3knobox/klik-anim-skill-creation) | Skills de motion e animação | Grátis | 110 | 2026-08-06 | Novo | Duas skills para motion graphics no Remotion: as leis de animação (klik-anim-bible) e o pipeline de produção de ponta a ponta (klik-remotion-method). |
| video-making ([⬇ baixar](docs/assets/downloads/video-making.zip)) | Skills de motion e animação | Grátis | — | — | Instalado | Skill instalada para criar um vídeo novo do zero. |
| humanblender-camera ([⬇ baixar](docs/assets/downloads/humanblender-camera.zip)) | Skills de motion e animação | Grátis | — | — | Instalado | Movimento de câmera e blocagem no Blender, depois prompt para Seedance. |
| human-edit ([⬇ baixar](docs/assets/downloads/human-edit.zip)) | Edição e pós-produção | Grátis | — | — | Instalado | Edita vídeo falado em 9:16: decupagem, gancho, cortes de pausa, zoom, inserts, legendas, CTA e áudio. |
| diretor-de-cinema ([⬇ baixar](docs/assets/downloads/diretor-de-cinema.zip)) | Prompts de vídeo e cinema | Grátis | — | — | Instalado | Transforma uma ideia em prompt Seedance com cara de filmado: câmera na mão, luz prática, continuidade. |
| diretor-de-animacao ([⬇ baixar](docs/assets/downloads/diretor-de-animacao.zip)) | Prompts de vídeo e cinema | Grátis | — | — | Instalado | Prompts de animação para Seedance 2.0/2.5, com catálogo de falhas para corrigir. |
| da-historia-aos-clipes ([⬇ baixar](docs/assets/downloads/da-historia-aos-clipes.zip)) | Prompts de vídeo e cinema | Grátis | — | — | Instalado | Transforma roteiro ou história em clipes de até 15 s com prompts prontos. |
| storyboard-cinematografico ([⬇ baixar](docs/assets/downloads/storyboard-cinematografico.zip)) | Prompts de vídeo e cinema | Grátis | — | — | Instalado | Transforma roteiro em storyboard desenhado, com continuidade de personagens e câmera. |
| gravity-blueprint ([⬇ baixar](docs/assets/downloads/gravity-blueprint.zip)) | Instagram e distribuição | Grátis | — | — | Instalado | Painel de inteligência de conteúdo: linhas editoriais, métricas, conteúdos líderes e comentários. |
| frontend-design ([⬇ baixar](docs/assets/downloads/frontend-design.zip)) | Design e qualidade visual | Grátis | — | — | Instalado | Direção estética e tipografia para interfaces. |
| skill-creator ([⬇ baixar](docs/assets/downloads/skill-creator.zip)) | Produtividade do Claude Code | Grátis | — | — | Instalado | Cria, testa e melhora skills. |
| replica-skill (pacote) ([⬇ baixar](docs/assets/downloads/replica-skill.zip)) | Apps e sites | Grátis | — | — | Instalado | Onze skills, do mapeamento do app original ao deploy do clone com marca própria: recon, architect, design, build, backend, test, diff, entrepreneur, brand, launch e deploy. |
| Character Sheet Studio ([⬇ baixar](docs/assets/downloads/character-sheet-studio.zip)) | Imagens e personagens com IA | Grátis | — | — | Instalado | Cria character sheets (fichas de personagem) a partir de fotos reais, mantendo o rosto intocado: pede as fotos, escolhe modelo e conexão, gera os corpos e monta o board. Base para manter o mesmo personagem em todas as cenas. |
| Revisor de Produto (ficha de produto) ([⬇ baixar](docs/assets/downloads/revisor-de-produto.zip)) | Imagens e personagens com IA | Grátis | — | — | Instalado | Monta sozinho a ficha do produto a partir das fotos oficiais e confere, parte por parte (cor, forma, contagem, textos, logo, acabamento), se o produto da arte feita com IA bate com o original. Entrega relatório, comparativo e prompts de correção. |
| Personagens com cara de filme ([⬇ baixar](docs/assets/downloads/personagens-com-cara-de-filme.zip)) | Imagens e personagens com IA | Grátis | — | — | Instalado | Escreve prompts de imagem prontos num visual fotográfico de cinema: character sheets, key art, close-ups, locações, objetos, mascotes e pôsteres. Também cria variações a partir de uma referência. |
| Photoshooting ([⬇ baixar](docs/assets/downloads/photoshooting.zip)) | Imagens e personagens com IA | Grátis | — | — | Instalado | Ensaio fotográfico com IA: três linhas criativas, aprova um visual e desdobra numa série coerente, preservando rosto, figurino, produto e embalagem. |
| GTA Scene Director ([⬇ baixar](docs/assets/downloads/gta-scene-director.zip)) | Imagens e personagens com IA | Grátis | — | — | Instalado | Leva fotos reais a cenas estilo GTA V: personagem ou objeto em 3D de referência e prompt de vídeo com identidade, câmera e áudio consistentes. |
| Wan Scene Director ([⬇ baixar](docs/assets/downloads/wan-scene-director.zip)) | Imagens e personagens com IA | Grátis | — | — | Instalado | Recria um vídeo com novos personagens no Wan 3.0: organiza fotos de rosto e figurinos, prepara referências e entrega prompts para uso manual. |
| Trapper Aesthetic (ideias visuais) ([⬇ baixar](docs/assets/downloads/trapper-aesthetic.zip)) | Imagens e personagens com IA | Grátis | — | — | Instalado | Gera conceitos visuais detalhados na estética "trapper" (granulado, flash, luxo de rua, imagens surreais) para imagens e vídeos. |
| fichas-flow-google ([⬇ baixar](docs/assets/downloads/fichas-flow-google.zip)) | Prompts de vídeo e cinema | Grátis | — | — | Novo | Transforma o roteiro em fichas de cena para o Google Flow (Nano Banana + Gemini Omni/Veo), em lotes de 3 a 5, e só libera a geração depois de quatro portões: fotos adequadas, referências que não brigam entre si, prompt compatível com as referências e o modelo, e continuidade entre as fichas. |

## Plugin

Pacote instalado no Claude Code que pode trazer várias skills, comandos, hooks e subagentes de uma vez.

| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Produtividade do Claude Code | Grátis | 206.6k | 2026-11-22 | Avaliar | Faz o agente pensar como o "sênior mais preguiçoso da sala": escreve só o código necessário e evita complicar. No vídeo, o gasto de tokens caiu cerca de 52% numa sequência de tarefas. |
| [Agent Skills (Anthropic)](https://github.com/anthropics/skills) | Apps e sites | Grátis | 205.5k | 2026-12-04 | Instalado (parcial) | Pacote oficial de skills de exemplo: skill-creator, frontend-design, web-artifacts-builder, theme-factory, webapp-testing, mcp-builder e outras. |
| [Claude-Mem](https://github.com/thedotmack/claude-mem) | Produtividade do Claude Code | Grátis | 122.8k | 2026-12-13 | Avaliar | Memória entre sessões: registra o que o agente fez, comprime com IA e devolve o contexto certo na próxima sessão. |
| [Marketing Skills (Corey Haines)](https://github.com/coreyhaines31/marketingskills) | Marketing, vendas e atendimento | Grátis | 65k | 2026-12-06 | Novo | 49 skills de marketing: arquivo do seu negócio (product-marketing), pesquisa de cliente, oferta, preço, conversão de página, prospecção, e-mail frio e retenção. |
| [Claude Code Setup (plugin oficial)](https://github.com/anthropics/claude-plugins-official) | Produtividade do Claude Code | Grátis | 49.4k | 2026-12-07 | Avaliar | Plugin oficial da Anthropic que analisa o projeto e recomenda as automações certas para o Claude Code: hooks, skills, servidores MCP, subagentes e comandos. Só recomenda; não altera arquivos. |
| [Context Mode](https://github.com/mksglu/context-mode) | Produtividade do Claude Code | Grátis local | 38.9k | 2026-12-13 | Novo | Plugin que processa arquivos e saídas pesadas numa área separada (sandbox com busca SQLite) e devolve à conversa só o trecho útil. Mantém o contexto limpo e ajuda a sessão a continuar depois da compactação. |
| [Productivity (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Automação e rotina | Grátis | 37.7k | 2026-12-07 | Novo | Memória do seu trabalho (pessoas, siglas, projetos), lista de tarefas e a varredura semanal do que ficou parado. |
| [Operations (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Automação e rotina | Grátis | 37.7k | 2026-12-07 | Novo | Tira o processo da sua cabeça: manual do processo, rotina executável, o que dá para automatizar, relatório de status e revisão de fornecedor. |
| [Zapier (plugin)](https://github.com/anthropics/knowledge-work-plugins) | Automação e rotina | Freemium | 37.7k | 2026-12-07 | Novo | Liga o Claude ao Gmail, Agenda, Planilhas, WhatsApp e outros apps pela Zapier: onboarding, primeira ação, kit da sua função e auditoria do que está ligado. |
| [Plugin Management (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Automação e rotina | Grátis | 37.7k | 2026-12-07 | Instalado (parcial) | Cria um plugin seu com as suas skills e adapta os plugins prontos às suas ferramentas e ao seu vocabulário. Roda no app Claude para desktop (Cowork). |
| [Marketing (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Marketing, vendas e atendimento | Grátis | 37.7k | 2026-12-07 | Novo | Conteúdo no formato certo (blog, newsletter, página), revisão de marca, plano de campanha semana a semana e sequência de e-mails. |
| [Product Management (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Apps e sites | Grátis | 37.7k | 2026-12-07 | Novo | Escreve o que você quer antes de mandar construir: especificação com o que fica dentro e fora, critérios de aceitação, e um brainstorm que discute a sua ideia. |
| [Design (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Design e qualidade visual | Grátis | 37.7k | 2026-12-07 | Novo | Textos da interface (botões, erros, telas vazias), auditoria de acessibilidade (contraste, teclado, toque), crítica de design e handoff. Também disponível no diretório de plugins do app Claude. |
| [Engineering (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Apps e sites | Grátis | 37.7k | 2026-12-07 | Novo | Conserto guiado (reproduzir → localizar → entender → corrigir) e documentação com começo rápido para quem for mexer depois. |
| [Sales (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Marketing, vendas e atendimento | Grátis | 37.7k | 2026-12-07 | Novo | Inteligência de concorrentes, preparo de reunião, resumo com próximos passos e revisão do funil de vendas. |
| [Customer Support (Anthropic)](https://github.com/anthropics/knowledge-work-plugins) | Marketing, vendas e atendimento | Grátis | 37.7k | 2026-12-07 | Novo | Resposta difícil no tom certo (atraso, não, cliente irritado) e artigo de ajuda a partir de atendimentos repetidos. |
| [Social Media Skills (Charlie Hills)](https://github.com/charlie947/social-media-skills) | Instagram e distribuição | Grátis | 4.9k | 2026-10-18 | Novo | 17 skills de redes sociais que escrevem na sua voz: arquivo de voz, matriz de ideias, ganchos, posts, nota do post, roteiro de reels e briefing de capa do YouTube. |
| [UI Craft (Eduardo Calvo)](https://github.com/educlopez/ui-craft) | Design e qualidade visual | Grátis | 506 | 2026-12-05 | Novo | Tira a cara de IA das telas: brief da marca, tokens, construção de página completa (/craft), acabamento (/polish), crítica com prints em 3 larguras (/critique) e redesenho seguro (/redesign). |

## Conector (MCP)

Ponte entre o Claude e um serviço externo, para ele ler ou fazer coisas lá.

| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [Arcads (conector + skills)](https://github.com/arcads-ai/skills) | Marketing, vendas e atendimento | Pago | 26 | 2026-11-17 | Avaliar | Cria anúncios em vídeo e imagem com IA direto no Claude: UGC com atores, anúncios cinematográficos, Pixar e animados, música, clonar ganchos e vídeos virais com o seu produto e espionar anúncios de concorrentes na biblioteca da Meta. Vem com 17 skills e o conector oficial. |
| [ElevenLabs (conector)](https://elevenlabs.io) | Voz e narração | Pago | — | — | Conectado | Voz, clonagem, imagem e vídeo pelo conector já ligado. Gasta créditos: sempre pedir antes. |
| [Metricool (conector)](https://metricool.com) | Instagram e distribuição | Freemium | — | — | Conectado | Agenda posts e lê métricas de Instagram, TikTok e YouTube pelo conector já ligado. |

## Agente / pipeline

Sistema que encadeia várias etapas sozinho (pesquisa → roteiro → cenas → montagem), com o Claude no comando.

| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Produção completa | Freemium | 86.2k | 2026-12-01 | Avaliar | Estúdio de vídeo completo dentro do Claude Code: pesquisa, roteiro, imagens, som, montagem e renderização. São 12 pipelines, mais de 100 ferramentas e mais de 700 arquivos de skill. Tem um caminho 100% grátis com acervos abertos. |

## Modelo de IA

O "cérebro" que gera ou entende conteúdo: transcreve, gera vídeo, anima rosto.

| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [Whisper (OpenAI)](https://github.com/openai/whisper) | Edição e pós-produção | Grátis local | 114.4k | 2026-08-31 | Novo | Transcreve a fala (inclusive em português) e gera legendas sincronizadas. Roda no seu computador. |
| [LTX 2.5 (Lightricks)](https://github.com/Lightricks/LTX-Video) | Vídeo e avatar com IA | Grátis local | 11.6k | 2026-11-02 | Avaliar | Gera vídeo em 4K com som no seu computador e mantém personagem, luz e voz entre cortes. Pesos abertos; roda em placa de vídeo e em Mac. |
| [LongCat Video Avatar](https://github.com/MeiGen-AI/LongCat-Video-Avatar) | Vídeo e avatar com IA | Grátis | 499 | 2025-12-18 | Avaliar | Foto + áudio viram um vídeo seu falando, com boca sincronizada, expressão no rosto e movimento do corpo. Dá para testar no site sem instalar. |
| [Seedance 2.5 (ByteDance)](https://www.byteplus.com/product/seedance) | Vídeo e avatar com IA | Pago | — | — | Avaliar | Modelo de geração de vídeo da ByteDance: texto ou imagem viram vídeo com som, com várias tomadas encadeadas, até 30 s por geração e referências de imagem, vídeo e áudio para manter personagem e cena. É o destino dos prompts das skills de direção (diretor-de-cinema, diretor-de-animacao, da-historia-aos-clipes). |

## Motor / biblioteca

Código que desenha e renderiza o vídeo ou a animação. A skill diz como fazer; o motor faz.

| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes) | Motores de vídeo por código | Grátis | 101.9k | 2026-12-13 | Novo | Editor de vídeo open source feito para agentes: você (ou o Claude) escreve HTML e ele renderiza MP4. Animações GSAP, legendas, narração, visual que reage ao áudio e site que vira vídeo. Tem app Studio grátis. |
| [RTK (Rust Token Killer)](https://github.com/rtk-ai/rtk) | Produtividade do Claude Code | Grátis local | 89.8k | 2026-12-13 | Novo | Fica entre o Claude Code e o terminal e enxuga a saída dos comandos (git, testes, builds, listagens) antes de ela chegar ao modelo: de 60% a 90% menos tokens nesses comandos. Um binário só, sem dependências. |
| [Remotion](https://github.com/remotion-dev/remotion) | Motores de vídeo por código | Grátis | 78.2k | 2026-12-07 | Instalado | Cria vídeos em React: cenas, textos, gráficos e legendas viram código e são renderizados em MP4. Já instalado aqui como plugin com 13 skills. |
| [Motion (motion.dev)](https://github.com/motiondivision/motion) | Motores de vídeo por código | Grátis | 36.2k | 2026-12-07 | Novo | Biblioteca moderna de animação para React e JavaScript: molas, rolagem e gestos. |
| [Lottie Web](https://github.com/airbnb/lottie-web) | Motores de vídeo por código | Grátis | 32.8k | 2025-09-01 | Novo | Toca animações exportadas do After Effects (arquivos JSON) na web, Android, iOS e React Native. |
| [GSAP](https://github.com/greensock/GSAP) | Motores de vídeo por código | Grátis | 32k | 2026-11-04 | Novo | Biblioteca de animação para a web. É o motor das animações dentro do HyperFrames. |
| [edge-tts](https://github.com/rany2/edge-tts) | Voz e narração | Grátis | 12.7k | 2026-12-05 | Avaliar | Usa as vozes neurais do Microsoft Edge (centenas, inclusive português do Brasil) pelo terminal ou Python, sem chave e sem custo. Gera também as legendas sincronizadas. |

## Aplicativo

Programa que você instala e roda, com ou sem o Claude.

| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Edição e pós-produção | Grátis local | 213.7k | 2026-12-06 | Novo | Baixa vídeos e áudios de referência pela linha de comando (só quando o download é permitido). |
| [VoiceStudio](https://github.com/debpalash/VoiceStudio) | Voz e narração | Grátis local | 120.9k | 2026-11-30 | Avaliar | Alternativa 100% local e open source ao ElevenLabs: clonagem e design de voz, dublagem, ditado, transcrição e audiolivros em 646 idiomas. |
| [Agent Reach](https://github.com/Panniantong/Agent-Reach) | Pesquisa e segurança | Grátis | 118.2k | 2026-12-04 | Novo | Dá ao agente acesso à internet: lê e pesquisa Reddit, YouTube, X (Twitter), GitHub e outros com uma única linha de comando, sem pagar API. Bom para pesquisar o que está em alta no nicho antes de roteirizar. |
| [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Alternativas open source a SaaS | Grátis | 80.1k | 2026-12-07 | Novo | Alternativa open source ao Notion (US$ 12/mês): projetos, wikis e times com IA, sem perder o controle dos dados. |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Edição e pós-produção | Grátis local | 69.1k | 2026-12-07 | Novo | Canivete suíço do vídeo: corta, junta, converte, comprime e exporta. Base de qualquer edição automática. |
| [Cal.diy](https://github.com/calcom/cal.diy) | Alternativas open source a SaaS | Grátis | 50.7k | 2026-11-13 | Novo | Agendamento open source, alternativa ao Calendly (US$ 12/mês). Bom para a agenda da consultoria. |
| [Chatwoot](https://github.com/chatwoot/chatwoot) | Alternativas open source a SaaS | Grátis | 41.1k | 2026-12-07 | Novo | Central de atendimento open source (chat ao vivo, e-mail, vários canais), alternativa ao Intercom (US$ 39/mês) e ao Zendesk. |
| [SkillSpector (NVIDIA)](https://github.com/NVIDIA/SkillSpector) | Pesquisa e segurança | Grátis | 29.1k | 2026-12-04 | Novo | Scanner de segurança da NVIDIA para skills de agentes: encontra vulnerabilidades, código malicioso, prompt injection, vazamento de dados e riscos de dependência em skills do Claude Code, Codex e MCP antes de você instalar. |
| [Cap](https://github.com/CapSoftware/Cap) | Edição e pós-produção | Grátis | 26.1k | 2026-12-07 | Novo | Gravador de tela open source, alternativa ao Loom (US$ 18/mês). Gravações bonitas e fáceis de compartilhar. |
| [OpenProject](https://github.com/opf/openproject) | Alternativas open source a SaaS | Grátis | 18.1k | 2026-12-07 | Novo | Gestão de projetos open source, alternativa ao Asana (US$ 13/mês) e ao Jira: agile, Gantt, roadmap e apontamento de horas. |
| [OpenWhispr](https://github.com/OpenWhispr/openwhispr) | Voz e narração | Grátis local | 12.7k | 2026-12-07 | Novo | Ditado por voz que transforma fala em texto com modelos locais (Parakeet/Whisper) ou na nuvem. Alternativa ao Wispr Flow (US$ 15/mês). |
| [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents) | Produtividade do Claude Code | Grátis | 10.6k | 2026-11-29 | Avaliar | Escritório virtual em pixel art: cada terminal do Claude Code vira um personagem que anda, senta à mesa e mostra o que está fazendo (digitando, lendo, esperando você). Sub-agentes e times aparecem como personagens separados. Roda no VS Code ou no navegador. Alternativa pública ao "Escritório dos Agentes" do R1. |
| [Open-Higgsfield-AI](https://github.com/ClabstreamTeam/Open-Higgsfield-AI) | Vídeo e avatar com IA | Freemium | 519 | 2026-04-19 | Avaliar | Alternativa open source ao Higgsfield (US$ 19/mês): estúdio de imagem e cinema com mais de 20 modelos. O estúdio é grátis; a geração pela API é paga. |
| [OpenSEO](https://openseo.so) | Alternativas open source a SaaS | Grátis | — | — | Avaliar | Alternativa open source a Semrush e Ahrefs (US$ 139/mês) para SEO. O vídeo mostra openseo.so; o repositório oficial ainda não foi confirmado. |
| [Google Flow (Nano Banana, Gemini Omni, Veo 3.1)](https://labs.google/flow) | Vídeo e avatar com IA | Freemium | — | — | Avaliar | Estúdio de vídeo com IA do Google no navegador. Reúne o Gemini Omni (vídeo a partir de qualquer referência e edição conversando), os modelos Veo 3.1 (primeiro e último frame, extensão de cena) e o Nano Banana para imagem. É o destino das fichas da skill fichas-flow-google. |
| [Claude no Chrome](https://claude.com/chrome) | Imagens e personagens com IA | Grátis | — | — | Conectado | Extensão oficial da Anthropic que deixa o Claude usar o seu Chrome: abrir sites, preencher, clicar e ler páginas onde você já está logado. No post, o Claude abre o seu ChatGPT e gera as imagens com a sua conta, sem API. |

## Infraestrutura

Fica entre o Claude e os modelos: economiza tokens ou troca de modelo automaticamente.

| Ferramenta | Área de uso | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) | Produtividade do Claude Code | Grátis | 92.8k | 2026-12-07 | Avaliar | Gateway de IA: um endpoint para 375 provedores (mais de 150 grátis) e 1.400+ modelos. Quando a cota acaba, passa para outro modelo sozinho, e a compressão economiza de 15% a 95% dos tokens. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Produtividade do Claude Code | Grátis | 81.7k | 2026-12-07 | Avaliar | Comprime saídas de ferramentas, logs, arquivos e trechos de RAG antes de chegarem ao modelo: cerca de 20% menos tokens em código e de 60% a 95% em JSON, com as mesmas respostas. |
| [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) | Produtividade do Claude Code | Grátis | 63.3k | 2026-12-07 | Novo | Junta 87 provedores e 1.313 modelos grátis atrás de um único endereço /v1 (compatível com OpenAI), com roteamento inteligente, troca automática quando um cai e chaves criptografadas. Bom para tarefas de apoio em volume sem gastar créditos. |

## Fontes analisadas

| ID | Data | Autor | Link | O que trouxe |
| --- | --- | --- | --- | --- |
| R25 | 2026-12-13 | Guili Schmitt (designer gráfico) | [Instagram (carrossel, 8 lâminas)](https://www.instagram.com/p/DgYiQVJFBNC/) | "6 plugins que todo designer precisa instalar no Claude Code": HyperFrames (vídeo em HTML), RTK (menos tokens nos comandos), Context Mode (arquivos pesados fora da conversa), Taste Skill (sites com cara de estúdio), Claude no Chrome (gerar imagens pelo seu ChatGPT, sem API) e Claude-Mem (memória entre sessões). A última lâmina traz o link de cada um. Todos passaram pelo SkillSpector em 13/12/2026. |
| R24 | 2026-12-04 | Flavio (pedido direto) | [Pedido do usuário + site oficial do Google Flow](https://labs.google/flow) | Estudo dos modelos de IA do Google (Gemini 4, Nano Banana 2.1, Gemini Omni, Veo 3.1, Lyria, Genie, Gemma) e criação da skill fichas-flow-google: roteiro em fichas de cena para o Google Flow, em lotes, com quatro portões de validação (fotos, conjunto de referências, prompt e continuidade) antes de gastar créditos. |
| R23 | 2026-12-01 | Flavio (pedido direto) | [Pedido do usuário + site oficial](https://www.byteplus.com/product/seedance) | Pedido do Flavio: workflow de produção de vídeo com IA de ponta a ponta (análise de concorrência, proposta, roteiro com storyboard, personagens, decupagem, falas com ElevenLabs, geração no Seedance ou similar mais barato, montagem e publicação) e cadastrar o Seedance (ByteDance) como modelo de geração de vídeo. |
| R22 | 2026-11-29 | Flavio (pedido direto) | [GitHub (indicação do usuário)](https://github.com/AgriciDaniel/claude-youtube) | Pedido do Flavio: skill para extrair métricas do canal do YouTube, analisar o conteúdo dos vídeos e sugerir novos vídeos com base nos dados; e edge-tts para vozes grátis. Pesquisa feita pelo Claude: claude-youtube (AgriciDaniel), youtube-research (bradautomates/head-of-content) e edge-tts (rany2). |
| R21 | 2026-11-29 | Simone Ferretti (@sferro21) | [Instagram (reel)](https://www.instagram.com/reel/DfWFRchsUzV/) | Arcads conectado ao Claude: locação, transição e edição feitas numa só conversa, trocando o estilo por comandos (/ai-depth, /swiss-grid, /scrapbook-collage, /news-broadcast, /cinematic-trailer, /glitch-hud, /neon-outline). Promove o link nos comentários com créditos grátis. |
| R20 | 2026-11-28 | Indicação do usuário (hypit-ai) | [GitHub](https://github.com/hypit-ai/hypit) | Hypit: skill que clona a estrutura de um vídeo viral (roteiro, legendas, B-roll, efeitos) e gera variações com o agente. |
| R19 | 2026-11-28 | Human Academy | [Site (material gratuito)](https://academypass.ai/skills/growth) | Growth · 14 skills que vendem sem achismo. Pacotes Marketing Skills, Sales e Customer Support: posicionamento, oferta, preço, prospecção, venda e retenção. |
| R18 | 2026-11-28 | Human Academy | [Site (material gratuito)](https://academypass.ai/skills/build) | Build · 15 skills que constroem sem código. Pacotes Agent Skills, UI Craft, Product Management, Design e Engineering: especificar, construir, polir, testar e documentar. |
| R17 | 2026-11-28 | Human Academy | [Site (material gratuito)](https://academypass.ai/skills/create) | Create · 12 skills que criam na sua voz. Pacotes Social Media Skills, Marketing e Taste Skill: voz, ideias, texto, roteiro de reels, capa e campanha. |
| R16 | 2026-11-28 | Human Academy | [Site (material gratuito)](https://academypass.ai/skills/agents) | Agents · 14 skills que automatizam tarefas. Pacotes Productivity, Operations, Zapier, Plugin Management e Agent Skills, com o roteiro de uma tarde. |
| R15 | 2026-11-28 | @99hud | [Instagram](https://www.instagram.com/reel/DfcdDO9iVjJ/) | 5 plugins grátis: FreeLLMAPI, Agent Reach, SkillSpector (NVIDIA), Lemo Opuscar e Ponytail. |
| R14 | 2026-11-28 | @ohenriquedaia | [Instagram](https://www.instagram.com/reel/DfmU6Q-k4q3/) | LongCat Avatar: avatar falante grátis. |
| R13 | 2026-11-28 | @larissagomes.ia | [Instagram](https://www.instagram.com/reel/DgFOtpOhgLT/) | Edição com Claude Code em 8 passos, terminando numa skill. |
| R11 | 2026-11-28 | @rodcoppi.ai | [Instagram](https://www.instagram.com/reel/Dd37_HKld7v/) | LTX 2.5: vídeo 4K com som, local. |
| R10 | 2026-11-28 | @rawdot.shop | [Instagram](https://www.instagram.com/reel/DgGiVk6BGSX/) | Setup de edição: Claude Pro, VS Code, Node, Git, FFmpeg, Remotion, Whisper e CLAUDE.md. |
| R9 | 2026-11-28 | @nicola.om | [Instagram](https://www.instagram.com/reel/DfzahusDkzN/) | 5 plugins: OmniRoute, Claude-Mem, Headroom, Claude Code Setup, Task Observer. |
| R8 | 2026-11-28 | @marcolang.com.br | [Instagram](https://www.instagram.com/reel/Df9eiy2SVNF/) | 20 repositórios de animação: skills, motores e complementos. |
| R7 | 2026-11-28 | @jotabusinessbr | [Instagram](https://www.instagram.com/reel/DfU15waS65m/) | 9 trocas de SaaS pago por open source. |
| R6 | 2026-11-28 | @falandonerd | [Instagram](https://www.instagram.com/reel/DgONdfoBTwz/) | 5 skills: HyperFrames, Impeccable, Taste Skill, Remotion, Whisper + FFmpeg 8.0. |
| R5 | 2026-11-28 | @matheusfonseca.ia | [Instagram](https://www.instagram.com/reel/DfCN3-8PsV_/) | instagram-agent-skill: skills para tocar um perfil de Instagram. |
| R4 | 2026-11-28 | Igor Henrique | [Facebook](https://www.facebook.com/share/r/1DvAQu9r8t/) | Máquina de Reels: Remotion + HyperFrames, FFmpeg, Whisper e yt-dlp, com estilo aprendido de referências. |
| R3 | 2026-11-28 | @guivilas.ia | [Instagram](https://www.instagram.com/reel/DemDwS1kdSZ/) | OpenMontage: ideia vira roteiro, imagens, som e montagem. |
| R2 | 2026-11-28 | @yanbrauer_ | [Instagram](https://www.instagram.com/reel/DgNYNNvTlmd/) | 4 repositórios para vídeos sem cara de IA: bang-motion, vox-director, huashu-art-motion, claude-drawing-skill. |
| R1 | 2026-11-28 | @manodoscriativos | [Instagram](https://www.instagram.com/reel/Df8Bbt1Brc3/) | Escritório 3D dos agentes estilo GTA: o original é só por DM (descartado); entrou o Pixel Agents como alternativa pública. |

---
Gerado por `scripts/build.py` a partir de `data/catalog.json`. Não edite este arquivo à mão.
