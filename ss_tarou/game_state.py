
from game.blocks_duo.Board import Board
from game.blocks_duo.Player import Player
from game.blocks_duo.Player import Block
from game.blocks_duo.BlockType import BlockType
from game.blocks_duo.Player import BlockRotation
from game.blocks_duo.Player import BlockRotation
from game.blocks_duo.Player import Position
    
import numpy as np

class game_state():
    def __init__(self,player:Player,board:Board):
        self.player = player
        self.board=board


    def legal_move(self) -> list[tuple[Block,Position]]:
        vaild_block = list()
        conner = self.find_conner()
        for y, x in conner:
            for block_type in BlockType:
                position = Position(x,y)
                for rotation in BlockRotation:
                    block = Block(block_type,rotation)
                    if self.player.can_use_block(block):
                        padded_block = self.board.PaddedBlock(self.board,block,position)
                        if self.board.can_place(self.player,padded_block):
                            vaild_block.append((block,position))
        return vaild_block



    def find_conner(self) -> list[tuple[int, int]]:
        my_mask= my_mask = np.zeros(self.__board.shape, dtype=np.int64)
        my_mask[self.__board == self.player.player_number] = 1
        now_board = self.board.now_board()
        valid_conner=list()
        windows= self.get_window()
        action_block = set()
        for i in range(13):
            for m in range(13):
                tmp = windows[i][m]
                if tmp[0][0] == 0 and tmp[1][1]==1:
                    action_block.add((i,m))
                if tmp[0][1] == 1 and tmp[1][0] == 0:
                    action_block.add((i+1,m))
                if tmp[1][0] == 1 and tmp[0][1] == 0:
                    action_block.add((i,m+1))
                if tmp[1][1] == 0 and tmp[0][0] == 1:
                    action_block.add((i,m))
        for y,x in action_block:
            if now_board[y][x] == 0:
                valid_conner.append((y,x))
        return valid_conner
    def find_block_conner(self,block:Block)-> list[tuple[int,int]]:
        
    def get_windows(self):
        now_board=self.board.now_board()
        x=self.board.shape_x
        y=self.board.shape_y
        window=np.zeros((x,y,2,2),dtype=np.int64)
        for i in range(y-1):
            for m in range(x-1):
                tmp=now_board[i:i+2,m:m+2]
                window[i][m]=tmp
        return window