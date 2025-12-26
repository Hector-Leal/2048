from typing import List, Tuple

from .block import Block
from .exceptions import GameOver

import random

import os
import sys

os.system("")
os.system('cls' if os.name == 'nt' else 'clear')

class Screen:

    def default_blocks(self, width: int, heigth: int):
        return [[Block(0) for _ in range(width)] for _ in range(heigth)]

    def __init__(self, *, blocks: List[List[Block]] = [], width: int = 4, heigth: int = 4) -> None:
        self.blocks = blocks or self.default_blocks(width, heigth)
        self.width = width
        self.heigth = heigth

    @property
    def free_blocks(self) -> List[Tuple[int, int]]:
        indices = []
        for i in range(self.heigth):
            for j in range(self.width):
                if self.blocks[i][j].value != 0:
                    continue
                indices.append((i, j))
        return indices

    def add_blocks(self) -> None:
        if not self.free_blocks:
            raise GameOver("")
        x, y = self.random_block()
        self.blocks[x][y].update_value(random.choices([2,4], weights=[7, 3])[0])

    def show_screen(self, add: bool = False):
        if add:
            self.add_blocks()
        sys.stdout.write("\033[H")
        sys.stdout.flush()
        print(self)

    def random_block(self) -> Tuple[int, int]:
        return random.choice(self.free_blocks)

    def move_block(self, despues: Block, antes: Block) -> None:
        if despues == antes:
            return
        elif despues.value == antes.value:
            despues.update_value(despues.value * 2)
            antes.update_value(0)
        elif despues.value == 0 and antes.value != 0:
            despues.update_value(antes.value)
            antes.update_value(0)

    def next_block(self, isInverse: bool = False, isVertical: bool = True) -> int:
        direction = self.heigth if isVertical else self.width
        def get_block(j: int, h: int) -> Block:
            return self.blocks[j][h] if isVertical else self.blocks[h][j]

        def get_range(start: int):
            return range(start,direction) if not isInverse else range(start, -1, -1)

        def get_next_block(start: int, index):
            block1 = get_block(start, index)
            for i in get_range(start):
                if (op := i + (1 if not isInverse else -1)) == (direction if not isInverse else -1):
                    return i
                if (block2 := get_block(op, index)).value == 0:
                    continue
                return op if block2.value == block1.value else i
        
        for j in range(direction):
            for n in range(direction - 2 if not isInverse else 1, -1 if not isInverse else direction, -1 if not isInverse else 1):
                if(block1 := get_block(n, j)).value == 0:
                    continue
                self.move_block(get_block(get_next_block(n, j),j), block1)

    def press_s(self):
        self.next_block()

    def press_d(self):
        self.next_block(isVertical=False)
    
    def press_a(self):
        self.next_block(isInverse=True, isVertical=False)

    def press_w(self):
        self.next_block(isInverse=True)

    def __str__(self):
        result = ""
        for row in self.blocks:
            result += ("┌──────┐" * self.width) + "\n"
            for block in row:
                result += f"│{str(block.value if block.value != 0 else " ").center(6)}│"
            result += "\n" + ("└──────┘" * self.width) + "\n"
        return result