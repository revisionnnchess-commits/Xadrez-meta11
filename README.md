# Xadrez Professor ♟️

Um projeto educacional open-source: jogar contra um treinador de xadrez configurável, receber explicações em linguagem simples e estudar os conceitos por trás dos lances.

> **Estado do projeto:** MVP inicial estruturado. A interface e a API estão implementadas; o motor Stockfish e o provedor de explicações são opcionais e precisam ser configurados localmente/na hospedagem.

## Objetivos

- Jogar uma partida contra um adversário configurado para aproximadamente 2000 Elo.
- Receber comentários sobre os lances do treinador.
- Analisar ameaças, táticas, estrutura de peões, casas fracas, peças ativas e planos.
- Revisar a partida depois do jogo.
- Ser acessível a estudantes que não têm professor presencial.

## O que "2000 Elo" significa aqui

O projeto usa `UCI_LimitStrength` e `UCI_Elo` do Stockfish quando essas opções existem. Isso cria um **nível de força aproximado**, não uma garantia de equivalência com 2000 Elo no Chess.com, Lichess ou FIDE. O rating depende do controle de tempo, versão do motor, hardware e plataforma.

## Tecnologias

- Backend: Python 3.11+, FastAPI, python-chess.
- Motor: Stockfish (opcional, executado localmente no servidor).
- Frontend: HTML, CSS e JavaScript sem framework obrigatório.
- Explicações: sistema pedagógico local com opção de integrar um provedor compatível com API OpenAI.

## Estrutura

```text
xadrez-professor/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── chess_service.py
│   │   ├── engine.py
│   │   ├── explanations.py
│   │   ├── schemas.py
│   │   └── config.py
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── docs/
│   ├── ROADMAP.md
│   ├── ARQUITETURA.md
│   ├── CONTRIBUINDO.md
│   └── DIDATICA.md
├── .gitignore
├── LICENSE
└── README.md
```

## Rodar localmente

### 1. Backend

Requer Python 3.11 ou superior.

```bash
cd backend
python -m venv .venv
```

Windows:
```powershell
.venv\Scripts\activate
```

Linux/macOS/Termux:
```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Copie `.env.example` para `.env`, ajuste `STOCKFISH_PATH` para o executável do Stockfish e inicie:

```bash
uvicorn app.main:app --reload
```

API: `http://127.0.0.1:8000`  
Documentação interativa: `http://127.0.0.1:8000/docs`

Sem Stockfish configurado, a API ainda inicia, mas o treinador não consegue fazer lances de motor.

### 2. Frontend

Abra `frontend/index.html` no navegador. Por padrão, ele chama `http://127.0.0.1:8000`.

Se o navegador bloquear chamadas locais ao abrir o arquivo diretamente, rode um servidor estático na pasta `frontend`:

```bash
python -m http.server 5500
```

Acesse `http://127.0.0.1:5500`.

## Segurança importante

- Nunca coloque chaves de API no JavaScript do frontend.
- Não publique seu arquivo `.env`.
- Em produção, configure CORS para permitir somente seu domínio.
- Não exponha um servidor Stockfish sem limites de tempo, concorrência e uso.
- O projeto não armazena dados pessoais por padrão.
- Antes de abrir o serviço ao público, adicione rate limiting, logs sem dados sensíveis e limites de tamanho para requisições.

## Publicar

O frontend pode ser hospedado no GitHub Pages. O backend Python **não roda no GitHub Pages**: publique-o em um serviço que execute Python e configure `API_BASE` no `frontend/app.js` para o endereço público da API.

Consulte `docs/ROADMAP.md` antes de chamar esta versão de produto final. É um ponto de partida organizado, não um treinador de grande mestre pronto e infalível.
