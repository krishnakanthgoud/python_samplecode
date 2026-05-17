import os

def list_folders(folder_path):
    try:
        files = os.listdir(folder_path)
        return files, None
    except FileNotFoundError :
          return None,  "error message"
    except ZeroDivisionError :
           return None, "second error message"
def main():
         folder_paths = input().split()
         for folder_path in folder_paths:
              files, error = list_folders(folder_path)
              if files:
                 print("the files of:",folder_path)
                 for file in files:
                  print(file)
              else:
                print (f"the files in {folder_path}: {error}")
main()

               
               
               
         