class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        time = []
    
        fleet = 1

        cars = list(zip(position,speed))
        cars.sort(reverse= True)

        for pos,spd in cars:

            t = (target - pos)/spd
            time.append(t)

        fleet_time = time[0]

        for i in range(1,len(time)):

            if  time[i] > fleet_time:
                fleet += 1
                fleet_time = time[i]
        

        return fleet
        