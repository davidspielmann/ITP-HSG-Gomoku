import ui

def main():
    pass

def menu():
    pass

def save_scoreboard(scoreboard):
    pass

def load_scoreboard():
    pass

def is_grid_full(grid):
    pass

def is_game_won(grid):
    cols, rows = len(grid), len(grid[0])
    directions = [
        (1,0),  # horizontal
        (0,1),  # vertical
        (1,1),  # diagonal down-right
        (1,-1)  # diagonal up-right
    ]
    # check for winner
    pass

def play_turn(grid, player_name, is_player_a, can_remove):
    pass

def play_standard_size_game():
    return None

def play_game():
    return None

def play_game_with_remove():
    return None

if __name__ == '__main__':
    main()