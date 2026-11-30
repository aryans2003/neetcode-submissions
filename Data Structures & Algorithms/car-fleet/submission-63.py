class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # 0,4,2 --> 2,5,5 (fleet) --> 4,6,8 --> 6,7,10 --> 8,8,10(fleet)
        # 4,2,0 --> (10 - 4) / 1 == 6, (10 - 2) / 3 == 3, (10 - 0) / 2 == 5
        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        sorted_cars = sorted(cars, key=lambda x: x[0], reverse = True)
        fleet = 0
        distance_max = float('-inf')
        for i in range(len(sorted_cars)):
            distance = (target - sorted_cars[i][0]) / sorted_cars[i][1]
            if distance > distance_max:
                fleet += 1
                distance_max = distance
        return fleet