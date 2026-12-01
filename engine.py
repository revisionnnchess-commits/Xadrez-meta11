import chess
import chess.engine
from .config import settings

class EngineUnavailable(RuntimeError):
    pass

class ChessEngine:
    def __init__(self):
        self.path = settings.stockfish_path.strip()

    def available(self) -> bool:
        return bool(self.path)

    def choose_move(self, board: chess.Board, target_elo: int) -> chess.Move:
        if not self.path:
            raise EngineUnavailable(
                "Stockfish não configurado. Defina STOCKFISH_PATH no arquivo .env."
            )
        try:
            with chess.engine.SimpleEngine.popen_uci(self.path) as engine:
                options = engine.options
                config = {}
                if "UCI_LimitStrength" in options:
                    config["UCI_LimitStrength"] = True
                if "UCI_Elo" in options:
                    config["UCI_Elo"] = min(max(target_elo, 1350), 2850)
                if config:
                    engine.configure(config)
                limit = chess.engine.Limit(
                    time=settings.engine_time_limit,
                    depth=settings.engine_depth
                )
                result = engine.play(board, limit)
                if result.move is None:
                    raise EngineUnavailable("O motor não retornou um lance.")
                return result.move
        except FileNotFoundError as exc:
            raise EngineUnavailable("Executável Stockfish não encontrado. Confira STOCKFISH_PATH.") from exc
