# Manual de Ferramentas & Workflows — Tempo de Reprogramar

Catálogo vivo de ferramentas, skills e modelos de IA para os projetos do canal. **66 ferramentas · 6 workflows · 14 URLs analisadas** · atualizado em 2026-11-28.

**Navegar:** abra `docs/index.html` no navegador (funciona offline) ou publique `docs/` no GitHub Pages.

**Atualizar:** cole uma URL no Claude e escreva "adiciona ao manual". Veja `CLAUDE.md`.

## Workflows

| ID | Workflow | Para quê | Custo | Ferramentas |
| --- | --- | --- | --- | --- |
| W1 | Edição automática de vídeo gravado | Reels e Shorts a partir de uma gravação bruta | Grátis | human-edit, FFmpeg, Whisper (OpenAI), yt-dlp, Remotion, HyperFrames (HeyGen), Herk Edit Kit (Nate Herk), SkillSpector (NVIDIA) |
| W2 | Vídeo animado sem aparecer | Explicativos, listas, frases e motion graphics para o canal | Grátis | HyperFrames (HeyGen), Remotion, bang-motion, Lemo Opuscar, Motion Graphics Skills, claude-drawing-skill, Impeccable, Taste Skill, Whisper (OpenAI), VoiceStudio, SkillSpector (NVIDIA) |
| W3 | Vídeo completo com avatar e voz | Aulas e vídeos longos sem câmera | Grátis local (exige GPU) | OpenMontage, LongCat Video Avatar, LTX 2.5 (Lightricks), VoiceStudio, ElevenLabs (conector), FFmpeg, SkillSpector (NVIDIA) |
| W4 | Cena cinematográfica com IA | Aberturas, trailers e trechos com cara de filme | Pago (gerador de vídeo) ou local com LTX | storyboard-cinematografico, da-historia-aos-clipes, diretor-de-cinema, diretor-de-animacao, Skills de personagem e cena (instaladas), LTX 2.5 (Lightricks), Open-Higgsfield-AI, FFmpeg |
| W5 | Instagram no piloto automático com aprovação | Planejar, produzir, agendar e aprender com as métricas | Grátis + conta Metricool | instagram-agent-skill, Agent Reach, Metricool (conector), gravity-blueprint, HyperFrames (HeyGen), SkillSpector (NVIDIA) |
| W6 | Produto digital (app, site, SaaS) | App do canal, consultoria e clones | Grátis até o deploy | replica-skill (pacote), Claude Code Setup (plugin oficial), Impeccable, Taste Skill, Cal.diy, Chatwoot, OpenProject, AppFlowy, OmniRoute, Headroom, Claude-Mem, Product Launch Motion, Ponytail, FreeLLMAPI, SkillSpector (NVIDIA) |

## A. Motores de vídeo por código

