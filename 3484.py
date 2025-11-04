class Spreadsheet:

    def __init__(self, rows: int):
        self.sheet = [[0] * 26 for _ in range(rows + 1)]
        

    def setCell(self, cell: str, value: int) -> None:
        row = int(cell[1:])
        col = ord(cell[0]) - ord('A')

        self.sheet[row][col] = value
        

    def resetCell(self, cell: str) -> None:
        row = int(cell[1:])
        col = ord(cell[0]) - ord('A')

        self.sheet[row][col] = 0
        

    def getValue(self, formula: str) -> int:
        formula = formula[1:]
        X, Y = formula.split('+')
        valX, valY = 0, 0
        
        if X[0] in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            rowX = int(X[1:])
            colX = ord(X[0]) - ord('A')
            valX = self.sheet[rowX][colX]
        else:
            valX = int(X)
        
        if Y[0] in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            rowY = int(Y[1:])
            colY = ord(Y[0]) - ord('A')
            valY = self.sheet[rowY][colY]
        else:
            valY = int(Y)

        return valX + valY
        