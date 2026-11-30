class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        sorted_cars = sorted(cars, key = lambda item:item[0], reverse = True)
        print(sorted_cars)
        stack = []
        for spd, pos in sorted_cars:
            time_step = (target - spd) / pos
            print("Time_step", time_step)
            print("Stack", stack)
            if stack and time_step <= stack[-1]:
                continue
            stack.append(time_step)
        return len(stack)