#This is the test to check that the data freams and data input stores correctly

import pandas as pd 
import matplotlib.pyplot as plt 
from pathlib import Path  
from datetime import date
import random 

todays_date = str(date.today())

#### Code / data for testing the main codes #####
programs = ["OneNote", "Word", "OutLook", "VSCodium", "Canvas"]
blocked_programs = ["Discord", "YouTube", "ChatGPT.com", "Minecraft"]
time_generator = [1, 2, 3, 4, 5, 1.5, 2.5, 3.5, 4.5, 5.5]

def test_1_program():
    program = random.choice(programs)
    blocked = False 
    time = random.choice(time_generator)  

    update_status(blocked, program, time, date="2026-02-17")  

def test_2_program():
    program = random.choice(programs)
    blocked = False 
    time = random.choice(time_generator)  

    update_status(blocked, program, time, todays_date)

def test_1_blocked():
    program = random.choice(blocked_programs) 
    blocked = True 
    time = 1 

    update_status(blocked, program, time, date="2026-02-17")  

def test_2_blocked():
    program = random.choice(blocked_programs) 
    blocked = True 
    time = 1

    update_status(blocked, program, time, todays_date) 

def update_status(blocked, name, time, date):   #might need to add all cvs files here as they will be used down the chain 
    blocked = blocked
    name = name 
    time = time 
    date = str(date) #er denne nødvending da linje 6 egt dekker alt, for dato er jo dato

    if blocked == False:
        update_put(name, time, date)
    elif blocked == True:
        update_abpt(name, date)

def check_date(stats):
    if stats["Todays date"].empty:
        return False
    elif stats["Todays date"].iloc[0] == todays_date:
        return False
    else:
        return True

########## put = program usage today ############
program_usage_today = "program usage today test nr2.cvs"

def load_start_put():
    data = {"Todays date": [],
            "Program": [], 
            "Time": pd.Series(dtype="float")} 
    return pd.DataFrame(data)

def load_data_put():
    if Path(program_usage_today).exists():
        return pd.read_csv(program_usage_today)
    else:
        put = load_start_put()
        put.to_csv(program_usage_today, index = False)
        return put

def update_put(name, time, date): 
    clear_data = check_date(put)
    if clear_data == True:
        put.drop(put.index, inplace = True)
        put.to_csv(program_usage_today, index = False)

    #update
    if name in put["Program"].values: 
        index = put.index[put["Program"] == name][0]
        put.at[index, "Time"] += time 
    else:
        put.loc[len(put)] = {"Todays date": date, "Program": name, "Time": time}
    put.to_csv(program_usage_today, index = False)

    update_tsot(date, time)
    update_puot(name, time)

def print_put():
    program = put["Program"]
    time = put["Time"]

    fig, ax = plt.subplots()
    ax.bar(program, time)
    ax.set_ylabel("Time used")
    ax.set_xlabel("Programs used")
    ax.set_title("Time used per program today")
    plt.show() 
    return

########## puot = program usage over time ########
program_usage_over_time = "program usage over time test nr2.cvs"

def load_start_puot():
    data = {"Program": [], 
            "Total time": pd.Series(dtype="float")}
    return pd.DataFrame(data)

def load_data_puot():
    if Path(program_usage_over_time).exists():
        return pd.read_csv(program_usage_over_time)
    else:
        puot = load_start_puot()
        puot.to_csv(program_usage_over_time, index = False)
        return puot

def update_puot(name, time):
    if name in puot["Program"].values:
        puot.loc[puot["Program"] == name, "Total time"] += time
    else:
        puot.loc[len(puot)] = {"Program": name, "Total time": time}
    puot.to_csv(program_usage_over_time, index = False)

def print_puot():       #make only 10 most used programs show? #impove how dates are shown in pyplot 
    date = puot["Program"]
    time = puot["Total time"]

    fig, ax = plt.subplots()
    ax.bar(date, time)
    ax.set_ylabel("Time used")
    ax.set_xlabel("Program")
    ax.set_title("Total time used on each program over time:")
    plt.show() 
    return 

###### Total screentime today #####
def print_screentime_today():
    screentime = 0 
    for key in put["Time"]:
        screentime += key 
    print("Total screentime so far today: ", screentime)

########## tsot = total screentime over time #####
screentime_over_time = "screentime over time test nr2.cvs"
def load_start_tsot():
    data = {"Date": [],
            "Total time": pd.Series(dtype="float")}
    return pd.DataFrame(data)

def load_data_tsot():
    if Path(screentime_over_time).exists():
        return pd.read_csv(screentime_over_time)
    else:
        tsot = load_start_tsot()
        tsot.to_csv(screentime_over_time, index = False)
        return tsot

def update_tsot(date, time):  
    if date in tsot["Date"].values:
        index = tsot.index[tsot["Date"] == date][0]
        tsot.at[index, "Total time"] += time  
    else:
        tsot.loc[len(tsot)] = {"Date": date, "Total time": time}
    tsot.to_csv(screentime_over_time, index = False)

