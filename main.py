import housing
#import ML2

class ML2:
    def load_csv(path):
        print("ML2_load_csv")
    def proc_data(self):
        print("ML2_lproc_data")
    def show_data(self):       
        print("ML2_lshow_data")
    def __init__(self, path=""):
         if path != "":
             print(path)
    

class house(ML2):
   def load_csv(path):
      print (path)
   def proc_data(self):
      print ("house_data")
   def show_data(self):
      super().show_data()
   def __init__(self, path=""):
      super().__init__(path)
   def show_data(self,p):
       print(p)

def main():
   
   hr = house("test")
   #hr.show_data()
   hr.show_data("my data")  
   housing.show_data()
main()