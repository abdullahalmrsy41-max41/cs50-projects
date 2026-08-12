names = [{"name":"Ali","num":"012"},
         {"name":"Omar","num":"015"},
         {"name":"Ziad","num":"010"}]
name = input("Enter the name: ")
if name in names["name"]:
    print(f"found: { names["num"]}")



else:
    print("not found")
