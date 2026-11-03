from cv2.typing import MatLike
from ..geometry import BoxPos
from ..ocr.reader import ImageReader
from dataclasses import dataclass, field
from .base import BaseGame
from typing import Any
import cv2 as cv

def match_img_with_template(img: MatLike, template: MatLike) -> bool:
    match = cv.matchTemplate(img, template, cv.TM_CCOEFF_NORMED)
    _, max_val, _, _ = cv.minMaxLoc(match)
    return max_val < 0.99

def _load_game_assets() -> tuple[MatLike, MatLike, MatLike, MatLike, MatLike]:
    img = cv.imread("assets/???.png")
    assert img is not None, "Failed to load question mark template"

    letter_a_img = cv.imread("assets/letter_a.png")
    assert letter_a_img is not None, "Failed to load question mark template"

    letter_b_img = cv.imread("assets/letter_b.png")
    assert letter_b_img is not None, "Failed to load question mark template"

    letter_c_img = cv.imread("assets/letter_c.png")
    assert letter_c_img is not None, "Failed to load question mark template"

    letter_d_img = cv.imread("assets/letter_d.png")
    assert letter_d_img is not None, "Failed to load question mark template"

    return (img, letter_a_img, letter_b_img, letter_c_img, letter_d_img)

_ASOCIJACIJE_ASSETS = _load_game_assets()
_ASSET_QUESTION_MARK = _ASOCIJACIJE_ASSETS[0]
_ASSET_LETTER_A = _ASOCIJACIJE_ASSETS[1]
_ASSET_LETTER_B = _ASOCIJACIJE_ASSETS[2]
_ASSET_LETTER_C = _ASOCIJACIJE_ASSETS[3]
_ASSET_LETTER_D = _ASOCIJACIJE_ASSETS[4]

@dataclass
class WordBox:
    box: BoxPos
    label: str
    word: str | None = None

@dataclass
class Column:
    clues: list[WordBox]
    wordbox: WordBox
    template_box: BoxPos
    template_asset: MatLike

@dataclass
class Answer:
    columns: list[Column]
    wordbox: WordBox
    template_box: BoxPos
    template_asset: MatLike

@dataclass(kw_only=True)
class GameAsocijacije(BaseGame):
    imreader: ImageReader
    answer: Answer = field(default_factory=lambda: Answer(
        wordbox=WordBox(box=BoxPos(min_x=280, max_x=574, min_y=230, max_y=252), label="???"),
        template_box=BoxPos(min_x=410, max_x=443, min_y=230, max_y=251),
        template_asset=_ASSET_QUESTION_MARK,
        columns=[
            Column(
                wordbox=WordBox(box=BoxPos(min_x=245, max_x=418, min_y=194, max_y=216), label="А"),
                template_box=BoxPos(min_x=323, max_x=341, min_y=195, max_y=215),
                template_asset=_ASSET_LETTER_A,
                clues=[
                    WordBox(box=BoxPos(min_x=104, max_x=280, min_y=47, max_y=72), label="А1"),
                    WordBox(box=BoxPos(min_x=138, max_x=314, min_y=83, max_y=108), label="А2"),
                    WordBox(box=BoxPos(min_x=174, max_x=350, min_y=120, max_y=144), label="А3"),
                    WordBox(box=BoxPos(min_x=208, max_x=384, min_y=156, max_y=180), label="А4"),
                ],
            ),
            Column(
                wordbox=WordBox(box=BoxPos(min_x=435, max_x=610, min_y=194, max_y=216), label="Б"),
                template_box=BoxPos(min_x=513, max_x=531, min_y=195, max_y=213),
                template_asset=_ASSET_LETTER_B,
                clues=[
                    WordBox(box=BoxPos(min_x=574, max_x=750, min_y=47, max_y=72), label="Б1"),
                    WordBox(box=BoxPos(min_x=540, max_x=716, min_y=83, max_y=108), label="Б2"),
                    WordBox(box=BoxPos(min_x=504, max_x=680, min_y=120, max_y=144), label="Б3"),
                    WordBox(box=BoxPos(min_x=470, max_x=646, min_y=156, max_y=180), label="Б4"),
                ],
            ),
            Column(
                wordbox=WordBox(box=BoxPos(min_x=244, max_x=418, min_y=266, max_y=288), label="В"),
                template_box=BoxPos(min_x=323, max_x=340, min_y=267, max_y=286),
                template_asset=_ASSET_LETTER_C,
                clues=[
                    WordBox(box=BoxPos(min_x=104, max_x=280, min_y=409, max_y=434), label="В1"),
                    WordBox(box=BoxPos(min_x=138, max_x=314, min_y=373, max_y=398), label="В2"),
                    WordBox(box=BoxPos(min_x=174, max_x=350, min_y=337, max_y=361), label="В3"),
                    WordBox(box=BoxPos(min_x=208, max_x=384, min_y=301, max_y=325), label="В4"),
                ],
            ),
            Column(
                wordbox=WordBox(box=BoxPos(min_x=435, max_x=610, min_y=266, max_y=288), label="Г"),
                template_box=BoxPos(min_x=515, max_x=529, min_y=267, max_y=286),
                template_asset=_ASSET_LETTER_D,
                clues=[
                    WordBox(box=BoxPos(min_x=574, max_x=750, min_y=409, max_y=434), label="Г1"),
                    WordBox(box=BoxPos(min_x=540, max_x=716, min_y=373, max_y=398), label="Г2"),
                    WordBox(box=BoxPos(min_x=504, max_x=680, min_y=337, max_y=361), label="Г3"),
                    WordBox(box=BoxPos(min_x=470, max_x=646, min_y=301, max_y=325), label="Г4"),
                ],
            ),
        ],
    ))
    blue_score_box = BoxPos(min_x=327, max_x=411, min_y=46, max_y=81)
    red_score_box = BoxPos(min_x=443, max_x=528, min_y=46, max_y=81)
    question_mark_template: MatLike | None = None
    name = "Asocijacije"

    def _display_frames(self, img: MatLike):
        for col_id, col in enumerate(self.answer.columns):
            cv.imshow(f"col_{col_id}", col.wordbox.box.crop(img))
            for id, clue in enumerate(col.clues):
                cv.imshow(f"col_{col_id}clue_{id}", clue.box.crop(img))

    def detect_text_in_answer_box(self, img: MatLike) -> bool:
        mark, asset = self.answer.template_box.crop(img), self.answer.template_asset

        if not match_img_with_template(asset, mark): return False

        for col in self.answer.columns:
            mark = col.template_box.crop(img)
            asset = col.template_asset
            if not match_img_with_template(mark, asset): return False

        return True

    def detect_board(self, img: MatLike) -> bool:
        return True

    def score_boxes(self):
        return self.blue_score_box, self.red_score_box

    def is_round_end_frame(self, img: MatLike) -> bool:
        return self.detect_text_in_answer_box(img)

    def _read_clue(self, clue: WordBox, img: MatLike):
        clue.word = self.imreader.read_line(clue.box.crop(img))

    def _read_column(self, col: Column, img: MatLike):
        cropped = col.wordbox.box.crop(img)
        col.wordbox.word = self.imreader.read_line(cropped)
        for clue in col.clues: 
            self._read_clue(clue, img)

    def read_from_frame(self, img: MatLike):
        cropped = self.answer.wordbox.box.crop(img)
        self.answer.wordbox.word = self.imreader.read_line(cropped)
        for col in self.answer.columns: 
            self._read_column(col, img)

    def serialize(self) -> dict[str, Any]:
        return {
            "answer": self.answer.wordbox.word,
            "columns": [
                {
                    "label": col.wordbox.label,
                    "column_value": col.wordbox.word,
                    "clues": [
                        {"word": clue.word, "label": clue.label}
                        for clue in col.clues
                    ],
                }
                for col in self.answer.columns
            ],
        }