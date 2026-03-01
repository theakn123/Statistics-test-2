import matplotlib.pyplot as plt 
from pathlib import Path  
import pandas as pd 

class Statistics: 
    def __init__(self, filename):
        self.filename = filename 
        self.data = self.load_data()

    def load_data(self):
        if Path(self.filename).exists():
            return pd.read_csv(self.filename)
        else:
            df = self.load_start_data()
            df.to_csv(self.filename, index = False)
            return df
    
    def load_start_data(self):
        # will be implemented in sub-classes
        raise NotImplementedError

    def plot(self):
        # will be implemented in sub-classes
        raise NotImplementedError

class TimeSpentInPrograms(Statistics):
    def load_start_data(self):
        data = {"Program": ["VSCodium", "OneNote", "Word", #må tilpasses senere
        "Google", "VirtualBox"], 
            "Time": [1.2, 3.4, 5, 4, 2]}
        return pd.DataFrame(data)

    def plot(self):
        program = self.data["Program"]
        time = self.data["Time"]
        fig, ax = plt.subplots()
        ax.bar(program, time)
        ax.set_ylabel("Time used")
        ax.set_xlabel("Programs used")
        ax.set_title("Time used per program today")
        plt.show() 

class TimeSpentOnScreen(Statistics):
    def load_start_data(self):
        data  = {"Date": ["2026-02-02", "2026-02-08", "2026-02-17", #må tilpasses senere 
        "2026-02-20", "2026-02-24"], 
            "Time": [4, 3, 6.5, 5, 5]}
        return pd.DataFrame(data)

    def plot(self):
        dates = self.data["Date"]
        time = self.data["Time"]
        plt.plot(dates, time)
        plt.xlabel("Date")
        plt.ylabel("Time")
        plt.title("Screentime")
        plt.show()

if __name__ == "__main__":
    tsip = TimeSpentInPrograms("test1.csv")
    tsos = TimeSpentOnScreen("test2.csv")
    #print("Loading done")
    tsip.plot()
    tsos.plot()
    print(tsip.data)
