import os
def list_paths():
    try:
         files = os.listdir()
         return files,None

    except FileNotFoundError :
       return None,"File not found"
def main () :
        list_paths1 = input() . split()
        for a in list_paths1 :
            files,error = list_paths()
            if files:
                for file in files:
                     print ("file")
            else :
             print ("the file not found :", {error})

main()
            