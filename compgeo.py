import math
from collections import deque
from operator import itemgetter
from queue import Queue

coord = sorted(
    [(1,9),(4,8),(5,7),(7,6),(9,5),(12,5),(15,4),(18,4),(19,3),(22,2),(25,1),(29,9),(40,8),(50,7)],
    key=itemgetter(0)
)

class Node:
    def __init__(self, point, height, array=None, LChild=None, RChild=None):
        self.point = point
        self.LChild = LChild
        self.RChild = RChild
        self.height = height
        self.array = array
    def __str__(self):
        return f"{self.height} {self.point}\n{self.LChild}\n{self.RChild}"

def constructTree2D(list, count=0):
    if len(list) == 1:
        return Node(list[0], count)
    elif len(list) == 0:
        return None

    medianIndex = math.floor(((len(list))/2))
    leftList = list[:medianIndex]
    rightList = list[medianIndex+1:]
    array = sorted(list, key=itemgetter(1))

    mnode = Node(list[medianIndex], count, array, constructTree2D(leftList, count + 1), constructTree2D(rightList, count + 1))
    return mnode

mroot = constructTree2D(coord)

queue = Queue()
queue.put(mroot)
lastCount=0
def bfs(node):
    global lastCount
    if node.height>lastCount:
        print()
        lastCount=node.height
    print(f"({node.point}, {node.array}) ", end="")
    if node.LChild != None:
        queue.put(node.LChild)
    if node.RChild != None:
        queue.put(node.RChild)

    while not queue.empty():
        bfs(queue.get())


bfs(queue.get())