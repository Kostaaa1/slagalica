from dataclasses import dataclass, field
from typing import Protocol, Any
from cv2.typing import MatLike
from .player import PlayerColor
from ..geometry import BoxPos

class GameInterface(Protocol):
    def detect_board(self, img: MatLike) -> (bool): ...
    def score_boxes(self) -> tuple[BoxPos, BoxPos]: ...
    def is_round_end_frame(self, img: MatLike) -> bool: ...
    def read_from_frame(self, img: MatLike): ...
    def serialize(self) -> Any: ...

@dataclass
class Round():
    start_ms: float | None = None
    end_ms: float | None = None
    winner: PlayerColor | None = None
    game_data: Any | None = None
    start_score: tuple[int, int] | None = None
    end_score: tuple[int, int] | None = None

    def serialize(self) -> dict[str, Any]:
        print(self)
        if (
            self.start_ms is None
            or self.end_ms is None
            or self.end_score is None
            or self.start_score is None
            or self.game_data is None
        ):
            raise ValueError("Cannot serialize an incomplete round")

        return {
            "start_ms": self.start_ms,
            "end_ms": self.end_ms,
            "winner": self.winner.name if self.winner else None,
            "start_score": list(self.start_score) if self.start_score else None,
            "end_score": list(self.end_score) if self.end_score else None,
            "game_data": self.game_data,
            # "blue_score": self.end_score[0],
        }

    def started(self) -> bool:
        return self.start_ms is not None and self.start_score is not None

    def start(self, start_ms: float, start_score: tuple[int, int]):
        if self.started(): return;
        self.start_ms = start_ms
        self.start_score = start_score 

    def set_game_data(self, game_data: Any): self.game_data = game_data

    def end(self, winner: PlayerColor | None, end_score: tuple[int, int], end_ms: float):
        self.winner = winner
        self.end_ms = end_ms
        self.end_score = end_score

    def ended(self) -> bool:
        return self.end_ms is not None and self.end_score is not None

@dataclass(kw_only=True)
class BaseGame(GameInterface):
    name: str = field(default="", init=False)
    total_rounds: int = 2
    _round_id: int = 0
    _rounds: list[Round] = field(default_factory=list[Round])

    def __post_init__(self):
        for _ in range(self.total_rounds): self._rounds.append(Round())
        print(self.name, len(self._rounds), self.total_rounds)

    def round_no(self) -> int: return self._round_id + 1

    def current_round(self) -> Round: 
        return self._rounds[self._round_id]

    def ended(self) -> bool: 
        return all(r.ended() and r.game_data for r in self._rounds)

    def advance_round(self):
        if self._round_id + 1 >= len(self._rounds): return
        self._round_id +=  1

    def collect(self) -> dict[str, dict[str, Any]]:
        return {
            f"round_{i}": r.serialize()
            for i, r in enumerate(self._rounds, start=1)
        }


