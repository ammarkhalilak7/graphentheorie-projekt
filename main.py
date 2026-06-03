import csv
from collections import deque

INF = 999999


class Graph:

    def __init__(self, filename):
        self.matrix = self.read_csv(filename)
        self.n = len(self.matrix)

    def read_csv(self, filename):
        matrix = []

        with open(filename, "r") as file:
            reader = csv.reader(file)

            for row in reader:
                matrix.append([int(x) for x in row])

        return matrix

    def floyd_warshall(self):

        dist = [[INF] * self.n for _ in range(self.n)]

        for i in range(self.n):
            dist[i][i] = 0

        for i in range(self.n):
            for j in range(self.n):
                if self.matrix[i][j] == 1:
                    dist[i][j] = 1

        for k in range(self.n):
            for i in range(self.n):
                for j in range(self.n):
                    if dist[i][j] > dist[i][k] + dist[k][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]

        return dist

    def eccentricities(self, dist):

        ecc = []

        for i in range(self.n):
            maximum = 0

            for j in range(self.n):
                if dist[i][j] != INF:
                    maximum = max(maximum, dist[i][j])

            ecc.append(maximum)

        return ecc

    def radius(self, ecc):
        return min(ecc)

    def diameter(self, ecc):
        return max(ecc)

    def center(self, ecc):
        r = self.radius(ecc)

        return [i for i in range(self.n) if ecc[i] == r]

    def components(self):

        visited = [False] * self.n
        comps = []

        for start in range(self.n):

            if not visited[start]:

                comp = []
                queue = deque([start])
                visited[start] = True

                while queue:

                    v = queue.popleft()
                    comp.append(v)

                    for u in range(self.n):
                        if self.matrix[v][u] == 1 and not visited[u]:
                            visited[u] = True
                            queue.append(u)

                comps.append(comp)

        return comps

    def articulation_points(self):

        result = []

        original = len(self.components())

        for removed in range(self.n):

            visited = [False] * self.n
            count = 0

            for start in range(self.n):

                if start == removed:
                    continue

                if not visited[start]:

                    count += 1

                    queue = deque([start])
                    visited[start] = True

                    while queue:

                        v = queue.popleft()

                        for u in range(self.n):

                            if u == removed:
                                continue

                            if self.matrix[v][u] == 1 and not visited[u]:
                                visited[u] = True
                                queue.append(u)

            if count > original:
                result.append(removed)

        return result

    def bridges(self):

        bridges = []

        original = len(self.components())

        for i in range(self.n):
            for j in range(i + 1, self.n):

                if self.matrix[i][j] == 1:

                    self.matrix[i][j] = 0
                    self.matrix[j][i] = 0

                    new_components = len(self.components())

                    if new_components > original:
                        bridges.append((i, j))

                    self.matrix[i][j] = 1
                    self.matrix[j][i] = 1

        return bridges


graph = Graph("graph.csv")

dist = graph.floyd_warshall()

print("Distanzmatrix:")
for row in dist:
    print(row)

ecc = graph.eccentricities(dist)

print("\nExzentrizitäten:")
print(ecc)

print("\nRadius:")
print(graph.radius(ecc))

print("\nDurchmesser:")
print(graph.diameter(ecc))

print("\nZentrum:")
print(graph.center(ecc))

print("\nKomponenten:")
print(graph.components())

print("\nArtikulationen:")
print(graph.articulation_points())

print("\nBrücken:")
print(graph.bridges())