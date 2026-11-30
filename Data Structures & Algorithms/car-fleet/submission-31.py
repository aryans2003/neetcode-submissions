class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        stack = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        print("Cars", cars)
        sorted_cars = sorted(cars, key = lambda item: item[0], reverse = True)
        print("Sorted cars:", sorted_cars)
        for pos, spd in sorted_cars:
            time_step = (target - pos) / spd
            print("time step:", time_step)
            if stack and time_step <= stack[-1]:
                print("top of stack", stack[-1])
                continue
                print("stack during pops", stack)
            stack.append(time_step)
            print("stack after pops", stack)
        return len(stack)
