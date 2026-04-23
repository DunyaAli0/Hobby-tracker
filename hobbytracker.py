hobbies = []

def new_hobby():
    print("\n")
    hobbbyname = input("enter the name of the hobby: ")
    print("*" * 20)
    print(f"{hobbbyname} has now been added")
    print("*" * 20)
    hobby = {
        "name": hobbbyname,
        "fields": [],
        "entries": []
    }
    print(f"what would you like to track for your {hobbbyname} hobby")
    while True:
        print("*" * 20)
        hobbyinfo_name = str(input("title for filed or e if you are done: "))
        if hobbyinfo_name == "e":
            break
        print("*" * 20)
        print("what is the type?")
        print("1)word ")
        print("2)whole number ")
        print("3)decimal number ")
        print("4)True or False ")
        hobbyinfo_type = int(input("enter the number you want to save it for: "))
        while hobbyinfo_type <=0 or hobbyinfo_type >= 5:
            print("*" * 20)
            print("these are the only types")
            print("1)word ")
            print("2)whole number ")
            print("3)decimal number ")
            print("4)True or False ")
            hobbyinfo_type = int(input("enter the number you want to save it for: "))
        type_map = {1: "word", 2: "whole number", 3: "decimal point", 4: "true/false"}
        
        # Add field to the hobby
        hobby["fields"].append({
            "name": hobbyinfo_name,
            "type": type_map[hobbyinfo_type]
        })
        
        print(f"**Added field: {hobbyinfo_name} ({type_map[hobbyinfo_type]})")
    hobbies.append(hobby)
    print(f"\n{hobbbyname} has been created with {len(hobby['fields'])} tracking fields!")
    return hobby

def see_hobbies():
    if len(hobbies) == 0:
        print("\n no hobbies yet ")
        return
    print("\n")
    print("*" * 20)
    print("your hobbies")
    print("*" * 20)
    for i, hobby in enumerate(hobbies, 1):
        print(f"{i}) {hobby['name']}")
        print("Tracking:")
        for n in hobby['fields']:
            print(f"    -{n['name']} ({n['type']})")
        print(f"    {len(hobby['entries'])} have been logged")
        print("\n")

def info_hobby():
    if len(hobbies) == 0:
        print("\nno hobbies yet ")
        return
    print("\nwhat hobby info do you want to see?")
    for i, hobby in enumerate(hobbies, 1):
        print(f"{i}) {hobby['name']}")
    
    while True:
        user_input = input("enter hobby number: ")
        
        # Check if input is a number
        if user_input.isdigit():
            user_ch = int(user_input)
            if 1 <= user_ch <= len(hobbies):
                break  # Valid input, exit the loop
            else:
                print(f"please enter a number between 1 and {len(hobbies)}")
        else:
            print("please enter a valid number")
    
    # Display the hobby info
    selected_hobby = hobbies[user_ch - 1]
    if len(selected_hobby['entries']) == 0:
        print(f"\n{selected_hobby['name']} has no entries")
    else:
        for i, entry in enumerate(selected_hobby['entries'], 1):
            print(f"\nEntry #{i}:")
            for field_name, value in entry.items():
                print(f"  {field_name}: {value}")

def add_info_hobby():
    if len(hobbies) == 0:
        print("\nno hobbies yet ")
        return
    print("which hobby would you like to add info for?")
    for i, hobby in enumerate(hobbies, 1):
        print(f"{i}) {hobby['name']}")    
    while True:
        user_input = input("enter hobby number: ")
        
        # Check if input is a valid number
        if user_input.isdigit():
            user_ch = int(user_input)
            if 1 <= user_ch <= len(hobbies):
                hobby = hobbies[user_ch - 1]
                print(f"\nadding entry to {hobby['name']}")
                entry = {}
                
                for field in hobby['fields']:
                    field_name = field['name']
                    field_type = field['type']
                    
                    # Prompt user based on field type
                    if field_type == "word":
                        value = input(f"  enter {field_name}: ")
                    elif field_type == "whole number":
                        while True:
                            try:
                                value = int(input(f"  enter {field_name}: "))
                                break
                            except ValueError:
                                print("    please enter a whole number")
                    elif field_type == "decimal point":
                        while True:
                            try:
                                value = float(input(f"  enter {field_name}: "))
                                break
                            except ValueError:
                                print("    please enter a number")
                    elif field_type == "true/false":
                        while True:
                            value = input(f"  enter {field_name} (true/false): ")
                            if value.lower() in ['true', 'false']:
                                value = value.lower() == 'true'
                                break
                            else:
                                print("    please enter true or false")
                    
                    entry[field_name] = value
                
                hobby['entries'].append(entry)
                print(f"\nentry added to {hobby['name']}!\n")
                break  # Exit the loop after successful entry
            else:
                print(f"please enter a number between 1 and {len(hobbies)}")
        else:
            print("please enter a valid number")

