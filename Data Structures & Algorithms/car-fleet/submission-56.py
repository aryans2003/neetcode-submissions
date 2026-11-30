class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # target = 10
        # position = [1,4]
        # speed = [3,2]
        # 1, 4 --> 4, 6 (fleet) --> fleets = 1

        # target = 10
        # position = [4,1,0,7]
        # speed = [2,2,1,1]
        # 4, 1, 0, 7 --> 6, 3, 1, 8 --> 8,5,2,9 --> 10,7,3,10
        # --> 10,9,4,10 --> 10,10,5,10 --> fleets = 3
        # 3, 5, 10, 3
        # distance = (target - position) / speed

        # 10
        # [0,4,2] --> [0,2,4]
        # [2,1,3] --> [2,3,1]
        # (10 - 0) / 2 == 5
        # (10 - 2) / 3 == 3 
        # (10 - 4) / 1 == 6
        # 2,5,5 --> (fleet) --> 4,5,8

        cars = []
        for i in range(len(position)):
            cars.append([position[i], speed[i]])
        sorted_cars = sorted(cars, key=lambda x: x[0], reverse = True)
        # print(sorted_cars)
    
        stack = []
        for (position, speed) in sorted_cars:
            distance = (target - position) / speed
            # print("Distance", distance)
            if not stack:
                stack.append(distance)
                # print("Stack append", stack)
            elif distance > stack[-1]:
                stack.append(distance)
                # print("Add to stack", stack)
        # print("Stack at end", stack)
        return len(stack)
