#!/usr/bin/env python3
"""
Test module for Snake Game - validates core functionality without GUI
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from data_manager import DataManager
from snake_game import SnakeGame, Direction
import tempfile
import shutil

def test_data_manager():
    """Test data manager functionality."""
    print("=" * 50)
    print("Testing DataManager...")
    print("=" * 50)
    
    # Create temporary directory for test data
    test_dir = tempfile.mkdtemp()
    dm = DataManager(data_dir=test_dir)
    
    try:
        # Test user registration
        print("\n1. Testing user registration...")
        success, msg = dm.register_user("testuser", "pass123")
        assert success, f"Registration failed: {msg}"
        print(f"   ✓ User registered: {msg}")
        
        # Test duplicate registration
        print("\n2. Testing duplicate user rejection...")
        success, msg = dm.register_user("testuser", "pass456")
        assert not success, "Should reject duplicate user"
        print(f"   ✓ Duplicate user rejected: {msg}")
        
        # Test login
        print("\n3. Testing user login...")
        success, msg = dm.login_user("testuser", "pass123")
        assert success, f"Login failed: {msg}"
        print(f"   ✓ Login successful: {msg}")
        
        # Test wrong password
        print("\n4. Testing wrong password...")
        success, msg = dm.login_user("testuser", "wrongpass")
        assert not success, "Should reject wrong password"
        print(f"   ✓ Wrong password rejected: {msg}")
        
        # Test score saving
        print("\n5. Testing score saving...")
        is_personal, is_top5 = dm.save_game_score("testuser", 100)
        assert is_personal, "First score should be personal record"
        assert is_top5, "First score should be in top 5"
        print(f"   ✓ Score saved - Personal record: {is_personal}, Top 5: {is_top5}")
        
        # Test personal high score
        print("\n6. Testing personal high score retrieval...")
        score = dm.get_user_personal_score("testuser")
        assert score == 100, f"Expected 100, got {score}"
        print(f"   ✓ Personal high score: {score}")
        
        # Test leaderboard
        print("\n7. Testing leaderboard...")
        top_5 = dm.get_top_5_scores()
        assert len(top_5) == 1, f"Expected 1 score, got {len(top_5)}"
        assert top_5[0]["username"] == "testuser", "Wrong username in leaderboard"
        assert top_5[0]["score"] == 100, "Wrong score in leaderboard"
        print(f"   ✓ Leaderboard correct: {top_5}")
        
        # Test score not improving
        print("\n8. Testing lower score rejection...")
        is_personal, is_top5 = dm.save_game_score("testuser", 50)
        assert not is_personal, "Lower score shouldn't be personal record"
        print(f"   ✓ Lower score handled correctly - Personal: {is_personal}, Top 5: {is_top5}")
        
        print("\n✓ DataManager tests passed!\n")
        
    finally:
        shutil.rmtree(test_dir)


def test_snake_game():
    """Test snake game logic."""
    print("=" * 50)
    print("Testing SnakeGame...")
    print("=" * 50)
    
    # Test game initialization
    print("\n1. Testing game initialization...")
    game = SnakeGame(board_width=20, board_height=20, base_speed=100)
    assert len(game.snake) == 1, "Snake should start with 1 segment"
    assert game.score == 0, "Score should start at 0"
    assert not game.is_game_over(), "Game shouldn't be over at start"
    print(f"   ✓ Game initialized correctly")
    print(f"   - Snake position: {game.snake[0]}")
    print(f"   - Food position: {game.food}")
    
    # Test movement
    print("\n2. Testing snake movement...")
    initial_head = game.snake[0]
    game.move()
    new_head = game.snake[0]
    assert initial_head != new_head, "Snake should move"
    print(f"   ✓ Snake moved from {initial_head} to {new_head}")
    
    # Test direction change
    print("\n3. Testing direction changes...")
    game.set_direction(Direction.UP)
    game.set_direction(Direction.DOWN)  # Should be prevented (opposite)
    assert game.next_direction != Direction.DOWN, "Shouldn't allow 180° turn"
    print(f"   ✓ Direction change validated correctly")
    
    # Test collision with wall
    print("\n4. Testing wall collision...")
    game2 = SnakeGame(board_width=5, board_height=5)
    # Move until collision
    max_moves = 1000
    moves = 0
    while not game2.is_game_over() and moves < max_moves:
        game2.move()
        moves += 1
    assert game2.is_game_over(), "Game should end with wall collision"
    print(f"   ✓ Wall collision detected after {moves} moves")
    
    # Test food and growth
    print("\n5. Testing food consumption and growth...")
    game3 = SnakeGame(board_width=20, board_height=20)
    initial_length = len(game3.snake)
    initial_score = game3.score
    initial_speed = game3.current_speed
    
    # Manually set food to snake head for testing
    game3.food = game3.snake[0]
    game3.move()
    
    new_length = len(game3.snake)
    assert new_length == initial_length + 1, f"Snake should grow (was {initial_length}, now {new_length})"
    assert game3.score > initial_score, "Score should increase"
    assert game3.current_speed < initial_speed, "Speed should increase (lower ms)"
    print(f"   ✓ Growth working correctly")
    print(f"   - Snake length: {initial_length} → {new_length}")
    print(f"   - Score: {initial_score} → {game3.score}")
    print(f"   - Speed: {initial_speed}ms → {game3.current_speed}ms")
    
    print("\n✓ SnakeGame tests passed!\n")


def main():
    """Run all tests."""
    print("\n" + "=" * 50)
    print("SNAKE GAME - TEST SUITE")
    print("=" * 50 + "\n")
    
    try:
        test_data_manager()
        test_snake_game()
        
        print("=" * 50)
        print("✓ ALL TESTS PASSED!")
        print("=" * 50)
        print("\nThe game is ready to run. Execute with:")
        print("  python snake.py")
        print()
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n✗ UNEXPECTED ERROR: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
