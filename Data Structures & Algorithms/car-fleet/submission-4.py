class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(tuple())
        for i in range(len(position)):
            cars.append((position[i], speed[i]))
        sorted_cars = sorted(cars, key = lambda item: item[0], reverse = True)
        stack = []
        for position, speed in sorted_cars:
            time_step = (target - position) / speed
            while not stack or time_step > stack[-1]: # could be if?
                stack.append(time_step)
        return len(stack)