def print_tsot():       ##impove how dates are shown in pyplot 
    date = tsot["Date"]
    time = tsot["Total time"]

    fig, ax = plt.subplots()
    ax.bar(date, time)
    ax.set_ylabel("Time used")
    ax.set_xlabel("Date")
    ax.set_title("Total screen time over time")
    plt.show() 
    return

########## abpt = attempt blocked program today #####
attempt_blocked_program_today = "attempt blocked program today test nr2.cvs"

def load_start_blocked_data():
    data = {"Todays date": [],
            "Program": [], 
            "Number of times": []} 
    return pd.DataFrame(data)

def load_data_abpt():
    if Path(attempt_blocked_program_today).exists():
        return pd.read_csv(attempt_blocked_program_today)
    else:
        abpt = load_start_blocked_data()
        abpt.to_csv(attempt_blocked_program_today, index = False)
        return abpt 

def update_abpt(name, date):
    clear_data = check_date(abpt) 
    if clear_data == True:
        abpt.drop(abpt.index, inplace = True)
        abpt.to_csv(attempt_blocked_program_today, index = False)
   
    #update
    if name in abpt["Program"].values:
        index = abpt.index[abpt["Program"] == name][0]
        abpt.at[index, "Number of times"] += 1
    else: 
        abpt.loc[len(abpt)] = {"Todays date": date, "Program": name, "Number of times": 1}
    abpt.to_csv(attempt_blocked_program_today, index = False)

    update_abpot(date) 

def print_abpt():
    program = abpt["Program"]
    time = abpt["Number of times"]

    fig, ax = plt.subplots()
    ax.bar(program, time)
    ax.set_ylabel("Time used")
    ax.set_xlabel("Programs used")
    ax.set_title("Attempt to open blocked programs today:")
    plt.show() 
    return

########## abpot = attempt blocked program over time #####
attempt_blocked_program_over_time = "attempt blocked program over time test nr2.cvs"

def load_start_abpot():
    data = {"Date": [], 
            "Total time": []}
    return pd.DataFrame(data)

def load_data_abpot():
    if Path(attempt_blocked_program_over_time).exists():
        return pd.read_csv(attempt_blocked_program_over_time)
    else:
        abpot = load_start_abpot()
        abpot.to_csv(attempt_blocked_program_over_time, index = False)
        return abpot 

def update_abpot(date): 
    if date in abpot["Date"].values:
        index = abpot.index[abpot["Date"] == date][0]
        abpot.at[index, "Total time"] += 1
    else:
        abpot.loc[len(abpot)] = {"Date": date, "Total time": 1}
    abpot.to_csv(attempt_blocked_program_over_time, index = False)

def print_abpot():       ##improve how dates are shown in pyplot
    date = abpot["Date"]
    time = abpot["Total time"]

    fig, ax = plt.subplots()
    ax.bar(date, time)
    ax.set_ylabel("Times attempted")
    ax.set_xlabel("Date")
    ax.set_title("Total attempt to open blocked programs over time:")
    plt.show() 
    return abpot

menu_stats = """###### Stats menu ######
What would you like to se?
1. Program usage today
2. Total usage of each program over time 
3. Total screen time today
4. Total Screen time over time
5. Which blocked programs you tried to open today and how many times
6. How many times you tried to open blocked programs over time 
7. Exit"""

def main_stats():
    print(menu_stats)
    choice = int(input("Choose a number: " ))
    if choice == 1:
        print_put()
        return 0
    elif choice == 2:
        print_puot()
        return 0
    elif choice == 3:
        print_screentime_today()
        return 0 
    elif choice == 4:
        print_tsot()
        return 0
    elif choice == 5:
        print_abpt()
        return 0
    elif choice == 6:
        print_abpot()
        return 0
    elif choice == 7:
        return 7

if __name__ == "__main__":
    put = load_data_put()
    puot = load_data_puot()
    tsot = load_data_tsot()
    abpt = load_data_abpt()
    abpot = load_data_abpot()
    
    
    for i in range(3): #sett disse 8 linjene i "" etter første gjennomkjøring hvis ikke blir det lagret feil i cvs filene 
        test_1_program()            #evt gi cvs filene et nytt navn for hver gjennomkjøring 
    for i in range(2):
        test_2_program()
    for i in range(1):
        test_1_blocked()
    for i in range(2):
        test_2_blocked()
    

    choice = 0 
    while choice == 0:
        choice = main_stats()
    
    #linjene under kan aktiveres for å printe cvsene istedet for å printe dem i tabeller som programmet egentlig gjør 
    #da må de tre linjene over settes i "" selvfølgelig 
    """
    print("**Program usage today") 
    print(put)  
    print()
    print("**Program usage over time") 
    print(puot)
    print()
    print("**Total screen time over time per day") 
    print(tsot)
    print()
    print("**Attemplt opening a blocked program today")
    print(abpt)
    print()
    print("**Attemplt opening a blocked program over time") 
    print(abpot)
    """
