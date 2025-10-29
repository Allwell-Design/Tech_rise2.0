import time
def get_list(list_name):
   """Get inputs for a list until user is through."""
   my_list = []
   while True:
      item = input(f"Enter item for{list_name}:")
      my_list.append(item)
      if input("Are you through? (yes/no):").lower()=='yes':
       break
       return my_list
def main():
         list1 = get_list("list1")
         list2 = get_list("list2")
         if len(list1) != len(list2):
            print("Lengths of lists don't match")
         else:
            print("Lengths match. Proceeding")
            for _ in range(3):
             print('.')
            time.sleep(1)
            my_dict = dict(zip(list1, list2))
            print("\nCreated Dictionary:")
         print(my_dict)