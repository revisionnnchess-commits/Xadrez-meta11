import chess

PIECE_NAMES = {
    chess.PAWN: "peão", chess.KNIGHT: "cavalo", chess.BISHOP: "bispo",
    chess.ROOK: "torre", chess.QUEEN: "dama", chess.KING: "rei"
}

def explain_position(board: chess.Board, san: str, side: str) -> tuple[str, list[str]]:
    \"\"\"Explicação pedagógica local. Não substitui análise profunda do motor.\"\"\"
    tags = []
    parts = [f"Meu lance foi {san}."]

    if board.is_check():
        tags.append("xeque")
        parts.append("O rei está em xeque; a prioridade agora é responder legalmente à ameaça.")
    if board.is_checkmate():
        tags.append("mate")
        parts.append("A partida terminou em xeque-mate.")
    if board.is_stalemate():
        tags.append("afogamento")
        parts.append("A posição terminou em afogamento: o lado a jogar não tem lance legal, mas não está em xeque.")
    if board.is_insufficient_material():
        tags.append("material insuficiente")
        parts.append("O material restante não permite forçar mate.")

    # Motivos posicionais simples e transparentes
    if board.fullmove_number <= 10:
        tags.append("desenvolvimento")
        parts.append("Na abertura, observe desenvolvimento, disputa do centro e segurança dos reis.")
    if len(board.pieces(chess.QUEEN, chess.WHITE)) == 0 or len(board.pieces(chess.QUEEN, chess.BLACK)) == 0:
        tags.append("dama trocada")
        parts.append("Com as damas fora do tabuleiro, a segurança do rei e a atividade das peças mudam de importância.")
    if board.is_check() is False and not board.is_game_over():
        parts.append("Pergunta de treinador: qual é a ameaça mais forte do adversário e qual peça sua está menos ativa?")
    parts.append("Esta é uma explicação inicial baseada em regras e características gerais da posição; não afirma que o lance é o melhor sem uma avaliação comparativa.")
    return " ".join(parts), tags
