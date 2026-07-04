import os

# פונקציה לעזרה והצגת מספרי טלפון
def phoneHelf(city_name):
    Phone = {
        "Jerusalem": ["0556729842", "0556777597", "0548418596", "0533167680", "0534188380"],
        "Bnei Brak": ["0504120478", "0504137912", "0527165210", "029419585", "0548480652"],
        "Beit Shemesh": ["0583212778", "029999322", "0548412118", "0534162935", "0773322662"],
        "Elad": ["0565432343", "0507765432", "0772232121", "0556454323", "0556554343"],
        "Tiberias": ["025002411", "034565454", "029999322", "0548412118", "0527165210"],
        "Afula": ["0527120543", "0543238778", "0527165210", "029999322", "0504120478"]
    }
    phoneTemp = Phone.get(city_name, [])
    if phoneTemp:
        print("I arrange a class event for you. For more details, contact us:", phoneTemp)
    else:
        print("No catering contacts available for this city.")

# פונקציה לקריאת הקובץ
def to_read():
    try:
        if os.path.exists("file.txt"):
            with open("file.txt", "r", encoding="utf-8") as f:
                print("\n--- Current Reservations ---")
                print(f.read())
        else:
            print("No reservations file found yet.")
    except Exception as e:
        print("Error reading path:", e)

# פונקציה לתפיסת מקום באולם
def taking_up_space(city_name, date, name, city_dict):
    if city_name not in city_dict:
        return False
    
    halls = city_dict[city_name]
    for hall in halls:
        if hall["Hall"].lower() == name.lower():
            if date in hall["DateAvailable"]:
                name_use = input("Input your name: ").strip()
                
                # כתיבה לקבצים בסגנון append בטוח
                with open('file.txt', 'a', encoding='utf-8') as file, \
                     open('file2.txt', 'a', encoding='utf-8') as file2:
                    file.write(f"in hall {hall['Hall']}, in date {date}\n")
                    file2.write(f"Save for {name_use}, in hall {hall['Hall']}, in date {date}\n")
                
                print(f"Hello {name_use}, in hall {hall['Hall']}, in date {date} saved for you!")
                
                # הסרת התאריך מהרשימה כדי שלא יוזמן שוב
                hall["DateAvailable"].remove(date)
                
                phone = input("You want me to help you with the organization of your joy or with the catering? (yes/no): ").strip().lower()
                if phone == "yes":
                    print(f"~~~~~~~~~~~~~~~~~~~~~~~~~~\nMazel Tov {name_use}\nin hall: {hall['Hall']}\nin date: {date}\nyou have catering\n~~~~~~~~~~~~~~~~~~~~~~~~~~")
                    phoneHelf(city_name)
                else:
                    print(f"~~~~~~~~~~~~~~~~~~~~~~~~~~\nMazel Tov {name_use}\nin hall: {hall['Hall']}\nin date: {date}\n~~~~~~~~~~~~~~~~~~~~~~~~~~")
                return True
                
    print("Sorry, there is no available date in the hall and on the date you wanted.")
    whatTo = input("Enter what you want to change (hall / date / city) or 'exit': ").strip().lower()
    if whatTo == "date":
        new_date = input("Enter another date: ").strip()
        return taking_up_space(city_name, new_date, name, city_dict)
    elif whatTo == "hall":
        new_hall = input("Enter another hall name: ").strip()
        return taking_up_space(city_name, date, new_hall, city_dict)
    elif whatTo == "city":
        new_city = input("Input other city: ").strip()
        return CityCheck(new_city, city_dict)
    else:
        print("We respect your wish.")
        return False

# פונקציה ראשית לבדיקת עיר והצגת אולמות
def CityCheck(chosenCity, city_dict):
    chosenCity = chosenCity.strip()
    all_known_cities = ["Bnei Brak", "Jerusalem", "Lod", "Rehovot", "Beit Shemesh", "Elad", "Tiberias", "Zefat", "Afula", "Kiryat Shmona", "metula", "naaria", "Be'er Sheva", "Ashkelon", "Ashdod", "Arad", "Netivot", "Sderot", "Eilat"]

    if chosenCity in city_dict:
        halls = city_dict[chosenCity]
        if halls:
            print(f"\nAll Halls in {chosenCity}:")
            for hall in halls:
                print(f"- Hall Name: {hall['Hall']} | Available Dates: {hall['DateAvailable']}")
            
            want_to_close = input("Do you want to book a hall? (yes/no): ").strip().lower()
            if want_to_close == "yes":
                name = input("Enter the hall name: ").strip()
                useDate = input("Enter available date (DD/MM/YYYY): ").strip()
                taking_up_space(chosenCity, useDate, name, city_dict)
            else:
                print("Ok! Have a nice day.")
    else:
        if chosenCity not in all_known_cities:
            cityNew = input("The city is invalid. Enter the city again: ").strip()
            CityCheck(cityNew, city_dict)
        else:
            print("We did not find a hall in your city 🙁")
            if chosenCity in ["Kiryat Shmona", "metula", "Zefat", "naaria"]:
                print("You are too close to the northern front so there will be no events in your city 🙁")
                help_north = input("The nearest hall is in Tiberias. Want to check? (yes/no): ").strip().lower()
                if help_north == "yes":
                    CityCheck("Tiberias", city_dict)
            
            elif chosenCity in ["Lod", "Rehovot"]:
                other = input("The closest city to visit is Jerusalem. Want to check? (yes/no): ").strip().lower()
                if other == "yes":
                    CityCheck("Jerusalem", city_dict)
            
            elif chosenCity in ["Ashkelon", "Ashdod", "Arad", "Netivot", "Sderot", "Eilat"]:
                other = input("Due to the situation, events in the south will only take place in Beer Sheva. Want to check? (yes/no): ").strip().lower()
                if other == "yes":
                    CityCheck("Be'er Sheva", city_dict)