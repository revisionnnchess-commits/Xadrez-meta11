# Roadmap do Xadrez Professor

## Fase 0 — Base técnica (incluída)
- [x] Estrutura de repositório.
- [x] API FastAPI inicial.
- [x] Integração UCI com Stockfish.
- [x] Limite de força configurável.
- [x] Frontend inicial.
- [x] Documentação e cuidados de segurança.

## Fase 1 — Partida realmente jogável
- [ ] Validar visualmente todos os lances legais antes do envio.
- [ ] Arrastar e soltar peças.
- [ ] Promoção de peões com escolha de peça.
- [ ] Roque, en passant e orientação do tabuleiro testados.
- [ ] Botão de desistir, empate e reiniciar.
- [ ] Corrigir o fluxo de abertura quando o usuário escolhe pretas.
- [ ] Testes automatizados de partidas completas.

## Fase 2 — Professor que explica de verdade
- [ ] Analisar a posição antes e depois de cada lance.
- [ ] Comparar lance jogado com melhor lance do motor.
- [ ] Classificar: excelente, bom, imprecisão, erro e erro grave.
- [ ] Explicar ameaças, peças penduradas, táticas e planos.
- [ ] Explicar cadeias de peões, rupturas, casas fracas e peças boas/ruins.
- [ ] Mostrar uma variante curta e explicar por que ela funciona.
- [ ] Distinguir explicação certa de hipótese; não inventar motivos.
- [ ] Fazer perguntas socráticas antes de revelar a resposta.

## Fase 3 — Plano de estudos
- [ ] Diagnóstico de pontos fortes e fracos.
- [ ] Exercícios personalizados a partir das partidas.
- [ ] Treino de tática por tema.
- [ ] Lições de finais e estruturas de peões.
- [ ] Revisão espaçada dos erros recorrentes.
- [ ] Painel de progresso sem transformar rating em única medida.

## Fase 4 — Comunidade
- [ ] Perfis opcionais e privados por padrão.
- [ ] Compartilhamento voluntário de PGN.
- [ ] Lições criadas pela comunidade com revisão.
- [ ] Traduções e acessibilidade.
- [ ] Moderação e canal de reporte.

## Fase 5 — Produção
- [ ] Banco de dados e migrações.
- [ ] Rate limiting, observabilidade e backups.
- [ ] Política de privacidade e termos.
- [ ] Deploy separado de frontend e backend.
- [ ] Teste de carga e proteção contra abuso.
- [ ] Revisão de licenças de todas as dependências e assets.

## Critério de qualidade pedagógica

O professor não deve apenas dizer "melhor era X". Deve explicar:
1. Qual era a ameaça ou desequilíbrio?
2. Qual ideia o lance escolhido apoia?
3. O que o adversário poderia fazer?
4. Qual conceito pode ser reutilizado em outra partida?
5. Que pergunta ajuda o aluno a descobrir isso sozinho?
