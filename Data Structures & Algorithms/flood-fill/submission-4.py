class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        # pattern: DFS, 4D directions
        # Invariant: every cell that is painted had source colour is connected to the start.
        # state: seen set, directions, source
        # violation: cell is already seen, cell color not belongs to source, cell is out-of-bound
        # time: O(RxC); space= O(RxC)

        seen = set()
        source = image[sr][sc]
        DIRS = ((0,-1), (0,1), (-1,0), (1,0))
        ROW = len(image)
        COL = len(image[0])

        def fill(r,c):
            if not ((r>=0 and r < ROW and (c >=0 and c < COL))):
                return

            if (r,c) in seen or image[r][c] != source:
                return
            
            seen.add((r,c))
            image[r][c] = color

            for dir in DIRS:
                nr, nc = r + dir[0], c + dir[1]
                fill(nr, nc)
        
        fill(sr, sc)
        
        return image
        