
airports = {}
choice = ""
while choice != "3":
    choice = input("1-import a new airport 2-Fetch existing airport 3-Quit: ").strip()
    if choice == "1":
        icao = input("Enter ICAO: ").strip()
        name = input("Enter airport name: ").strip()
        airports[icao] = name
        print("Airport saved!")
    elif choice == "2":
        icao = input("Enter ICAO to fetch: ").strip()
        print(airports.get(icao, "Airport not found."))
    else :
        print("Goodbye!")

