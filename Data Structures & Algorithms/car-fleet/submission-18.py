class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        cars = list(tuple())
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        sorted_cars = sorted(cars, key= lambda item: item[0], reverse = True)
        for pos, spd in sorted_cars:
            curr_time = (target - pos) / spd
            while not stack or curr_time > stack[-1]:
                stack.append(curr_time)
        return len(stack)