from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import chess
from .config import settings
from .schemas import NewGameRequest, MoveRequest, AnalyzeRequest
from .chess_service import create_game, get_game, play_user_move, play_engine_move, pgn_text, result
from .engine import ChessEngine, EngineUnavailable
from .explanations import explain_position

app = FastAPI(title="Xadrez Professor API", version="0.1.0",
              description="API educacional para partidas e explicações de xadrez.")
origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False,
                   allow_methods=["GET", "POST"], allow_headers=["*"])
engine = ChessEngine()

@app.get("/api/health")
def health():
    return {"status": "ok", "engine_configured": engine.available(),
            "target_elo_default": settings.target_elo}

@app.post("/api/games")
def new_game(payload: NewGameRequest):
    game_id, game = create_game(payload.user_color, payload.target_elo)
    # Se o jogador escolhe pretas, o treinador faz o primeiro lance.
    coach_move = None
    feedback = "Você joga primeiro."
    if game.user_color == chess.BLACK:
        try:
            move = engine.choose_move(game.board, game.target_elo)
            san = play_engine_move(game, move)
            coach_move = san
            feedback, _ = explain_position(game.board, san, "coach")
        except EngineUnavailable as exc:
            raise HTTPException(status_code=503, detail=str(exc))
    return {"game_id": game_id, "fen": game.board.fen(), "turn": "white" if game.board.turn else "black",
            "coach_move": coach_move, "feedback": feedback, "pgn": pgn_text(game)}

@app.post("/api/move")
def make_move(payload: MoveRequest):
    try:
        game = get_game(payload.game_id)
        if game.board.is_game_over(claim_draw=True):
            raise HTTPException(status_code=409, detail="A partida já terminou.")
        expected_user_turn = game.user_color == game.board.turn
        if not expected_user_turn:
            raise HTTPException(status_code=409, detail="Agora é a vez do treinador.")
        _, user_san = play_user_move(game, payload.uci)
        user_feedback, user_tags = explain_position(game.board, user_san, "user")
        if game.board.is_game_over(claim_draw=True):
            return {"game_id": payload.game_id, "fen": game.board.fen(), "user_san": user_san,
                    "coach_san": None, "turn": "white" if game.board.turn else "black",
                    "game_over": True, "result": result(game), "feedback": user_feedback,
                    "concept_tags": user_tags, "pgn": pgn_text(game)}
        move = engine.choose_move(game.board, game.target_elo)
        coach_san = play_engine_move(game, move)
        coach_feedback, coach_tags = explain_position(game.board, coach_san, "coach")
        return {"game_id": payload.game_id, "fen": game.board.fen(), "user_san": user_san,
                "coach_san": coach_san, "turn": "white" if game.board.turn else "black",
                "game_over": game.board.is_game_over(claim_draw=True), "result": result(game),
                "feedback": f"Seu lance: {user_feedback} Treinador: {coach_feedback}",
                "concept_tags": list(dict.fromkeys(user_tags + coach_tags)), "pgn": pgn_text(game)}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except EngineUnavailable as exc:
        raise HTTPException(status_code=503, detail=str(exc))

@app.post("/api/analyze")
def analyze(payload: AnalyzeRequest):
    try:
        game = get_game(payload.game_id)
        return {"pgn": pgn_text(game), "moves": game.history,
                "message": "Revisão básica disponível. A próxima etapa é comparar cada lance com análise de motor e gerar explicações por momento crítico."}
    except KeyError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