def delete_hobby():
    if len(hobbies) == 0:
        print("\nno hobbies to delete ")
        return
    
    print("\nwhich hobby would you like to delete?")
    for i, hobby in enumerate(hobbies, 1):
        print(f"{i}) {hobby['name']}")  # Fixed: hobby['name'] not hobbies['name']
    
    while True:
        user_input = input("enter the number or e if dont want to delete anymore: ")
        if user_input == 'e':
            break
        if user_input.isdigit():
            user_ch = int(user_input)
            if 1 <= user_ch <= len(hobbies):
                removed = hobbies.pop(user_ch - 1)
                print(f"'{removed['name']}' has been removed")
                break  # Exit the loop after successful deletion
            else:
                print(f"please enter a number between 1 and {len(hobbies)}")
        else:
            print("please enter a valid number")

def delete_info_hobby():
    if len(hobbies) == 0:
        print("\nyou have no hobbies yet. add one first!")
        return
    
    print("\nwhich hobby would you like to delete an entry from?")
    for i, hobby in enumerate(hobbies, 1):
        print(f"{i}) {hobby['name']}")
    while True:
        user_input = input("enter the number or e if dont want to delete anymore: ")
        if user_input == 'e':
            break
        if user_input.isdigit():
            user_ch = int(user_input)
            if 1 <=user_ch <=len(hobbies):
                hobby = hobbies[user_ch - 1]
                if len(hobby['entries']) == 0:
                    print(f"\nno info to delte for the hobby {hobby['name']}")
                    break
                print(f"\nwhich entry would you like to delete from {hobby['name']}?")
                for i,entry in enumerate(hobby['entries'],1):
                    preview = []
                    for field_name, value in list(entry.items())[:2]:
                        preview.append(f"{field_name}: {value}")
                    print(f"{i}) {','.join(preview)}...")
                while True:
                    entry_input = input("enter entry number: ")
                    if entry_input.isdigit():
                        entry_ch = int(entry_input)
                        if 1 <= entry_ch <= len(hobby['entries']):
                            removed = hobby['entries'].pop(entry_ch - 1)
                            print(f"\nentry has been deleted from {hobby['name']}!")
                            break
                        else:
                            print(f"enter a number between 1 and {len(hobby['entries'])}")
                    else:
                        print("please enter a valid number")
                break
            else:
                print(f"please enter a number between 1 and {len(hobbies)}")
        else:
            print("please enter a vaild number")

#users name
user_name = input("enter your name: ")
print(f"hello {user_name} and welcome to hobby tracker!\n")

#main menu for hobby tracker
while True:
    print("*" * 20)
    print("offical tracker menu")
    print("*" * 20)
    print("1)add new hobby ")
    print("2)see hobbies")
    print("3)see info to hobby ")
    print("4)add info to hobby ")
    print("5)delete a hobby")
    print("6)delete a hobby entry")
    print("7)quit")
    usermenu_op = int(input("enter what you want to see: "))

    while(usermenu_op <=0) or (usermenu_op >=8):
        print("\n")
        print("*" * 20)
        print("enter a valid number ")
        print("*" * 20)
        print("1)add new hobby ")
        print("2)see hobbies")
        print("3)see info to hobby ")
        print("4)add info to hobby ")
        print("5)delete a hobby")
        print("6)delete a hobby entry")
        print("7)quit")
        usermenu_op = int(input("enter what you want to see: "))

    if usermenu_op == 1:
        new_hobby()
    elif usermenu_op == 2:
        see_hobbies()
    elif usermenu_op == 3:
        info_hobby()
    elif usermenu_op == 4:    
        add_info_hobby()
    elif usermenu_op == 5:
        delete_hobby()
    elif usermenu_op == 6:
        delete_info_hobby()
    else:
        break



#AI usage
#I used AI to help me understand the the way I will collect the data from the user. In which and explained to me that 
#I should use a list, dictionary list format. Everything will be saved in a big list, 
# but each element of the list will be able to have a dictionary, but also a list
#I also used AI to help me with any of the mistakes that I could not solve and any errors in my code
# the AI assistant that I used is deep seek I only asked for help for the things that I listed above. 
# The only thing I did not take from the AI was the inspiration to how it would look like and also the creativity that it gave