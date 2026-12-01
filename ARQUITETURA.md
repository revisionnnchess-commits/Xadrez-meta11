# Arquitetura

## Fluxo de uma jogada

1. O navegador envia o lance em UCI para `POST /api/move`.
2. O backend valida o lance com `python-chess`.
3. O backend registra o lance e gera uma explicação pedagógica inicial.
4. O Stockfish escolhe a resposta, com limite de força aproximado configurado.
5. O backend devolve FEN, SAN, comentário, conceitos e PGN.

## Componentes

- `chess_service.py`: estado e histórico das partidas. Nesta versão, os jogos ficam em memória e somem ao reiniciar.
- `engine.py`: comunicação UCI com Stockfish.
- `explanations.py`: explicações heurísticas simples e transparentes.
- `main.py`: endpoints HTTP e validação de entrada.
- `frontend/`: interface do tabuleiro e painel do professor.

## Limitações conhecidas do MVP

- Não há banco de dados; partidas ficam na memória do processo.
- A explicação atual é genérica e não compara a qualidade do lance com alternativas.
- A seleção do tabuleiro é simplificada e não mostra todos os lances legais antes do envio.
- O motor deve estar instalado no servidor e configurado por variável de ambiente.
- O limite Elo do Stockfish é aproximado e varia conforme ambiente.
- Ainda faltam autenticação, rate limiting, testes extensivos, acessibilidade avançada e análise de erros por centipawns.

## Próxima arquitetura recomendada

- PostgreSQL para contas, partidas e progresso, com consentimento claro.
- Redis/fila para análises demoradas.
- Serviço isolado para Stockfish, com limites de CPU, memória e tempo.
- Camada de análise: melhor lance, avaliação antes/depois, classificação de erro e variantes.
- Camada pedagógica: explicar o motivo, perguntar ao aluno e ajustar a linguagem ao nível.
- Frontend com biblioteca de tabuleiro madura e suporte a arrastar/soltar.