# game did not end GameKoZnaZna(name='Ko zna zna', total_rounds=10, _round_id=9, _rounds=[Round(start_ms=1067000.0, end_ms=1081000.0, winner=<PlayerColor.COLOR_BLUE: 2>, game_data={'question': 'КОЈА РЕЧ ЈЕ У ЈЕДНИНИ МАЛА НАПРАВА ЗА РЕЗАЊЕ НОКТИЈУ, А У МНОЖИНИ СЕМЕНКЕ И СЛАНИ ШТАПИЋИ КОЈИ СЕ ОБИЧНО ЈЕДУ УЗ ПИЋЕ?', 'answer': 'ГРИЦКАЛИЦА,ГРИЦКАЛИЦЕ'}, start_score=(82, 39), end_score=(92, 39), end_score_set=False), Round(start_ms=1083000.0, end_ms=1101000.0, winner=<PlayerColor.COLOR_RED: 1>, game_data={'question': 'БОДО, КАНАДА, КОНКАНИ, МАЛАЈАЛАМ, МАРАТИ, ОДИЈА И ТЕЛУГУ СУ СЛУЖБЕНИ ЈЕЗИЦИ ОДРЕЂЕНИХ САВЕЗНИХ ДРЖАВА КОЈЕ ЗЕМЉЕ?', 'answer': 'ИНДИЈЕ'}, start_score=(92, 39), end_score=(92, 49), end_score_set=False), Round(start_ms=1103000.0, end_ms=1111000.0, winner=<PlayerColor.COLOR_BLUE: 2>, game_data={'question': 'ДОК ЈЕ АНОМИЈА „БЕЗАКОЊЕ“, КОЈА ГРЧКА РЕЧ ИСТОГ ПОЧЕТНОГ СЛОВА ПРЕДСТАВЉА „БЕЗВЛАШЋЕ“?', 'answer': 'АНАРХИЈА'}, start_score=(92, 49), end_score=(102, 49), end_score_set=False), Round(start_ms=1114000.0, end_ms=1127000.0, winner=<PlayerColor.COLOR_BLUE: 2>, game_data={'question': 'КОЈИ СРПСКИ СЛИКАР ЈЕ АУТОР СЛИКА ИЛИ СЕРИЈА СЛИКА „ШИД ПОД СНЕГОМ“, „ПРОЛЕЋЕ У ШИДСКИМ БАШТАМА“ И "ШИДИЈАНКЕ“?', 'answer': 'САВА ШУМАНОВИЋ'}, start_score=(102, 49), end_score=(112, 49), end_score_set=False), Round(start_ms=1129000.0, end_ms=None, winner=None, game_data={'question': '„ЈА И ТИ“ ИЗ 2012. ГОДИНЕ ЈЕ ПОСЛЕДЊИ ФИЛМ КОГ ЧУВЕНОГ ИТАЛИЈАНСКОГ РЕДИТЕЉА (1941-2018)?', 'answer': 'БЕРНАРДА БЕРТОЛУЧИЈА'}, start_score=(112, 49), end_score=None, end_score_set=False), Round(start_ms=1143000.0, end_ms=1154000.0, winner=<PlayerColor.COLOR_BLUE: 2>, game_data={'question': 'ПРВО ИЗДАЊЕ СРПСКЕ КЊИЖЕВНЕ ЗАДРУГЕ БИЛО ЈЕ ДЕЛО „ЖИВОТ И ПРИКЉУЧЕНИЈА“ КОГ АУТОРА?', 'answer': 'ДОСИТЕЈА (ДИМИТРИЈА) ОБРАДОВИЋА'}, start_score=(112, 49), end_score=(122, 49), end_score_set=False), Round(start_ms=1156000.0, end_ms=1172000.0, winner=None, game_data={'question': 'КАНТАУТОР ЖИЛБЕРТО ЖИЛ ЈЕ НЕКАДАШЊИ, А ПЕВАЧИЦА МАРГАРЕТ МЕНЕЗЕС АКТУЕЛНИ МИНИСТАР КУЛТУРЕ КОЈЕ ЈУЖНОАМЕРИЧКЕ ДРЖАВЕ?', 'answer': 'БРАЗИЛА'}, start_score=(122, 49), end_score=(122, 49), end_score_set=False), Round(start_ms=1174000.0, end_ms=1185000.0, winner=<PlayerColor.COLOR_BLUE: 2>, game_data={'question': 'ПО КОЛИКО СЛОВА, НА СРПСКОМ ЈЕЗИКУ, ИМАЈУ НАЗИВИ ПРВА ТРИ ХЕМИЈСКА ЕЛЕМЕНТА У ПЕРИОДНОМ СИСТЕМУ?', 'answer': 'ПО СЕДАМ (ВОДОНИК, ХЕЛИЈУМ, ЛИТИЈУМ)'}, start_score=(122, 49), end_score=(132, 49), end_score_set=False), Round(start_ms=1187000.0, end_ms=1205000.0, winner=<PlayerColor.COLOR_BLUE: 2>, game_data={'question': 'КОЈА ДРЖАВА С НАЗИВОМ ОД ПРИДЕВА И ИМЕНИЦЕ ЈЕ ПОДЕЛОМ МОНГОЛСКОГ ЦАРСТВА ЗАУЗЕЛА ДАНАШЊУ РУСИЈУ, КАЗАХСТАН И ОКОЛИНУ?', 'answer': 'ЗЛАТНА ХОРДА'}, start_score=(132, 49), end_score=(132, 44), end_score_set=False), Round(start_ms=1208000.0, end_ms=1223000.0, winner=<PlayerColor.COLOR_BLUE: 2>, game_data={'question': 'КОЈА ЗЕМЉА ЈЕ 17. МАРТА 2026. ГОДИНЕ НАКНАДНО ПРОГЛАШЕНА ЗА ПРВАКА АФРИКЕ У ФУДБАЛУ УМЕСТО СЕНЕГАЛА, ПРВОБИТНОГ ШАМПИОНА?', 'answer': 'МАРОКО'}, start_score=(132, 44), end_score=(142, 44), end_score_set=False)], imreader=PytesseractReader(debug_mode=True))