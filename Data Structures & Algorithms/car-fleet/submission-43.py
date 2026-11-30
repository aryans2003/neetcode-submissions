class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        cars_sorted = sorted(cars, key = lambda item: item[0], reverse = True)
        stack = []
        for pos, spd in cars_sorted:
            time_step = (target - pos) / spd
            print("after time_step", stack)
            if stack and time_step <= stack[-1]:
                continue
                print("While pops", stack)
            else:
                stack.append(time_step)
            print("After appending", stack)
        return len(stack)