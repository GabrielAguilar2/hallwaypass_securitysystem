# Gabriel Aguilar and Alexis Moreno Hallwaypass System



import time #lets the program measure how long a student has been gone.
import csv #lets the program read/write to a .csv file (like a spreadsheet).
import sys  #helps watch for keyboard input.
import select # helps detect when the ENTER key is pressed without stopping the timer.

#Gives the student a status based on time theyve been gone.
def classify(minutes):
    if minutes <= 5:
        return "OK"               # 0 to 5 minutes → student is OK
    elif minutes <= 10:           

        return "WARNING"          # 6 to 10 minutes → student gets a WARNING
    else:
        return "FLAGGED"          # More than 10 minutes → student is FLAGGED


# Creates a new file called hall_pass_records.cvs
def save_record(full_name, minutes, status, floor):
    with open("hall_pass_records.csv", "a", newline="") as file:  # we learned the a means append to add a new row at bottom
        writer = csv.writer(file)
        writer.writerow([full_name, minutes, status, floor])  #writes the students name, mins, satus and floor

#Live timer for hallpass
def hall_pass_timer(full_name, floor):
    print(f"\nStarting hall pass timer for {full_name}.")  #tells user the timer started
    print("Press ENTER when the student returns.\n")      #\n means line break 

    start = time.time() #When student left
    last_status = None #This helps make sure messages arent being repeated

    while True:     #LOOP: counts the mins, chnages teh status and checks if enter is pressed
        elapsed = int(time.time() - start)
        status = classify(elapsed)

        # notify only when status changes
        if status != last_status:
            print(f"[NOTIFY] {full_name} is now {status} (at {elapsed} minutes)")
            last_status = status

        # ENTER key to stop timer
        if select.select([sys.stdin], [], [], 1)[0]:
            input()  # clear the input buffer
            break

        time.sleep(1)

    total_minutes = int(time.time() - start)
    final_status = classify(total_minutes)

    print(f"\n{full_name} returned after {total_minutes} minutes — FINAL STATUS: {final_status}")
    save_record(full_name, total_minutes, final_status, floor)
    print("Record saved to hall_pass_records.csv.\n")

# MAIN CODE WHEN YOU FIRST START USING HALLPASS SYSTEM
print("Welcome to the John Hancock hallpass system!") #Welcomes user
first_name = input("Please enter your first name: ") #Has user enter first name
last_name = input("Please enter your last name: ")   #Has user enter second name
floor = input("Enter the floor you are currently on: ") #Has user enter the floor they are on

full_name = f"{first_name} {last_name}" #User's full name'

print(f"\nHello {full_name}!")
print("Here's your hallpass history (if any):\n") # Gives hallpass history if there is any

# show history for this user
try:
    with open("hall_pass_records.csv", "r") as file:
        rows = csv.reader(file)   #gives info from other file
        found = False
        for row in rows:
            if row and row[0] == full_name:
                print(f"- {row[1]} minutes | {row[2]} | Floor: {row[3]}")
                found = True
        if not found:
            print("No previous records found.")
except FileNotFoundError:
    print("No previous records found.")

hallpass_answer = input("\nEnter 1 to get a hallpass or any key to restart: ")
#If you press 1 to get a hallpass
if hallpass_answer == "1":
    print(f"\nYou now have a hallpass for floor {floor}.")
    print("Don't forget the school rules: ")
    print("1. Students may be out up to 5 minutes - OK")
    print("2. Students between 6 and 10 minutes - WARNING")
    print("3. Students over 10 minutes - FLAGGED")
    print("Students will be automatically flagged if they are gone more than 10 minutes.\n")

    # START LIVE TIMER
    hall_pass_timer(full_name, floor)

else:
    print("\nRestarting system… Run the program again.\n")

#SOURCES that helped Gabriel Aguilar and Alexis Moreno:
# https://www.learnpython.org/
# https://www.w3schools.com/python/python_operators.asp
# Reddit/Youtube































































































#print("Welcome to the John Hancock hallpass system!") #start of the system greeting the user
#first_name = input("Please enter your first name: ") # entering info needed for hallpass and to access their history
#last_name = input ("Please enter your last name: ")
#floor = input ("Enter the floor you are currently on: ")

#print(f"Hello {first_name} {last_name}!") # greets them by their name and gives them there history after entering their name
#print("Here's your hallpass history: ")


#hallpass_answer =int(input("Enter 1 to get a hallpass or any key to restart: ")) # asking if they want a hallpass or to restart.
#if hallpass_answer == 1:
    #print(f"You now have a hallpass for floor {floor}.")
    #print("Don't forget the school rules: ")
    #print("1. Students may be out up to 5 minutes - OK")
    #print("2. Students between 6 and 10 minutes- WARNING")
    #print("3. Students over 10 minutes - FLAGGED")
    #print("Students will be automatically flagged if they have been gone more than 10 minutes, OR their name appears more than once in the hall pass system (meaning they slipped out twice)")



























#import time
     #Start the timer
#start_time = time.time()
#print("Timer started...")
#time.sleep(10)  # time in the timer


 #if time.sleep(10) == 5:
 # print("You are being warned.")
 #   Stop the timer
  #end_time = time.time()
  #  Calculate the elapsed time
  #  elapsed_time = end_time - start_time
  #  print(f"Counter stopped. Elapsed time: {elapsed_time:.2f} seconds")

#else:
  #  print(f"Bye, {first_name}!")


