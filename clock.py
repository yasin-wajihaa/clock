from datetime import datetime as dt
import time
import keyboard
from playsound import playsound
import curses


def show_menu():
    print("WELCOME TO CLOCK!")
    print("> 0. CURRENT TIME")
    print("> 1. ALARM")
    print("> 2. TIMER")
    print("> 3. STOPWATCH")
    

def user_input():
    while True:
        try:
            choice=int(input("PRESS THE NUMBER FOR THE FUNCTION YOU WANT TO USE."))
            if 0 <= choice <= 3:
                return choice
            else:
                print(">ENTERED NUMBER IS OUT OF RANGE! (0-3 only)")
            
        except  ValueError:
            print(">INVALID INPUT! Please try again.")


def current_time():
    print("\rPRESS S TO STOP THE CLOCK.")
    while True:
        now = dt.now().strftime("%H:%M:%S")
        print(f"\rCURRENT TIME IS {now}.", end="", flush=True)
        time.sleep(0.1)
        if keyboard.is_pressed('s'):
            print("\rSTOPPED BY USER PRESSING 'S'")
            break            


def alarm_input():
    while True:
        alarm_time= input(">ENTER THE TIME IN 'HH:MM' IN 24-hr FORMAT: ")
        try:
            valid_time = dt.strptime(alarm_time, "%H:%M")
            return valid_time.strftime("%H:%M")
        except ValueError:
            print(">INVALID TIME FORMAT! PLEASE USE HH:MM (24-hr) FORMAT.")
        
        
def alarm_func(alarm_time):
    print(f">⏰ ALARM SET FOR {alarm_time}. Waiting...")
    while True:
        current_time= dt.now().strftime("%H:%M")
        if current_time >= alarm_time:
            print(">ALARM! IT'S TIME! press 's' to stop.")
            while True:
                playsound("music\\autumn_music.mp3")
                if keyboard.wait('s'):
                    time.sleep(0.1)
                    print(">Alarm stopped.")
                    break
            break   
        time.sleep(1)


def timer_input():
    while True:
        try:
            hrs=int(input(">ENTER HOURS: ") or 0)
            mins = int(input(">ENTER MINUTES: ") or 0)
            secs = int(input(">ENTER SECONDS: ") or 0)
            total_seconds = hrs * 3600 + mins * 60 + secs

            if total_seconds == 0:
                print(">TIMER CAN'T BE AT 0! TRY AGAIN")
                continue  
            print(f"⏳ Timer set for {hrs}h {mins}m {secs}s") 
            return total_seconds
        except ValueError:
            print(">INVALID INPUT! PLEASE ENTER NUMBERS ONLY.")
            

def timer(duration):
    start_time = None
    paused_time = 0
    running = False
    elapsed = 0

    print(">CONTROLS: 'S' = START , 'P' = PAUSE , 'R' = RESUME , 'Q' = QUIT")

    while True:
        if not running:
            if keyboard.is_pressed('s'):
                if start_time is None:
                    start_time = time.time
                running = True
                print("\n>TIMER STARTED!")
                time.sleep(0.3)
            elif keyboard.is_pressed('q'):
                print("\n>QUITTING TIMER!")
                break
        
        else:
            elapsed = time.time() - start_time + paused_time
            remaining = duration - elapsed

            if remaining <= 0:
                print("\n>TIME'S UP!!!")
                break
        
        
            hrs, rem= divmod(int(remaining), 3600)
            mins, secs= divmod(rem, 60)
            timer_display = f"{hrs:02d}:{mins:02d}:{secs:02d}"
            print(f"\rTIME REMAINING: {timer_display}", end="", flush = True)
            timer.sleep(1)

            if keyboard.is_pressed('p'):
                running = False
                paused_time += time.time() - start_time
                print("\n>TIMER PAUSED.")
                time.sleep(0.3)
            elif keyboard.is_pressed('q'):
                print(">QUITTING!!!")
                break
            elif keyboard.is_pressed('r'):
                start_time = time.time()
                running = True
                print("\n>TIMER RESUMED.")
                time.sleep(0.3)


def stopwatch(stdscr):
    curses.curs_set(0)   # hide cursor
    stdscr.nodelay(True)  #don't block waiting for key
    stdscr.timeout(100)   #refresh every 100 ms


    laps = [] 
    start_time= None
    running = False
    elapsed_time = 0
    status_msg  = ""
    status_time = 0
    quit_flag = False

    while True:
        stdscr.clear()

        if running:
            current_time = time.time() - start_time + elapsed_time
        else:
            current_time = elapsed_time

        for i, lap_time in enumerate(laps, 1):
            stdscr.addstr(8+i, 0, f"lap {i} : {lap_time}")

        if status_msg and (time.time() - status_time < 3):
            if int(time.time() * 2) % 2 == 0:
                stdscr.addstr(8, 0, status_msg)

        if quit_flag and time.time() - status_time > 1:
            break
       

        hrs , rem = divmod(int(current_time), 3600)
        mins , secs = divmod(rem , 60)
        

        stdscr.addstr(0, 0, "===========STOPWATCH==========")
        stdscr.addstr(2, 12, f"{hrs:02d}:{mins:02d}:{secs:02d}")
        stdscr.addstr(4, 0, "==============================")
        stdscr.addstr(6, 0, "> [S = START | P = PAUSE | R = RESUME | L = LAP | X = RESET | Q = QUIT ]")

        stdscr.refresh()

        try:
            key = stdscr.getkey()
        except:
            key = None

        if key:
            key=key.lower()
            if key == 's' and not running:
                running = True
                start_time = time.time()
            elif key == 'p' and running:
                running = False
                elapsed_time += time.time() - start_time
                status_msg = "PAUSED"
                status_time = time.time()
            elif key == 'r' and not running:
                running = True
                start_time = time.time()
                status_msg = "RESUMED"
                status_time = time.time()
            elif key == 'l' :
                laps.append( f"{hrs:02d}:{mins:02d}:{secs:02d}")
            elif key == 'x' :
                running = False
                start_time = None
                elapsed_time = 0
                laps.clear()

            elif key == 'q':
                status_msg = "QUITTING STOPWATCH..."
                status_time = time.time()
                quit_flag = True


def main():
    show_menu()
    choice = user_input()

    if choice == 0:
        current_time()
    if choice == 1:
        alarm_time = alarm_input()
        alarm_func(alarm_time)
    if choice == 2:
        duration = timer_input()
        timer(duration)
    if choice == 3:
        stopwatch()       


main()
        