import random

class Player:
    def __init__(self,name):
        #Class to store Player related statistics and other information
        self.name = name
        self.dice_roll_history = []
        self.position_history = []
        
    def __str__(self):
        return f"Player Name: {self.name}\n >Dice Roll History: {self.dice_roll_history}\n >Position History: {self.position_history}"

class Game:
    def __init__(self,total_players,grid_size):
        self.total_players = total_players
        self.players = [Player(i+1) for i in range(self.total_players)]
        self.current_turn = 0
        self.winner = None
        self.grid_size = grid_size
        
    def _roll_dice(self):
        dice_value = random.randint(1,6)
        return dice_value
        
    def _update_player_dice_history(self,player_turn,dice_value):
        player_data = self.players[player_turn]
        player_data.dice_roll_history.append(dice_value)
        
    def _update_player_position_history(self,player_turn,dice_value):
        player_data = self.players[player_turn]
        
        if player_data.position_history:
            new_position = player_data.position_history[-1] + dice_value
        else:
            new_position = dice_value
        
        if new_position <= self.grid_size*self.grid_size: #If valid moving to new position
            player_data.position_history.append(new_position)
            if new_position == self.grid_size*self.grid_size: #If new position is equal to last cell the player won.
                self.winner = self.players[player_turn].name
        else: #If invalid just add the old position as player should not move
            player_data.position_history.append(player_data.position_history[-1])
    
    def simulate_game(self):
        while(not self.winner):
            player_turn = self.current_turn
            dice_value = self._roll_dice()
    
            self._update_player_dice_history(player_turn,dice_value)
            self._update_player_position_history(player_turn,dice_value)
            
            self.current_turn = (self.current_turn + 1)%(self.total_players) #To get the next turn in cylical manner
        
    def __str__(self):
        for i in self.players:
            print(i)
        return f"Total Players: {self.total_players}\nWinner: {self.winner}"
    



def main():
    TOTAL_PLAYERS = 4 #For Variable Players we can change the value accordingly
    grid_size = int(input("Enter the grid size for the snake and ladder: "))
    
    if grid_size <= 0:
        print("Invalid Grid Size! Input should be atleast 1")
    
    #For 4 players can be extend to multiple players
    game = Game(TOTAL_PLAYERS,grid_size)
    
    game.simulate_game()
    print(game)

if __name__ == '__main__':
    main()
    