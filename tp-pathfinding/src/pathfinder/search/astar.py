from ..models.grid import Grid
from ..models.frontier import PriorityQueueFrontier
from ..models.solution import NoSolution, Solution
from ..models.node import Node


class AStarSearch:
    @staticmethod
    def search(grid: Grid) -> Solution:
        """Find path between two points in a grid using A* Search

        Args:
            grid (Grid): Grid of points

        Returns:
            Solution: Solution found
        """
        # Initialize root node
        root = Node("", state=grid.initial, cost=0, parent=None, action=None)

        # Initialize reached with the initial state
        reached = {}
        reached[root.state] = root.cost

        # Funcion auxiliar para Manhattan
        def heuristic(state):
            r1,c1 = state
            r2, c2 = grid.end
            return abs(r1-r2) + abs(c1-c2)

        # Initialize frontier with the root node
        frontier = PriorityQueueFrontier()
        frontier.add(root, root.cost + heuristic(root.state))
        
        
        
        while  not frontier.is_empty():
            node = frontier.pop()
            if grid.objective_test(node.state):
                return Solution(node=node, reached=reached)
            for a in grid.actions(node.state):
                s = grid.result(node.state, a)
                c = node.cost + grid.individual_cost(node.state, a)
                if s not in reached or c < reached[s]:
                    n2 = Node("", state=s, cost=c, parent=node, action=a)
                    reached[s] = c
                    frontier.add(n2, n2.cost + heuristic(n2.state))
        return NoSolution(reached)
