class Graph:
    def __init__(self, vertices):
        #Total number of vertices
        self.V = vertices

        #create adjacency matrix with all 0s
        self.matrix = [[0 for _ in range(vertices)] for _ in range(vertices)]

    #add edge between two vertices
    def add_edge(self, u, v):
         self.matrix[u][v] = 1
         self.matrix[v][u] = 1 #for undirected graph

    #remove a edge
    def remove_edge(self, u, v):
         self.matrix[u][v] = 0
         self.matrix[v][u] = 0

    #dispaly matrix
    def display(self):
            for row in self.matrix:
                print(row)

g = Graph(4)
g.add_edge(0,1)
g.add_edge(0,2)
g.add_edge(1,3)
g.add_edge(2,3)
print("Adjacency Matrix:")
g.display()
g.remove_edge(0,2)
g.display()