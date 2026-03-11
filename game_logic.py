import random
from file_manager import ScoreManager
class MemoryGame:
    def __init__(self) -> None:
        self.size = 4
        self.num_moves = 0
        self.tiles = []
        self.flipped_tiles = []
        self.correct_tiles = []
        self.score_manager = ScoreManager()
        self.generate_tiles()
        
    def generate_tiles(self) -> None: # This method generates a list of 16 numbers from 1 to 8 repeated twice and shuffles them.
        '''Generates tiles for the game'''

        pairs = self.size*self.size//2
        temp = [x for x in range(1,pairs+1)]*2
        random.shuffle(temp)
        for i in range(self.size):
            self.tiles.append([temp[x] for x in range(0,self.size)])
            temp = temp[4:len(temp)]

    def flip_tile(self,row,col) -> None:
        '''Flips the tile at the given row and column'''

        if len(self.flipped_tiles)<2 and (row,col) not in self.flipped_tiles and (row,col) not in self.correct_tiles:
            self.flipped_tiles.append((row,col))

    def check_match(self) -> None: # This method compares the numbers asscoiated with the flipped tiles and if they are same then it adds them to the correct tiles list.
        '''Checks if the flipped tiles are a match'''

        try:
            self.num_moves += 1
            tileA = self.flipped_tiles[0]
            tileB = self.flipped_tiles[1]
            if self.tiles[tileA[0]][tileA[1]] != self.tiles[tileB[0]][tileB[1]]:
                self.flipped_tiles = []

            else:
                self.correct_tiles.append(tileA)
                self.correct_tiles.append(tileB)
                self.flipped_tiles = []
        except IndexError:
            pass
        
    def game_over(self) -> bool:
        '''Checks if the game is over'''

        return len(self.correct_tiles) == self.size*self.size
    
    def best_games(self) -> tuple:
        '''Returns the best games'''

        score = self.score_manager.get_score()
        least_time = []
        least_moves = []
        for i in score:
            date,moves,time = i
            least_time.append(float(time))
            least_moves.append(int(moves))
        return (sorted(least_time)[0], sorted(least_moves)[0])