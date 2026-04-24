# series.py
class Series:
    def __init__(self, data):
        self.data = data

        

    def mean(self):
        return sum(self.data) / len(self.data)

    def apply(self, func):
        return [func(x) for x in self.data]
    
   
        