A base que transforma código em vídeo.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [HyperFrames (HeyGen)](https://github.com/heygen-com/hyperframes) | Motor / biblioteca | Grátis | 91.9k | 2026-11-28 | Novo | Editor de vídeo open source feito para agentes: você (ou o Claude) escreve HTML e ele renderiza MP4. Animações GSAP, legendas, narração, visual que reage ao áudio e site que vira vídeo. Tem app Studio grátis. |
| [Remotion](https://github.com/remotion-dev/remotion) | Motor / biblioteca | Grátis | 76.3k | 2026-11-28 | Instalado | Cria vídeos em React: cenas, textos, gráficos e legendas viram código e são renderizados em MP4. Já instalado aqui como plugin com 13 skills. |
| [Motion (motion.dev)](https://github.com/motiondivision/motion) | Motor / biblioteca | Grátis | 35.7k | 2026-11-26 | Novo | Biblioteca moderna de animação para React e JavaScript: molas, rolagem e gestos. |
| [Lottie Web](https://github.com/airbnb/lottie-web) | Motor / biblioteca | Grátis | 32.6k | 2025-09-01 | Novo | Toca animações exportadas do After Effects (arquivos JSON) na web, Android, iOS e React Native. |
| [GSAP](https://github.com/greensock/GSAP) | Motor / biblioteca | Grátis | 31.4k | 2026-11-04 | Novo | Biblioteca de animação para a web. É o motor das animações dentro do HyperFrames. |

## B. Skills de motion e animação

Ensinam o Claude a animar bem em cima dos motores.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [Lemo Opuscar](https://github.com/lemomo-ai/lemo-opuscar) | Pacote de skills | Grátis | 22.4k | 2026-11-26 | Novo | Caixa de estilos de filme feitos em código para o Claude Code: 99 estilos prontos (aquarela, cinema, colagem…) e a opção de criar o seu. Cada estilo é um prompt de estilo + um filme demo feito só com código, sem modelo de vídeo. |
| [Remotion Skills (oficial)](https://github.com/remotion-dev/skills) | Pacote de skills | Grátis | 8.2k | 2026-11-24 | Instalado (parcial) | Skills oficiais de agente do Remotion. O plugin remotion instalado aqui já cobre a maior parte. |
| [huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | Skill | Grátis | 7.9k | 2026-11-28 | Novo | Anima obras de arte com código: 35 estilos artísticos e 9 formatos de narração (repositório em chinês). |
| [Lottie Motion Design Skill (LottieFiles)](https://github.com/LottieFiles/motion-design-skill) | Skill | Grátis | 3.8k | 2026-11-23 | Novo | Princípios universais de motion design para agentes: tempo, easing, coreografia e os princípios de animação da Disney adaptados para interface. Feita pela LottieFiles. |
| [vox-director](https://github.com/Alisa0808/vox-director) | Skill | Freemium | 3.3k | 2026-10-05 | Avaliar | Transforma um tema em vídeo explicativo pronto no estilo colagem de papel da Vox, de ponta a ponta, usando Atlas Cloud + FFmpeg. |
| [Herk Edit Kit (Nate Herk)](https://github.com/nateherkai/herk-edit-kit) | Pacote de skills | Grátis | 3.2k | 2026-10-14 | Novo | Edita vídeos, Reels e Shorts com Claude Code ou Codex: 15 skills, cortes guiados pela transcrição, storytelling, 406 cards de motion graphics e templates de HyperFrames. |
| [bang-motion](https://github.com/bangtutorial/bang-motion) | Skill | Grátis | 3.1k | 2026-09-15 | Novo | Motion graphics no navegador: aberturas, promos, vinhetas, tipografia cinética e cinco estilos de vídeo explicativo que se movem como vídeo, não como slide. Gera um único index.html. |
| [Animate](https://github.com/cth9191/animate) | Skill | Grátis | 2.3k | 2026-10-05 | Novo | Animação procedural em qualquer estilo: vídeos curtos em um único arquivo canvas, com história, visual e storyboard aprovados por etapas. Tem 7 estilos prontos ou um copiado das suas referências, sincroniza com a sua música e gera todos os formatos a partir de uma peça. |
| [Motion Graphics (Barty-Bart)](https://github.com/Barty-Bart/motion-graphics) | Pacote de skills | Grátis | 1.6k | 2026-10-13 | Novo | Skills de motion graphics para Claude Code e Codex, com imagens de apoio. |
| [Claude Remotion Skill](https://github.com/haidrrrry/claude-remotion-skill) | Skill | Grátis | 1.4k | 2026-08-12 | Novo | Ensina o Claude a criar e editar vídeos de motion graphics no Remotion: B-roll, legendas e design de som a partir de um prompt. |
| [Claude Motion Design](https://github.com/howseen-ai/claude-motion-design) | Skill | Grátis | 905 | 2026-10-04 | Novo | Vídeos de motion design só com código: HTML + Playwright + FFmpeg. Sem After Effects e sem licença do Remotion. |
| [Motion Graphics Skills](https://github.com/charlie947/motion-graphics-skills) | Pacote de skills | Grátis | 848 | 2026-10-11 | Novo | 13 skills de motion graphics para lançamentos, em que cada quadro é código. Sem After Effects e sem gerador de vídeo. |
| [Product Launch Motion](https://github.com/AbubakrChan/product-launch-motion) | Skill | Grátis | 551 | 2026-10-21 | Novo | Vídeos de lançamento de produto nível Dribbble, feitos em código: uma forma que nunca corta, molas, um cursor guiando cada mudança e efeitos sonoros na batida. |
| [claude-drawing-skill](https://github.com/cloveric/claude-drawing-skill) | Skill | Grátis local | 450 | 2026-11-08 | Novo | O Claude pinta com código em 83 estilos (aquarela, nanquim, ukiyo-e, vitral, livro infantil...) e gera GIFs do desenho sendo feito. Não usa modelo de imagem: só CPU. |
| [Awesome Motion Design Agent Skills](https://github.com/frankxai/awesome-motion-design-agent-skills) | Catálogo | Grátis | 295 | 2026-11-28 | Referência | Lista curada de skills de motion design (GSAP, Motion, Remotion, Lottie, Rive), boa para descobrir novas. |
| [Motion Design Skills](https://github.com/iart-ai/motion-design-skills) | Pacote de skills | Grátis | 285 | 2026-11-11 | Novo | Fundamentos de motion design como skills: ritmo, tipografia, cor, composição, After Effects, Remotion, logos e fundos. |
| [Motion Dev Animations](https://github.com/199-biotechnologies/motion-dev-animations-skill) | Skill | Grátis | 247 | 2026-03-30 | Novo | Skill para a biblioteca Motion.dev: animações a 120 fps, física de mola, efeitos de rolagem e gestos. |
| [HyperFrames Motion Reel](https://github.com/Sunwood-ai-labs/hyperframes-motion-reel-skill) | Skill | Grátis | 213 | 2026-09-29 | Novo | Reels de motion com cara de showreel e sincronizados com a batida (120 BPM / 60 FPS), feitos no HyperFrames. |
| [Klik Anim](https://github.com/t3knobox/klik-anim-skill-creation) | Pacote de skills | Grátis | 109 | 2026-08-06 | Novo | Duas skills para motion graphics no Remotion: as leis de animação (klik-anim-bible) e o pipeline de produção de ponta a ponta (klik-remotion-method). |
| video-making | Skill instalada | Grátis | — | — | Instalado | Skill instalada para criar um vídeo novo do zero. |
| humanblender-camera | Skill instalada | Grátis | — | — | Instalado | Movimento de câmera e blocagem no Blender, depois prompt para Seedance. |

## C. Edição e pós-produção

Cortes, legendas, conversão e gravação.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Aplicativo | Grátis local | 211.3k | 2026-11-24 | Novo | Baixa vídeos e áudios de referência pela linha de comando (só quando o download é permitido). |
| [Whisper (OpenAI)](https://github.com/openai/whisper) | Modelo de IA | Grátis local | 113.6k | 2026-08-31 | Novo | Transcreve a fala (inclusive em português) e gera legendas sincronizadas. Roda no seu computador. |
| [FFmpeg](https://github.com/FFmpeg/FFmpeg) | Aplicativo | Grátis local | 68.3k | 2026-11-28 | Novo | Canivete suíço do vídeo: corta, junta, converte, comprime e exporta. Base de qualquer edição automática. |
| [Cap](https://github.com/CapSoftware/Cap) | Aplicativo | Grátis | 25.7k | 2026-11-27 | Novo | Gravador de tela open source, alternativa ao Loom (US$ 18/mês). Gravações bonitas e fáceis de compartilhar. |
| human-edit | Skill instalada | Grátis | — | — | Instalado | Edita vídeo falado em 9:16: decupagem, gancho, cortes de pausa, zoom, inserts, legendas, CTA e áudio. |

## D. Produção completa

Pipelines que vão da ideia ao vídeo final.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) | Pipeline | Freemium | 84k | 2026-11-16 | Avaliar | Estúdio de vídeo completo dentro do Claude Code: pesquisa, roteiro, imagens, som, montagem e renderização. São 12 pipelines, mais de 100 ferramentas e mais de 700 arquivos de skill. Tem um caminho 100% grátis com acervos abertos. |

## E. Vídeo e avatar com IA

Gerar imagem em movimento e falar sem aparecer.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [LTX 2.5 (Lightricks)](https://github.com/Lightricks/LTX-Video) | Modelo de IA | Grátis local | 11.5k | 2026-11-02 | Avaliar | Gera vídeo em 4K com som no seu computador e mantém personagem, luz e voz entre cortes. Pesos abertos; roda em placa de vídeo e em Mac. |
| [LongCat Video Avatar](https://github.com/MeiGen-AI/LongCat-Video-Avatar) | Modelo de IA | Grátis | 494 | — | Avaliar | Foto + áudio viram um vídeo seu falando, com boca sincronizada, expressão no rosto e movimento do corpo. Dá para testar no site sem instalar. |
| [Open-Higgsfield-AI](https://github.com/ClabstreamTeam/Open-Higgsfield-AI) | Aplicativo | Freemium | 479 | 2026-04-19 | Avaliar | Alternativa open source ao Higgsfield (US$ 19/mês): estúdio de imagem e cinema com mais de 20 modelos. O estúdio é grátis; a geração pela API é paga. |
| Skills de personagem e cena (instaladas) | Skill instalada | Grátis | — | — | Instalado | gta-scene-director, wan-scene-director, character-sheet-studio, photoshooting e personagens-com-cara-de-filme: personagens, referências e cenas consistentes para vídeo com IA. |

## F. Voz e narração

Clonagem, síntese e ditado.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [VoiceStudio](https://github.com/debpalash/VoiceStudio) | Aplicativo | Grátis local | 119.7k | 2026-11-28 | Avaliar | Alternativa 100% local e open source ao ElevenLabs: clonagem e design de voz, dublagem, ditado, transcrição e audiolivros em 646 idiomas. |
| [OpenWhispr](https://github.com/OpenWhispr/openwhispr) | Aplicativo | Grátis local | 12.4k | 2026-11-27 | Novo | Ditado por voz que transforma fala em texto com modelos locais (Parakeet/Whisper) ou na nuvem. Alternativa ao Wispr Flow (US$ 15/mês). |
| [ElevenLabs (conector)](https://elevenlabs.io) | Conector | Pago | — | — | Conectado | Voz, clonagem, imagem e vídeo pelo conector já ligado. Gasta créditos: sempre pedir antes. |

## G. Prompts de vídeo e cinema

Direção de cena para geradores como Seedance.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| diretor-de-cinema | Skill instalada | Grátis | — | — | Instalado | Transforma uma ideia em prompt Seedance com cara de filmado: câmera na mão, luz prática, continuidade. |
| diretor-de-animacao | Skill instalada | Grátis | — | — | Instalado | Prompts de animação para Seedance 2.0/2.5, com catálogo de falhas para corrigir. |
| da-historia-aos-clipes | Skill instalada | Grátis | — | — | Instalado | Transforma roteiro ou história em clipes de até 15 s com prompts prontos. |
| storyboard-cinematografico | Skill instalada | Grátis | — | — | Instalado | Transforma roteiro em storyboard desenhado, com continuidade de personagens e câmera. |

## H. Instagram e distribuição

Planejar, publicar e medir.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | Pacote de skills | Grátis | 10.1k | 2026-09-13 | Novo | Treze skills que tocam uma conta de Instagram: Reels a partir de 26 fórmulas de gancho pontuadas, pesquisa viral, revisor de legenda e humanizador de texto. |
| [Metricool (conector)](https://metricool.com) | Conector | Freemium | — | — | Conectado | Agenda posts e lê métricas de Instagram, TikTok e YouTube pelo conector já ligado. |
| gravity-blueprint | Skill instalada | Grátis | — | — | Instalado | Painel de inteligência de conteúdo: linhas editoriais, métricas, conteúdos líderes e comentários. |

## I. Design e qualidade visual

Evitar a cara de IA genérica.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | Pacote de skills | Grátis | 122.6k | 2026-11-26 | Novo | Dá "bom gosto" ao agente: direção de arte, imagens de referência e conferência no navegador, em vez de páginas genéricas de IA. |
| [Impeccable](https://github.com/pbakaus/impeccable) | Skill | Grátis | 118.4k | 2026-11-28 | Novo | Vocabulário de design para o agente: comandos para polir e ousar, revisão com critique e audit, e regras que barram visual genérico de IA antes de publicar. |
| frontend-design | Skill instalada | Grátis | — | — | Instalado | Direção estética e tipografia para interfaces. |

## J. Produtividade do Claude Code

Memória, tokens, custo e skills.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Plugin | Grátis | 200.7k | 2026-11-22 | Avaliar | Faz o agente pensar como o "sênior mais preguiçoso da sala": escreve só o código necessário e evita complicar. No vídeo, o gasto de tokens caiu cerca de 52% numa sequência de tarefas. |
| [Claude-Mem](https://github.com/thedotmack/claude-mem) | Plugin | Grátis | 120.3k | 2026-11-28 | Avaliar | Memória entre sessões: registra o que o agente fez, comprime com IA e devolve o contexto certo na próxima sessão. |
| [OmniRoute](https://github.com/cheaper-inference/OmniRoute) | Gateway / proxy | Grátis | 90.9k | 2026-11-28 | Avaliar | Gateway de IA: um endpoint para 375 provedores (mais de 150 grátis) e 1.400+ modelos. Quando a cota acaba, passa para outro modelo sozinho, e a compressão economiza de 15% a 95% dos tokens. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Gateway / proxy | Grátis | 81.1k | 2026-11-28 | Avaliar | Comprime saídas de ferramentas, logs, arquivos e trechos de RAG antes de chegarem ao modelo: cerca de 20% menos tokens em código e de 60% a 95% em JSON, com as mesmas respostas. |
| [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi) | Gateway / proxy | Grátis | 59.7k | 2026-11-28 | Avaliar | Junta 87 provedores e 1.313 modelos grátis atrás de um único endereço /v1, com roteamento inteligente, troca automática quando um cai e chaves criptografadas. O autor indica uso pessoal e experimental. Alternativa ao OmniRoute. |
| [Claude Code Setup (plugin oficial)](https://github.com/anthropics/claude-plugins-official) | Plugin | Grátis | 48.5k | 2026-11-28 | Avaliar | Plugin oficial da Anthropic que analisa o projeto e recomenda as automações certas para o Claude Code: hooks, skills, servidores MCP, subagentes e comandos. Só recomenda; não altera arquivos. |
| [Pixel Agents](https://github.com/pixel-agents-hq/pixel-agents) | Aplicativo | Grátis | 10.4k | 2026-11-20 | Avaliar | Escritório virtual em pixel art: cada terminal do Claude Code vira um personagem que anda, senta à mesa e mostra o que está fazendo (digitando, lendo, esperando você). Sub-agentes e times aparecem como personagens separados. Roda no VS Code ou no navegador. Alternativa pública ao "Escritório dos Agentes" do R1. |
| [Task Observer](https://github.com/rebelytics/one-skill-to-rule-them-all) | Skill | Grátis | 4.1k | 2026-11-27 | Avaliar | Meta-skill que observa as sessões e transforma correções e fluxos repetidos em propostas de skill, cada uma com evidência. Nada muda sem a sua aprovação. |
| skill-creator | Skill instalada | Grátis | — | — | Instalado | Cria, testa e melhora skills. |

## K. Alternativas open source a SaaS

Trocas grátis para ferramentas pagas.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [AppFlowy](https://github.com/AppFlowy-IO/AppFlowy) | Aplicativo | Grátis | 79.7k | 2026-11-15 | Novo | Alternativa open source ao Notion (US$ 12/mês): projetos, wikis e times com IA, sem perder o controle dos dados. |
| [Cal.diy](https://github.com/calcom/cal.diy) | Aplicativo | Grátis | 50.5k | 2026-11-13 | Novo | Agendamento open source, alternativa ao Calendly (US$ 12/mês). Bom para a agenda da consultoria. |
| [Chatwoot](https://github.com/chatwoot/chatwoot) | Aplicativo | Grátis | 40.7k | 2026-11-28 | Novo | Central de atendimento open source (chat ao vivo, e-mail, vários canais), alternativa ao Intercom (US$ 39/mês) e ao Zendesk. |
| [OpenProject](https://github.com/opf/openproject) | Aplicativo | Grátis | 17.8k | 2026-11-28 | Novo | Gestão de projetos open source, alternativa ao Asana (US$ 13/mês) e ao Jira: agile, Gantt, roadmap e apontamento de horas. |
| [OpenSEO](https://openseo.so) | Aplicativo | Grátis | — | — | Avaliar | Alternativa open source a Semrush e Ahrefs (US$ 139/mês) para SEO. O vídeo mostra openseo.so; o repositório oficial ainda não foi confirmado. |

## L. Clonar apps

Do mapeamento ao deploy.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| replica-skill (pacote) | Skill instalada | Grátis | — | — | Instalado | Onze skills, do mapeamento do app original ao deploy do clone com marca própria: recon, architect, design, build, backend, test, diff, entrepreneur, brand, launch e deploy. |

## M. Pesquisa e segurança

Pesquisar na internet e checar skills antes de instalar.

| Ferramenta | Tipo | Custo | ★ | Atualizado | Status | Descrição |
| --- | --- | --- | --- | --- | --- | --- |
| [Agent Reach](https://github.com/Panniantong/Agent-Reach) | Aplicativo | Grátis | 115.6k | 2026-11-24 | Novo | Dá ao agente acesso à internet: lê e pesquisa Reddit, YouTube, X (Twitter), GitHub e outros com uma única linha de comando, sem pagar API. Bom para pesquisar o que está em alta no nicho antes de roteirizar. |
| [SkillSpector (NVIDIA)](https://github.com/NVIDIA/SkillSpector) | Aplicativo | Grátis | 28k | 2026-11-28 | Novo | Scanner de segurança da NVIDIA para skills de agentes: encontra vulnerabilidades, código malicioso, prompt injection, vazamento de dados e riscos de dependência em skills do Claude Code, Codex e MCP antes de você instalar. |

## Fontes analisadas

| ID | Data | Autor | Link | O que trouxe |
| --- | --- | --- | --- | --- |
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
