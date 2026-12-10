class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)

        # Transposing the main matrix i.e Swapping i,j with j,i twns
        for i in range(n):
            for j in range(i+1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]


        # Reflection 
        for i in range(n):
            for j in range(n // 2):
                matrix[i][j], matrix[i][n - j - 1] = matrix[i][n - j - 1], matrix[i][j]
            

    # Time Complexity : O(n**2) Using 2 Loops
    # Space Complexity : O(1) Since we weren't ask to store anything and make changes without returning