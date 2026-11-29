class MyCalendarTwo:
    
    def __init__(self):
        self.bookings = [] # (sorted: (start / end, + 1, -1))
        self.CAPACITY = 2

    def book(self, startTime: int, endTime: int) -> bool:
        self.bookings.append((startTime, +1))
        self.bookings.append((endTime, -1))

        self.bookings.sort() # clears endTime before start in conflicts

        current = 0
        for _, change in self.bookings:
            current += change

            if current > self.CAPACITY:
                # don't add
                self.bookings.remove((startTime, +1))
                self.bookings.remove((endTime, -1))
                return False
            
        return True

        


# Your MyCalendarTwo object will be instantiated and called as such:
# obj = MyCalendarTwo()
# param_1 = obj.book(startTime,endTime)