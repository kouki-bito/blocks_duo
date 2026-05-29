from __future__ import annotations
import asyncio
import websockets
from client.blocks_duo.ss_tarou.game_state import game_state
from game.blocks_duo.Player import Player
from game.blocks_duo.Board import Board
import random

class PlayerClient:
    def __init__(self, player_number: int, socket: websockets.WebSocketClientProtocol, loop: asyncio.AbstractEventLoop):
        self._loop = loop
        self._socket = socket
        self._player_number = player_number
        self._enemy_number = 2 if player_number == 1 else 1
        self.p1Actions = ['U034']
        self.p2Actions = ['A0AA']
        self.board = Board()
        self.player = Player(self._player_number,"kbito","player",socket)
        self.enemy = Player(self.enemy,"player","kbito",socket)
        self.state = game_state(self.player,self.board)
        self.p1turn = 0
        self.p2turn = 0

    @property
    def player_number(self) -> int:
        return self._player_number

    async def close(self):
        await self._socket.close()

    async def play(self):
        exit(1)
        while True:
            board = await self._socket.recv()
            action = self.create_action(board)
            await self._socket.send(action)
            if action == 'X000':
                raise SystemExit

    def create_action(self, board_str: str) -> str:
        if self.player_number == 1:
            if self.p1turn < len(self.p1Actions):
                request = self.p1Actions[self.p1turn]
                self.p1turn += 1
                return request
            
            
            self.state.player = self.player
            legal = self.state.legal_move()
        else:
            if self.p2turn < len(self.p2Actions):
                request = self.p2Actions[self.p2turn]
                self.p2turn += 1
                return request
            
            self.state.player = self.enemy
            legal = self.state.legal_move()
        if len(legal) == 0:
            return "X000"

        block, position = random.choice(legal)

        self.board.try_place_block(self.state.player,block,position)
        row_ids = [
            "1", "2", "3", "4", "5", "6", "7", "8",
            "9", "A", "B", "C", "D", "E"
        ]
        
        request = "".join([
            block.block_type.name,
            str(block.rotation),
            row_ids[position.x],
            row_ids[position.y]
        ])
        
        return request
    @staticmethod
    async def create(url: str, loop: asyncio.AbstractEventLoop) -> PlayerClient:
        socket = await websockets.connect(url)
        print('PlayerClient: connected')
        player_number = await socket.recv()
        print(f'player_number: {player_number}')
        return PlayerClient(int(player_number), socket, loop)
