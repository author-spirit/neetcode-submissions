class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        # pattern: DFS, 4D directions
        # Invariant: every cell that is painted had source colour is connected to the start.
        # state: seen set, directions, source
        # violation: cell is already seen, cell color not belongs to source, cell is out-of-bound
        # time: O(RxC); space= O(RxC)

        seen = set()
        source = image[sr][sc]

        def fill(x,y):
            if (x,y) in seen:
                return
            
            seen.add((x,y))
            print(x,y, image[x][y], source)
            if image[x][y] != source:
                return

            image[x][y] = color

            direction = ((0,-1), (0,1), (-1,0), (1,0))
            for dir in direction:
                m, n = x + dir[0], y + dir[1]
                if m >= 0 and m < len(image) and n >=0 and n < len(image[0]):
                    fill(m,n)
        
        fill(sr, sc)
        
        return image
        