class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        cars_sorted = sorted(cars, key=lambda x: x[0], reverse = True)

        max_distance = 0
        fleets = 0
        for i in range(len(cars_sorted)):
            distance = (target - cars_sorted[i][0]) / cars_sorted[i][1]
            if distance > max_distance:
                fleets += 1
                max_distance = distance
        return fleets
           