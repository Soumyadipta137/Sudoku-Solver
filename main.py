import copy,pandas as pd

class Node:
    @classmethod
    def fromString(cls,string):
        node:Node = super().__new__(cls)
        node.sudoku:list[list[list[int]]] = [[list((int(string[9*i+j]),)) if string[i*9+j]!='0' else [] for j in range(9)] for i in range(9)]
        node.parent = None
        return node

    def __init__(self,node:Node,pos:tuple[int,int,int]):
        self.sudoku = copy.deepcopy(node.sudoku)
        self.sudoku[pos[0]][pos[1]]=[pos[2],]
        self.parent = node

    def init(self):
        self.refine()
        self.frontierList = self.Frontier()
        self.paths = 0

    def Possibility(self):
        for i in range(9):
            for j in range(9):
                if(len(self.sudoku[i][j])==1):continue
                temp = []
                removalElements = set()
                for k in range(9):
                    if (len(self.sudoku[i][k])==1):removalElements.add(self.sudoku[i][k][0])
                    if (len(self.sudoku[k][j])==1):removalElements.add(self.sudoku[k][j][0])
                    if (len(self.sudoku[(i//3)*3 + k%3][(j//3)*3 + k//3])==1):
                        removalElements.add(self.sudoku[(i//3)*3 + k%3][(j//3)*3 + k//3][0])
                for k in range(1,10):
                    if k in removalElements:continue
                    else:temp.append(k)
                self.sudoku[i][j]=temp

    def refine(self):
        prev = ""
        current = self.toString()
        while(prev!=current):
            self.Possibility()
            prev = current
            current = self.toString()
            

    def Frontier(self):
        pos = [(i,j) for i in range(9) for j in range(9) if len(self.sudoku[i][j])!=1]
        pos.sort(key = lambda x:len(self.sudoku[x[0]][x[1]]))
        return [(a[0],a[1],val) for a in pos for val in self.sudoku[a[0]][a[1]]]
    
    def result(self):
        node = Node(self,self.frontierList[0])
        self.frontierList.pop(0)
        self.paths+=1
        return node
    
    def terminated(self):
        val = 1
        for i in  range(9):
            for j in range(9):
                if(len(self.sudoku[i][j])==0):return -1
                elif (len(self.sudoku[i][j])>1):val = 0
        return val

    def display(self):
        print("+-------+-------+-------+")
        for i in range(9):
            for j in range(9):
                if(j%3==0):print("| ",end="")
                print(self.sudoku[i][j][0] if len(self.sudoku[i][j])==1 else " ",end =" ")
            print("|\n+-------+-------+-------+" if (i%3==2) else "|")

    def toString(self):
        string =""
        for i in range(9):
            for j in range(9):
                string+=str(self.sudoku[i][j][0]) if len(self.sudoku[i][j]) == 1 else "0"
        return string

df = pd.read_csv(r"Sudoku Dataset\sudoku.csv",dtype=str)
sam = df.sample(10)
for i in range(10):
    count = 0
    sample = sam.iloc[i]
    puzzle = sample["puzzle"]
    soln = sample["solution"]
    stack:list[Node] = []
    node = Node.fromString(puzzle)
    node.display()
    node.init()
    stack.append(node)
    while(True):
        if(stack[-1].terminated()==1):break
        while(stack[-1].terminated()==-1 or len(stack[-1].frontierList)==0):stack.pop(-1)
        node = stack[-1].result()
        node.init()
        stack.append(node)
    print("Steps....")
    string =""
    for node in stack:
        node.display()
        string+=str(node.paths)+"->"
    print(str(stack[-1].toString() == soln)+"| States Explored=",count,string[:-2])
