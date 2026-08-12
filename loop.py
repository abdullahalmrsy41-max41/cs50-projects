def main():
     x = get_int("x: ")
     y = get_int("y: ")
     print(f"x+y= { x+y }")
def get_int(n):
     while True:
          try:
           return int(input(n))
          except:
              pass
main()
