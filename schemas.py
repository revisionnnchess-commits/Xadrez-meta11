from pydantic import BaseModel, Field

class NewGameRequest(BaseModel):
    user_color: str = Field(default="white", pattern="^(white|black)$")
    target_elo: int = Field(default=2000, ge=800, le=3000)

class MoveRequest(BaseModel):
    game_id: str
    uci: str = Field(min_length=4, max_length=5)

class AnalyzeRequest(BaseModel):
    game_id: str

class MoveResponse(BaseModel):
    game_id: str
    fen: str
    san: str
    uci: str
    turn: str
    game_over: bool
    result: str | None = None
    feedback: str
    concept_tags: list[str] = []

class GameState(BaseModel):
    game_id: str
    fen: str
    turn: str
    pgn: str
    game_over: bool
    result: str | None = None
