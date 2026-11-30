class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # target = 10
        # car 1: 4 6 8 10 --> fleet 1
        # car 2: 1 3 5 7 9 11 --> fleet 2
        # car 3: 0 1 2 3 4 5 ..... --> fleet 3
        # car 4: 7 8 9 10 --> fleet 1
        
        # use a stack to maintain the times of the fleets
        fleet_times = []

        # append 0
        fleet_times.append(0)

        # combine the position, speed into a list
        #[(pos1, spd1), ...]
        cars = list(zip(position, speed))

        # then we can sort position descending
        cars.sort(reverse = True)

        # now we can iterate thru 
        for position, speed in cars:
            # calculate time
            time = (target - position) / speed

            # if current car's time is <= top of the stack....
            if (time <= fleet_times[-1]):
                # joins the same fleet
                continue # continue??
            else: # otherwise
                # forms a new fleet
                # push time onto stack
                fleet_times.append(time)
        return len(fleet_times) - 1
