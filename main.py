from Controller import Controller
from Agents import *
import asyncio

if __name__ == "__main__":
    app = Controller(player_w=None, player_b=MinimaxBot(4))
   
    asyncio.run(app.run())