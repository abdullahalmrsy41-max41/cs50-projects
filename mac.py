import csv , collections
with open("favorite.csv","r") as file:
    read = csv.DictReader(file)
    counts =collections. Counter()
    for i in read:
        favor = i["proplem"]
        print (favor)
        counts[favor] +=1


for favor,i in counts.most_common():
      print(f"{favor}: {counts[favor]}")
