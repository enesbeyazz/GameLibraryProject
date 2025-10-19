class GameLibrary:  
    games_count = 5  

library_a = GameLibrary()  
library_b = GameLibrary()  

print(library_a.games_count)  
print(library_b.games_count)  

GameLibrary.games_count = 10  
print(library_a.games_count)  
print(library_b.games_count)  

library_a.name = "Adventure Pack"  
print(library_a.name)  


class Game:
    def __init__(self, title: str, genre: str):
        self.title = title
        self.genre = genre

class Developer:
    def __init__(self, name: str):
        self.name = name

class Storage:
    def __init__(self, capacity: int):
        self.capacity = capacity  

class GameLibrary:
    def __init__(self, name: str, storage: Storage, games: list[Game]):
        self.name = name                   
        self.storage = storage             
        self.games = games                  
        self._developer = None              

    def assign_developer(self, developer: Developer):
        self._developer = developer         

    def remove_developer(self):
        self._developer = None              

    def add_game(self, new_game: Game):
        self.games.append(new_game)        

    def __repr__(self):
        return f"GameLibrary({self.name}, {len(self.games)} oyun, {self.storage.capacity}GB)"


class ComposedGameLibrary:
    def __init__(self, name: str):
        self.name = name
        self.storage = Storage(500)             
        self.games = [Game("Tetris", "Arcade")]  

class Technician:
    def upgrade_storage(self, library: GameLibrary):
        library.storage = Storage(1000)         
if __name__ == "__main__":
    s = Storage(500)
    g1 = Game("Tetris", "Arcade")
    lib = GameLibrary("FunZone", s, [g1])
    dev = Developer("IndieDev")
    lib.assign_developer(dev)
    print(lib)
    tech = Technician()
    tech.upgrade_storage(lib)
    print(lib.storage.capacity)