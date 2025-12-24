class SmartAlarm:
    def __init__(self, hour=7, minute=0):
        self._hour = hour
        self._minute = minute
        self._on = False
    
    @property
    def hour(self): 
        return self._hour
    @hour.setter
    def hour(self, v):
        if 0 <= v <= 23: self._hour = v
        else: 
            raise ValueError("Час 0-23")
    
    @property
    def minute(self): 
        return self._minute
    @minute.setter
    def minute(self, v):
        if 0 <= v <= 59: self._minute = v
        else: 
            raise ValueError("Минута 0-59")
    
    @property
    def time(self): 
        return f"{self._hour:02d}:{self._minute:02d}"
    @property
    def on(self): 
        return self._on
    @on.setter
    def on(self, v): 
        self._on = bool(v)

a = SmartAlarm()
a.hour = 9
a.on = True
print(a.hour)