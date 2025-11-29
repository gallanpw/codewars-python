def rps(p1, p2):
    rules = {
        'rock': 'scissors',
        'scissors': 'paper',
        'paper': 'rock'
    }
    
    if p1 == p2:
        return 'Draw!'
    elif rules[p1] == p2:
        return 'Player 1 won!'
    else:
        return 'Player 2 won!'

# Example usage:
print(rps("rock", "scissors")) # Output: Player 1 won!
print(rps("scissors", "rock")) # Output: Player 2 won!
print(rps("rock", "rock"))   # Output: Draw!