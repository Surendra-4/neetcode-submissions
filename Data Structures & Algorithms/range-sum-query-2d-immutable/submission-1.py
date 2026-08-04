class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.result = [[0] * (len(matrix[0]) + 1) for _ in range(len(matrix) + 1)]
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if i == 0 or j == 0:
                    self.result[i][j] = 0
                self.result[i][j] = matrix[i][j] + self.result[i][j-1] + self.result[i-1][j] - self.result[i-1][j-1]

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        return self.result[row2][col2] - self.result[row2][col1-1] - self.result[row1-1][col2] + self.result[row1-1][col1-1]