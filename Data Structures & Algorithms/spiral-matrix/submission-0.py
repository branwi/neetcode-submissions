class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix:
            return []
        if len(matrix) <= 1 or len(matrix[0]) <= 1:
            if len(matrix) == 1:
                return matrix[0]
            elif len(matrix[0]) == 1:
                output = []
                for m in matrix:
                    output.append(m[0])
                return output
            else:
                return []
        
        res = matrix[0]
        for i in range(1, len(matrix) - 1):
            res.append(matrix[i][-1])
        res += matrix[-1][::-1]

        for i in range(len(matrix) - 2, 0, -1):
            res.append(matrix[i][0])

        return res + self.spiralOrder([row[1:-1] for row in matrix[1:-1]])