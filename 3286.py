# Find a Safe Walk Through a Grid

"""
heapq — for the min-heap (priority queue)
1. What it does: heapq lets you efficiently always grab the smallest item from a collection, 
even as you keep adding new items to it.

2. Why we need it here: In Dijkstra's algorithm, at every step we need to ask: 
"out of all the cells I could explore next, which one has the least damage so far?"

3. You could do this by keeping a plain list and scanning through it every time to find the minimum 
— but that's slow. heapq keeps things automatically sorted (as a data structure called a binary heap)
so finding/removing the minimum is fast.

4. A simple mental model: it's just a list that always lets you cheaply pop off the smallest element.

5. One subtlety in our code: we push tuples like (damage_so_far, row, col). 
Python heaps compare tuples element by element — so it compares by damage_so_far first, 
which is exactly the behavior we want (cheapest cost pops first). 
If two tuples had the same first value, it would compare row next, etc.
"""

import heapq

"""
typing — for type hints
1. What it does: typing is a module that lets you write down what type of data a variable, 
argument, or return value is expected to be — purely for readability and tooling. 
It does not affect how the code runs.

from typing import List
def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
"""

from typing import List

class Solution:
    def findSafeWalk(self, grid: List[List[int]], health: int) -> bool:
        rows = len(grid)
        cols = len(grid[0])

        min_damage = []                          # start with an empty list
        for row in range(rows):                  # for each row we need...
            new_row = []                         # make an empty row
            for col in range(cols):              # for each column in that row...
                new_row.append(None)             # add a None
            min_damage.append(new_row)           # add the finished row to our grid

        # The 4 directions we can move: right, down, up, left
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]

        min_heap = []
        starting_damage = grid[0][0]
        heapq.heappush(min_heap, (starting_damage, 0, 0))

        while mean_heap:
            damage_so_far, row, col = heapq.heappop(min_heap)

            if min_damage[row][col] is not None:
                continue

            min_damage[row][col] = damage_so_far

            for d_row, d_col in directions:
                new_row = row + d_row
                new_col = col + d_col

                if new_row < 0 or new_row >= rows:
                    continue

                if new_col < 0 or new_col >= cols:
                    continue

                if min_damage[new_row][new_col] is not None:
                    continue

                new_damage = damage_so_far + grid[new_row][new_col]
                heapq.heappush(min_heap, (new_damage, new_row, new_col))
        
        damage_at_end = min_damage[rows - 1][cols - 1]
        return health - damage_at_end >= 1


