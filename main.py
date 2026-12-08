from Controller import Controller
from Agents import *

if __name__ == "__main__":
    app = Controller(player_w=None, player_b=MinimaxBot(4))
   
    app.run()