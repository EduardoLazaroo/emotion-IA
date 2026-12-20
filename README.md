# Emotionfy (Emotion-IA) — Análise emocional de letras e geração de imagens com IA

![Emotionfy (Emotion-IA) — Análise emocional de letras e geração de imagens com IA](docs/thumbnail.webp)

**Emotionfy** é uma plataforma distribuída de sinestesia computacional que transforma a música atualmente reproduzida pelo usuário no **Spotify** em uma experiência visual e emocional personalizada. O sistema orquestra um **API Gateway** com autenticação OAuth 2.0, um extrator de letras musicais com web scraping no **Genius**, e um **microserviço dedicado de inteligência artificial** que decompõe a letra em 8 dimensões afetivas via **OpenAI GPT**, sintetizando obras artísticas geradas em tempo real com **DALL-E 3**.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![Spotify](https://img.shields.io/badge/Spotify_Web_API-OAuth_2.0-1DB954?logo=spotify&logoColor=white)](https://developer.spotify.com/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5_%7C_DALL--E_3-412991?logo=openai&logoColor=white)](https://platform.openai.com/)
[![License](https://img.shields.io/badge/Licença-MIT-green)](LICENSE)

> Contexto: projeto pessoal de estudo desenvolvido em maio de 2025, integrando APIs de terceiros (Spotify, Genius e OpenAI).

## Sobre

A ideia é responder a uma pergunta simples: que imagem combina com a música que estou ouvindo agora? O usuário faz login com a conta do Spotify, a aplicação descobre a faixa em reprodução, busca a letra no Genius e envia o texto para um serviço de IA. Esse serviço pede ao GPT uma leitura estruturada da letra (emoção, cores, tema, tom, mensagem, recursos estilísticos e palavras-chave) e usa essas respostas para montar o prompt de uma imagem no DALL-E 3.

O projeto foi dividido em dois processos Flask: o gateway web (porta 5000), que cuida do OAuth, da sessão e da interface, e o serviço de IA (porta 5001), que concentra as chamadas à OpenAI. O gateway repassa as requisições de análise e geração para o serviço de IA. A resposta do GPT segue um formato fixo e é convertida em campos com expressões regulares.

## Demonstração

![Painel do Emotionfy](docs/screenshots/01-painel.png)

> A captura mostra o template da tela principal renderizado localmente com um perfil de exemplo. A tela real só aparece depois do login no Spotify, e a análise e a imagem dependem das chaves da OpenAI e do Genius, que não foram usadas nesta revisão.

---

## Arquitetura Distribuída do Sistema

O sistema é dividido em dois serviços cooperantes desacoplados e três integrações com provedores de nuvem:

![Arquitetura Distribuída do Emotionfy](evidencias/arquitetura_emotionfy.png)

### Componentes Principais:
1. **API Gateway Web (Porta 5000 – `main.py` & `app/routes.py`)**:
   - Gerencia o ciclo de autenticação OAuth 2.0 com o Spotify (`/login`, `/callback`);
   - Consulta o status de streaming e metadados da faixa em reprodução (`/current-track`);
   - Realiza busca e raspagem estruturada de letras no Genius via BeautifulSoup (`/testar-genius`);
   - Atua como proxy reverso para o microserviço de IA.
2. **Microserviço de IA (Porta 5001 – `analise.py`)**:
   - `POST /analisar-letra`: Extrai 8 atributos afetivos e estilísticos da letra através de engenharia de prompts rigorosa e parser regex determinístico;
   - `POST /gerar-imagem`: Constrói um prompt artístico com sinestesia cromática e dispara a síntese visual no DALL-E 3;
   - `GET /download-imagem`: Transfere a obra em alta resolução como anexo PNG para download direto.
3. **Frontend Reativo (`app/templates/index.html`)**:
   - Interface inspirada na identidade visual escura do Spotify (verde `#1db954`, cartões `#1a1a1a`), exibindo avatar do usuário, player da música, paleta cromática sinestésica e painel da arte gerada.

---

## Pipeline de Sinestesia Emocional (Decomposição 8D)

A extração semântica transforma versos musicais em tensores semânticos distribuídos em 8 dimensões estruturadas:

![Fluxo de Sinestesia Emocional](evidencias/fluxo_sinestesia_emocional_ia.png)

1. **Emoção Predominante**: Sentimento hegemônico transmitido pela canção (ex: *Melancolia*, *Euforia*, *Esperança*).
2. **Cores Sinestésicas**: Tríade de cores evocadas pela atmosfera poética (ex: *Azul Profundo*, *Cinza Chumbo*, *Prata*).
3. **Descrição Afetiva**: Parágrafo sintético (até 20 palavras) retratando o estado de espírito do eu-lírico.
4. **Tema Central**: O núcleo temático subjacente à composição musical.
5. **Tom Narrativo**: Perspectiva discursiva (ex: *Introspectivo*, *1ª pessoa*, *Crítico*).
6. **Mensagem Central**: Intenção ou manifesto filosófico do compositor.
7. **Dispositivos Estilísticos**: Figuras de linguagem e recursos poéticos identificados (antíteses, metáforas, aliterações).
8. **Palavras-chave**: Termos âncora para condicionamento semântico do modelo de difusão DALL-E 3.

---

## Validação

Nesta revisão, com o test client do Flask e sem chamar APIs externas: `GET /` → 302 para `/login`; `GET /login` → 302 para a autorização do Spotify; `GET /callback` sem código → 400; `GET /current-track` sem sessão → 401; `POST /analisar-letra` sem texto → 400; `POST /gerar-imagem` sem análise prévia → 400.

O log de uma validação anterior, que também incluiu uma análise de letra, está resumido abaixo:

- **Microserviço de IA (Porta 5001)**:
  - Validação de payload: Requisição vazia rejeitada corretamente com **HTTP 400** (`error: Campo 'texto' é obrigatório`);
  - Requisição de imagem sem análise prévia bloqueada com **HTTP 400**;
  - Extração de sinestesia testada sobre a letra clássica *Wish You Were Here* (Pink Floyd): Emoção classificada como *Melancolia*, paleta *Azul Profundo, Cinza Chumbo, Prata*;
  - Montagem dinâmica do prompt DALL-E 3 validada com integração completa de todas as 8 dimensões.
- **API Gateway (Porta 5000)**:
  - `GET /` -> Redirecionamento **HTTP 302** para `/login`;
  - `GET /login` -> Redirecionamento **HTTP 302** para a URL oficial de autorização do Spotify OAuth com escopos de reprodução;
  - `GET /callback` sem código -> Retorno seguro **HTTP 400**;
  - `GET /current-track` sem sessão ativa -> Bloqueio seguro **HTTP 401 Unauthorized**.
- **Scraper Genius**: Testado com `BeautifulSoup` em seletores `div[data-lyrics-container='true']`, garantindo extração íntegra de estrofes líricas.

Os registros completos da execução estão disponíveis em [`evidencias/log_execucao_real.txt`](evidencias/log_execucao_real.txt).

---

## Tecnologias e Dependências

| Módulo | Tecnologias | Papel na Solução |
| :--- | :--- | :--- |
| **API Gateway** | Flask, Requests, python-dotenv | Roteamento, controle de sessão e proxy |
| **Microserviço IA** | Flask, Flask-CORS, OpenAI SDK, Regex | Extração de sentimento e síntese DALL-E 3 |
| **Autenticação & Streaming** | Spotify Web API & OAuth 2.0 | Identificação de usuário e faixa em execução |
| **Extração de Letras** | Genius API & BeautifulSoup 4 (`bs4`) | Localização e raspagem de letras |
| **Modelos de IA** | OpenAI `gpt-3.5-turbo` & `dall-e-3` | Análise lírica e geração de imagem de alta definição |
| **Frontend** | HTML5, CSS customizado (Spotify Dark), JS | Interface imersiva de usuário |

---

## Como Executar o Projeto

### Pré-requisitos
- Python 3.10+
- Um app criado no [Spotify for Developers](https://developer.spotify.com/dashboard) com o Redirect URI `http://127.0.0.1:5000/callback`
- Token da API do [Genius](https://genius.com/api-clients) e chave da OpenAI

### 1. Instalar Dependências
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente (`.env`)
Copie [`.env.example`](.env.example) para `.env` e preencha `CLIENT_ID`, `CLIENT_SECRET`, `REDIRECT_URI`, `GENIUS_API_TOKEN`, `OPENAI_API_KEY` e `FLASK_SECRET_KEY` (chave de sessão do Flask).

### 3. Iniciar os Serviços
Em um terminal, inicie o Microserviço de IA (porta 5001):
```bash
python analise.py
```

Em outro terminal, inicie o Gateway Web (porta 5000):
```bash
python main.py
```

Acesse `http://127.0.0.1:5000` e autentique sua conta Spotify para iniciar a experiência sinestésica.

---

## Estrutura do projeto

```text
emotion-IA/
├── main.py              # Gateway web (porta 5000)
├── analise.py           # Serviço de IA (porta 5001): análise da letra, imagem e download
├── app/
│   ├── __init__.py      # Criação do app Flask
│   ├── config.py        # Variáveis do Spotify
│   ├── routes.py        # Login, callback, faixa atual, Genius e proxy para o serviço de IA
│   ├── spotify.py       # Chamadas à Spotify Web API
│   ├── genius.py        # Busca e extração de letras
│   └── templates/index.html
└── evidencias/          # Diagramas e log de validação
```

Materiais de apresentação: [`APRESENTACAO.md`](APRESENTACAO.md) e [`Emotion_IA_Relatorio_Publicacao.docx`](Emotion_IA_Relatorio_Publicacao.docx).

## Autor

**Eduardo Lázaro** — [GitHub](https://github.com/EduardoLazaroo) · [LinkedIn](https://www.linkedin.com/in/eduardo-lazaroo/)

## Licença

Distribuído sob a licença MIT. Veja [LICENSE](LICENSE).
