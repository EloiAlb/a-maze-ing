PRIM_MAZE(rows, cols, seed):

    rng = INITIALIZE_RANDOM_GENERATOR(seed)

    Initialize all cells as unvisited
    Initialize all walls as present

    start = RANDOM_CELL(rng, rows, cols)

    Mark start as visited

    frontier = unvisited neighbors of start

    WHILE frontier is not empty:

        index = RANDOM_INTEGER(rng, 0, frontier.size - 1)

        current = frontier[index]

        Remove current from frontier

        visitedNeighbors = get visited neighbors(current)

        IF visitedNeighbors is not empty:

            index = RANDOM_INTEGER(
                rng, 0, visitedNeighbors.size - 1
            )

            neighbor = visitedNeighbors[index]

            Remove wall between current and neighbor

            Mark current as visited

            Add unvisited neighbors of current to frontier

    RETURN maze


    # Prim(Graph):
#     Choose a starting vertex
#     Add it to the MST

#     while not all vertices are visited:

#         Find the minimum-weight edge
#         connecting a visited vertex
#         to an unvisited vertex

#         Add that edge to the MST
#         Mark the new vertex as visited

#     return MST

    # def prim(self):
    #     matrix = []
    #     for y in range(self.config['HEIGHT']):
    #         row = []
    #         for  x in range(self.config['WIDTH']):
    #             cords = (x, y)
    #             obj = Cell()
    #             obj.cords = cords
    #             row.append(obj)
    #         matrix.append(row)
    #     return matrix
