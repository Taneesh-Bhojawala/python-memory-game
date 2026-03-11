import csv
from datetime import datetime
class ScoreManager:
    def __init__(self, file_name = "scores.csv") -> None:
        self.file_name = file_name
        
    def save_score(self, name,moves, time_taken) -> None:
        '''Saves the score to a file'''

        with open(self.file_name, mode="a",newline='') as file:
            write = csv.writer(file)
            write.writerow([name,moves,time_taken])
    def get_score(self) -> list:
        '''Returns the scores from the file'''

        scores = []
        try:
            with open(self.file_name,mode="r") as file:
                read = csv.reader(file)
                scores = list(read)
        except FileNotFoundError:
            pass
        return scores