from blocks_duo.Board import Board
from blocks_duo.Player import Player, Block, Position, BlockRotation
from blocks_duo.BlockType import BlockType
    
import numpy as np

class game_state():
    def __init__(self,player:Player,board:Board):
        self.player = player
        self.board=board
        self.block_ditionaly = self.find_block_conner()


    def legal_move(self) -> list[tuple[Block, Position]]:
        vaild_block = list()
        conner = self.find_conner()
        
        for cy, cx in conner:
            for block_type in self.player.usable_blocks():
                for rotation in BlockRotation:
                    for dx, dy in self.block_ditionaly[(block_type, rotation)]:
                        y, x = cy - dy, cx - dx
                        block = Block(block_type, rotation)
                        pos = Position(x, y)
                        
                        if x < 0 or x + block.shape_x > self.board.shape_x:
                            continue
                        if y < 0 or y + block.shape_y > self.board.shape_y:
                            continue
                            
                        pad_block = Board.PaddedBlock(self.board, block, pos)
                        if self.board.can_place(self.player, padded_block=pad_block):
                            vaild_block.append((block, pos))

        return vaild_block


    def find_conner(self) -> list[tuple[int, int]]:
        my_mask= my_mask = np.zeros([self.board.shape_x,self.board.shape_y], dtype=np.int64)
        now_board = self.board.now_board()
        print(f"{now_board=}")
        my_mask[now_board == self.player.player_number] = 1
        print(f"{my_mask=}")
        valid_conner=list()
        windows= self.get_windows(my_mask)
        # print(f"{windows=}")
        action_block = set()
        for i in range(13):
            for m in range(13):
                tmp = windows[i][m]
                # print(f"{tmp=}")
                if tmp[0][0] == 0 and tmp[1][1]==1:
                    action_block.add((i,m))
                if tmp[0][1] == 1 and tmp[1][0] == 0:
                    action_block.add((i+1,m))
                if tmp[1][0] == 1 and tmp[0][1] == 0:
                    action_block.add((i,m+1))
                if tmp[1][1] == 0 and tmp[0][0] == 1:
                    action_block.add((i + 1, m + 1))
        for y,x in action_block:
            if now_board[y][x] == 0:
                valid_conner.append((y,x))

        return valid_conner

    def find_block_conner(self)-> dict[Block:list[tuple[int,int]]]:
        dictionary = dict()
        for block_type in BlockType:
            for rotation in BlockRotation:
                block = Block(block_type,rotation)
                block_map = np.pad(block.block_map, (1,)).copy()
                corner_windows = np.lib.stride_tricks.sliding_window_view(block_map, [2, 2], writeable=True)
                corner_lt = np.array([[0, 0], [0, 1]])
                corner_rt = np.array([[0, 0], [1, 0]])
                corner_lb = np.array([[0, 1], [0, 0]])
                corner_rb = np.array([[1, 0], [0, 0]])
                for corner_windows_row in corner_windows:
                    for corner_window in corner_windows_row:
                        if np.all(corner_window == corner_lt):
                            corner_window[0, 0] = 2
                        elif np.all(corner_window == corner_rt):
                            corner_window[0, 1] = 2
                        elif np.all(corner_window == corner_lb):
                            corner_window[1, 0] = 2
                        elif np.all(corner_window == corner_rb):
                            corner_window[1, 1] = 2
                y_index,x_index= np.where(block_map==2)
                tmp = []
                for y, x in zip(y_index,x_index):
                    actual_position = (x - 1, y - 1)
                    if actual_position not in tmp:
                        tmp.append(actual_position)
                dictionary.update({(block_type,rotation):tmp})
        return dictionary
                    


    def get_windows(self,matrix: np.ndarray):
        x = self.board.shape_x
        y = self.board.shape_y
        window=np.zeros((y,x,2,2),dtype=np.int64)

        for i in range(y-1):
            for m in range(x-1):
                tmp = matrix[i : i + 2, m : m + 2]
                window[i][m] = tmp
        return window


if __name__ == "__main__":
    pass