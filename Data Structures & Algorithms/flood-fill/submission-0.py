class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        m = len(image)
        n = len(image[0])
        start_pixel_color = image[sr][sc]
        def solve(current_row, current_column):
            if current_row >= m or current_column >= n or current_row < 0 or current_column < 0 or image[current_row][current_column] == color:
                return
            
            if image[current_row][current_column] != start_pixel_color:
                return
            
            image[current_row][current_column] = color
            solve(current_row-1, current_column)
            solve(current_row, current_column-1)
            solve(current_row+1,current_column)
            solve(current_row,current_column+1)
        solve(sr,sc)
        return image