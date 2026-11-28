class UndergroundSystem:
    def __init__(self):
        self.check_ins = {}
        self.journeys = {}
    def checkIn(self, id, stationName, t):
        self.check_ins[id] = (stationName, t)
    def checkOut(self, id, stationName, t):
        start_station, start_time = self.check_ins[id]
        travel_time = t - start_time
        route = (start_station, stationName)
        if route not in self.journeys:
            self.journeys[route] = [0, 0]
        self.journeys[route][0] += travel_time
        self.journeys[route][1] += 1
    def getAverageTime(self, startStation, endStation):
        route = (startStation, endStation)
        total_time, total_trips = self.journeys[route]
        return total_time / total_trips