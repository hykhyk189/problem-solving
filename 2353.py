from typing import List
import heapq

class FoodRatings:

    def __init__(self, foods: List[str], cuisines: List[str], ratings: List[int]):
        self.map = {} # food -> (cuisine, rating)
        self.heap = {} # cuisine -> heap[(-rating, food)]
        self.is_valid = {} # (food, cuisine, rating) -> bool

        for food, cuisine, rating in zip(foods, cuisines, ratings):
            self.map[food] = (cuisine, rating)
            if cuisine not in self.heap.keys():
                self.heap[cuisine] = []
            heapq.heappush(self.heap[cuisine], (-rating, food))
            self.is_valid[(food, cuisine, rating)] = True

    def changeRating(self, food: str, newRating: int) -> None:
        cuisine, oldRating = self.map[food]
        self.is_valid[(food, cuisine, oldRating)] = False
        self.is_valid[(food, cuisine, newRating)] = True
        self.map[food] = (cuisine, newRating)
        heapq.heappush(self.heap[cuisine], (-newRating, food))

    def highestRated(self, cuisine: str) -> str:
        while self.heap[cuisine]:
            rating, food = heapq.heappop(self.heap[cuisine])
            rating = -rating
            if self.is_valid[(food, cuisine, rating)] == True:
                heapq.heappush(self.heap[cuisine], (-rating, food))
                return food
        return ""

