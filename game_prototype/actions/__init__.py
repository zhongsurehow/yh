# Makes the 'actions' directory a Python package
from .base import Action
from .play_card import PlayCardAction
from .meditate import MeditateAction
from .study import StudyAction
from .move import MoveAction
from .end_turn import EndTurnAction

ACTION_CLASSES = {
    "play_card": PlayCardAction,
    "meditate": MeditateAction,
    "study": StudyAction,
    "move": MoveAction,
    "end_turn": EndTurnAction,
}
