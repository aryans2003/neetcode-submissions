class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = list(tuple())
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        sorted_cars = sorted(cars, key=lambda item: item[0], reverse = True)
        stack = []
        for pos, spd in sorted_cars:
            time_to_reach = (target - pos) / spd
            if not stack or time_to_reach > stack[-1]:
                stack.append(time_to_reach)
        return len(stack)