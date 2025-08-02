import requests
import random

faves = []

def show_menu():
    """Display the main menu"""
    print("\nBored Activity Finder")
    print("=" * 21)
    print("1. Get a random activity")
    print("2. Get activity by type")
    print("3. Get activity by participants")
    print("4. View my saved activities")
    print("5. Exit")

def main():
    """Main function with menu loop"""
    print("Welcome to the Bored Activity Finder!")
    
    while True:
        show_menu()
        
        try:
            choice = input("\nChoose an option (1-5): ")
            
            if choice == '1':
                get_random_activity()
            elif choice == '2':
                get_activity_by_type()
            elif choice == '3':
                get_activity_by_participants()
            elif choice == '4':
                view_saved_activities()
            elif choice == '5':
                print("Thanks for using Bored Activity Finder!")
                break
            else:
                print("Invalid choice! Please choose 1-5.")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break

def save_favorite_activity(data):
    save = input("Would you like to save activity to favorites? (yes/no) ").strip().lower()
    
    if save == 'yes': 
        faves.append(data)
        print("Activity saved")
    else:
        print("Activity not saved")

def view_saved_activities():
    if not faves: 
        print("You do not have any saved favorites")
    else: 
        print("==============Your Favorites============")
        for fave in faves:
            print("\nActivity: ", fave['activity'])
            print("Type:", fave['type'])
            print("Participants:", fave['participants'])

def get_random_activity():
    """
    Get a completely random activity suggestion
     """

    # 1. Make a GET request to the API
    response = requests.get("https://bored-api.appbrewery.com/random")
        # 2. Parse the JSON response  
    if response.status_code == 200: 
        data = response.json()
        # 3. Print the activity and type nicely
        print("==========Here's a random activity:============")
        print("Activity: ", data['activity'])
        print("Type:", data['type'])
        print("Participants:", data['participants'])
        save_favorite_activity(data)

    else: 
        print(f"Error: {response.status_code}")
        return
        # 4. Handle any errors

def get_activity_by_type():
    """
    Let user choose an activity type and get a suggestion
    
    API: https://bored-api.appbrewery.com/filter?type={type}
    
    Types: education, recreational, social, charity, cooking, relaxation, busywork
    """
    types = ['education', 'recreational', 'social', 'charity', 'cooking', 'relaxation', 'busywork']
    while True: 
        #give user options
        print("\nActivity Types")
        print("=" * 21)
        print("1. Education")
        print("2. Recreational")
        print("3. Social")
        print("4. Charity")
        print("5. Cooking")
        print("6. Relaxation")
        print("7. Busywork")
        print("8. Return to menu")

    
        #standarizing input for API
        act_type = input("What kind of activity would you like to look for? (type the activity): ").strip().lower()
        #return to main menu
        if act_type == 'return to main menu' or act_type == '8':
            return
        #if input is not listed, run again
        if act_type not in types:
            print("Please choose one of the menu types, be careful of spelling!")
            continue

        break
        #fetch input from api
    response = requests.get(f"https://bored-api.appbrewery.com/filter?type={act_type}")
            # 2. Parse the JSON response  
    if response.status_code == 200: 
        data = response.json()
        if not data:
            print("No activities found")
            return
        #make it a random response
        random_act = random.choice(data)
        # 3. Print the activity and type nicely
        print(f"==========Here's a {act_type.capitalize()} Activity:============")
        print("Activity: ", random_act['activity'])
        print("Type:", random_act['type'])
        print("Participants:", random_act['participants'])

        save_favorite_activity(random_act)
    #shows error if error and returns to main menu
    else: 
        print(f"Error: {response.status_code}")
        return
            # YOUR CODE HERE
            # 1. Show the user available types
            # 2. Get their choice
            # 3. Make API request with type parameter
            # 4. Display the result

def get_activity_by_participants():
    """
    Get activity suggestions based on number of participants
    
    API: https://bored-api.appbrewery.com/filter?participants={number}
    """

    while True: 
        try:
            #get the # of participants between 1-8, run until vailid # is entered, breaks out of loop if so
            people = int(input("How many participants do you have? Please enter a number 1-8: ").strip())

            if people <= 0 or people > 8:
                print("That is not an option, please select within the range provided")
                continue
            break

        except ValueError:
                print("This is not a number, please try again")
                continue
        
    #fetch from API
    response = requests.get(f"https://bored-api.appbrewery.com/filter?participants={people}")
            # 2. Parse the JSON response  
    if response.status_code == 200: 
        data = response.json()
     
        #make it a random response
        random_act = random.choice(data)
        # 3. Print the activity and type nicely
        print(f"==========Here's an Activity for {people} Particpant/s:============")
        print("Activity: ", random_act['activity'])
        print("Type:", random_act['type'])
        print("Participants:", random_act['participants'])

        save_favorite_activity(random_act)

    else:
        print(f"Error: {response.status_code}")
        return
    # YOUR CODE HERE
    # 1. Ask user how many participants
    # 2. Make API request with participants parameter
    # 3. Display the activity suggestion




    

main()