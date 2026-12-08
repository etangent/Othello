from Controller import Controller
from Agents import *
import asyncio
import pygame

app = Controller(player_w=None, player_b=MinimaxBot(4))

asyncio.run(app.run())