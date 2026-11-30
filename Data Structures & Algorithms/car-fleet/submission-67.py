class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        sorted_cars = sorted(cars, key=lambda x:x[0], reverse = True)
        fleets = 0
        max_distance = 0
        for i in range(len(sorted_cars)):
            distance = (target - sorted_cars[i][0]) / sorted_cars[i][1]
            if distance > max_distance:
                fleets += 1
                max_distance = distance
        return fleets