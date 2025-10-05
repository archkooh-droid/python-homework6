names = set()
name_user = input("Enter a name (or press Enter to finish): ").strip()
while name_user != "":
    if name_user in names:
        print("Existing name")
    else:
        print("New name:")
        names.add(name_user)
    name_user = input("Enter a name (or press Enter to finish): ").strip()
print("\nAll unique names:")
for n in names:
    print(n)
