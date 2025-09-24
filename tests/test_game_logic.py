import unittest
import sys
import os

# Add the project root to the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from game_prototype.game_logic import Game
from game_prototype.data_models import Player, Card

class TestGameLogic(unittest.TestCase):

    def setUp(self):
        """Set up a fresh game for each test."""
        self.players_data = [Player(id="p1", name="Alice"), Player(id="p2", name="Bob")]
        self.card_data = [
            Card(id="c1", name="Test Card 1", type="test", element="wood", cost=1, effects=[{"type": "HEAL", "amount": 5}]),
            Card(id="c2", name="Test Card 2", type="test", element="fire", cost=1, effects=[]),
            Card(id="c3", name="Test Card 3", type="test", element="water", cost=1, effects=[]),
            Card(id="c4", name="Test Card 4", type="test", element="earth", cost=1, effects=[]),
            Card(id="c5", name="Test Card 5", type="test", element="metal", cost=1, effects=[]),
            Card(id="c6", name="Test Card 6", type="test", element="wood", cost=1, effects=[]),
        ]
        self.game = Game(players=self.players_data, all_cards=self.card_data)

    def test_game_creation(self):
        """Test that a new Game object is created with correct initial state."""
        self.assertIsNotNone(self.game)
        self.assertEqual(len(self.game.state.players), 2)
        self.assertEqual(self.game.state.current_player_id, "p1")
        self.assertEqual(len(self.game.state.players["p1"].hand), 5)
        self.assertEqual(len(self.game.state.deck), 1) # 6 cards total, 5 dealt

    def test_study_action(self):
        """Test the 'study' action."""
        player1 = self.game.state.players["p1"]
        player1.qi = 10
        initial_hand_size = len(player1.hand)
        initial_deck_size = len(self.game.state.deck)

        self.game.process_player_action("p1", {"action": "study"})

        self.assertEqual(player1.qi, 8) # 10 - 2
        self.assertEqual(len(player1.hand), initial_hand_size + 1)
        self.assertEqual(len(self.game.state.deck), initial_deck_size - 1)

    def test_move_action(self):
        """Test the 'move' action."""
        player1 = self.game.state.players["p1"]
        player1.qi = 10
        initial_position = player1.position

        self.game.process_player_action("p1", {"action": "move", "position": 3})

        self.assertEqual(player1.qi, 9) # 10 - 1
        self.assertEqual(player1.position, 3)
        self.assertNotEqual(player1.position, initial_position)

    def test_play_card_with_effect(self):
        """Test playing a card with a simple effect like HEAL."""
        player1 = self.game.state.players["p1"]
        player1.health = 10

        # Give player1 the card with the HEAL effect
        heal_card = self.card_data[0]
        player1.hand.append(heal_card)

        self.game.process_player_action("p1", {"action": "play_card", "card_id": "c1"})

        self.assertEqual(player1.health, 15) # 10 + 5
        self.assertNotIn(heal_card, player1.hand)
        self.assertIn(heal_card.id, self.game.state.discard_pile)

    def test_end_turn(self):
        """Test that ending a turn passes control to the next player."""
        self.assertEqual(self.game.state.current_player_id, "p1")
        self.game.process_player_action("p1", {"action": "end_turn"})
        self.assertEqual(self.game.state.current_player_id, "p2")

if __name__ == '__main__':
    unittest.main()
