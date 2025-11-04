from typing import List
import heapq

class MovieRentingSystem:

    def __init__(self, n: int, entries: List[List[int]]):
        self.unrented_heap = [[] for _ in range(10 ** 4 + 1)] # index = movie number, value = [(price, shop number)]
        self.rented_heap = []

        self.unrented_dict = {} # (shop, movie) : price, 0 if rented
        self.rented_dict = {} # (shop, movie) : price, 0 if unrented

        for entry in entries:
            shop, movie, price = entry
            heapq.heappush(self.unrented_heap[movie], (price, shop))
            self.unrented_dict[(shop, movie)] = price
        

    def search(self, movie: int) -> List[int]:
        res = []
        tmp = []
        while len(res) < 5 and self.unrented_heap[movie]:
            price, shop = heapq.heappop(self.unrented_heap[movie])
            if self.unrented_dict[(shop, movie)] == price and shop not in res:
                res.append(shop)
        
            tmp.append((price, shop))
        
        for item in tmp:
            heapq.heappush(self.unrented_heap[movie], item)
        
        return res

    def rent(self, shop: int, movie: int) -> None:
        price = self.unrented_dict[(shop, movie)]
        heapq.heappush(self.rented_heap, [price, shop, movie])
        self.unrented_dict[(shop, movie)] = 0
        self.rented_dict[(shop, movie)] = price


    def drop(self, shop: int, movie: int) -> None:
        price = self.rented_dict[(shop, movie)]
        heapq.heappush(self.unrented_heap[movie], (price, shop))
        self.rented_dict[(shop, movie)] = 0
        self.unrented_dict[(shop, movie)] = price
        

    def report(self) -> List[List[int]]:
        res = []
        tmp = []

        while len(res) < 5 and self.rented_heap:
            price, shop, movie = heapq.heappop(self.rented_heap)
            if self.rented_dict[(shop, movie)] == price and [shop, movie] not in res:
                res.append([shop, movie])
            
            tmp.append([price, shop, movie])
        
        for item in tmp:
            heapq.heappush(self.rented_heap, item)
        
        return res
        