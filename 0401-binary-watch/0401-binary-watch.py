class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        """
            top  - 4 LEDS - represents hours (0-11)
            bottom - 6 LEDs - represents minutes (0-59)

            given - integer turned on - represents number
            of LEDs turned On

            return all possible LEDs could be turned on using
            Turned On Number

            Thoughts
            1.Choose an hour and iterate all the minutes in it
        """

        hour=[8,4,2,1]
        mins=[32,16,8,4,2,1]
        res=[]

        def explore(index,leds_used,startHour,startMin):
            if leds_used>turnedOn:
                return
            
            print(f"{startHour}:{startMin:02d}")
            if index==10:
                if leds_used==turnedOn and startHour <12 and startMin<60:
                    res.append(f"{startHour}:{startMin:02d}")
                return 
                
            explore(index+1,leds_used,startHour,startMin)

            if index<4:
                explore(index+1,leds_used+1,startHour+hour[index],startMin)
            else:
                explore(index+1,leds_used+1,startHour,startMin+mins[index-4])
            
        explore(0,0,0,0)
        return res
                        
                        



            
            



        