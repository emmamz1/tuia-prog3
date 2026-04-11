from ..models.grid import Grid
from ..models.frontier import PriorityQueueFrontier
from ..models.solution import NoSolution, Solution
from ..models.node import Node


class UniformCostSearch:
    @staticmethod
    def search(grid: Grid) -> Solution:
        """Find path between two points in a grid using Uniform Cost Search

        Args:
            grid (Grid): Grid of points

        Returns:
            Solution: Solution found
        """
        # Initialize root node
        root = Node("", state=grid.initial, cost=0, parent=None, action=None)

        # Initialize reached with the initial state
        reached = {}



        # Initialize frontier with the root node
        frontier = PriorityQueueFrontier()
        frontier.add(root, root.cost)
        reached[root.state] = root.cost
        # Loop principal
        while not frontier.is_empty():
            node = frontier.pop() # Extraer el nodo mas antiguo
            if grid.objective_test(node.state):
                return Solution(node)

            # Expandir nodo
            for action in grid.actions(node.state):
                # Guardar estado resultante
                new_state = grid.result(node.state, action)
                new_cost = node.cost + grid.individual_cost(node.state, action)
                # Si el nodo no estaba alcanzado lo guardo
                if new_state not in reached or new_cost < reached[new_state]:
                    #new_cost = node.cost + grid.individual_cost(node.state, action)
                    new_node = Node("", state=new_state, cost=new_cost, parent=node, action=action)
                    reached[new_state] = new_cost
                # Probar si el nuevo nodo es el objetivo
                # Si no lo es, lo agrego a la frontera
                    frontier.add(new_node, new_cost)


        # Si la frontera se vacia sin encontrar objetivo, no hay solucion
        return NoSolution(reached)


