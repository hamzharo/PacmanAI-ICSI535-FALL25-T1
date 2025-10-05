# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """Returns the start state for the search problem."""
        util.raiseNotDefined()

    def isGoalState(self, state):
        """Returns True if and only if the state is a valid goal state."""
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
        For a given state, this should return a list of triples:
        (successor, action, stepCost).
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """Returns the total cost of a particular sequence of actions."""
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """Solves tinyMaze for testing purposes."""
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return [s, s, w, s, w, w, s, w]


# ------------------------------------------------------------
# Problem 1: Efficient Pathfinding and Search Optimization
# Implementations of DFS, BFS, UCS, and A* Search Algorithms
# ------------------------------------------------------------

def depthFirstSearch(problem: SearchProblem):
    """Search the deepest nodes in the search tree first."""
    from util import Stack
    frontier = Stack()
    start = problem.getStartState()
    frontier.push((start, []))
    explored = set()

    while not frontier.isEmpty():
        state, path = frontier.pop()

        if problem.isGoalState(state):
            return path

        if state not in explored:
            explored.add(state)
            for successor, action, cost in problem.getSuccessors(state):
                new_path = path + [action]
                frontier.push((successor, new_path))
    return []


def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    from util import Queue
    frontier = Queue()
    start = problem.getStartState()
    frontier.push((start, []))
    explored = set()

    while not frontier.isEmpty():
        state, path = frontier.pop()

        if problem.isGoalState(state):
            return path

        if state not in explored:
            explored.add(state)
            for successor, action, cost in problem.getSuccessors(state):
                new_path = path + [action]
                frontier.push((successor, new_path))
    return []


def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    from util import PriorityQueue
    frontier = PriorityQueue()
    start = problem.getStartState()
    frontier.push((start, [], 0), 0)
    explored = {}
    nodes_expanded = 0

    while not frontier.isEmpty():
        state, path, cost = frontier.pop()
        nodes_expanded += 1

        if state in explored and explored[state] <= cost:
            continue
        explored[state] = cost

        if problem.isGoalState(state):
            return path

        for successor, action, stepCost in problem.getSuccessors(state):
            new_cost = cost + stepCost
            new_path = path + [action]
            frontier.push((successor, new_path, new_cost), new_cost)
    return []


def nullHeuristic(state, problem=None):
    """A trivial heuristic that always returns 0."""
    return 0


def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    from util import PriorityQueue
    frontier = PriorityQueue()
    start = problem.getStartState()
    frontier.push((start, [], 0), heuristic(start, problem))
    explored = {}
    nodes_expanded = 0

    while not frontier.isEmpty():
        state, path, cost = frontier.pop()
        nodes_expanded += 1

        if state in explored and explored[state] <= cost:
            continue
        explored[state] = cost

        if problem.isGoalState(state):
            return path

        for successor, action, stepCost in problem.getSuccessors(state):
            new_cost = cost + stepCost
            priority = new_cost + heuristic(successor, problem)
            new_path = path + [action]
            frontier.push((successor, new_path, new_cost), priority)
    return []


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch