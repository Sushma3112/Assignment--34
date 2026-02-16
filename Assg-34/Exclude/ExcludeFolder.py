"""
4.Exclude Files/Folders

* Ignore:
	.temp,.log.exe
	. or user-defined extensions
"""

import hashlib
import os
import zipfile
import sys
import schedule



def FindDuplicate(DirectoryName ,extensions):
    Ret = False

    Ret = os.path.exists(DirectoryName)

    if(Ret == False):
        print("There is no such directory")
        return
    
    Ret = os.path.isdir(DirectoryName)

    if(Ret == False):
        print("It is not a directory")
        return
    
   
    

    for FolderName, SubFolderName, Filename in os.walk(DirectoryName):
        
            for fname in Filename:
                if(not fname.lower().endswith(extensions)):
                    print(fname)
                    #fname = os.path.join(FolderName,fname)

def main():
    
    
    Border = "-"*50
    print(Border)
    print("--------- logging System ----------")
    print(Border)

    
    
    # python Demo.py 5 Data
    if(len(sys.argv) != 3):
        print("Inside projects logic")
        print("Time interval : ",sys.argv[1])
        print("first name : ",sys.argv[2])
       
    extensions = tuple(sys.argv[2].lower().split(","))
        
    FindDuplicate(sys.argv[1],extensions)
        #sendReport()

        # Apply the schedular
        #schedule.every(int(sys.argv[1])).minutes.do(sendReport,sys.argv[2])

    print(Border)
    print("Email Backup started succesfully")
    print("Time interval in minutes: ",sys.argv[1])
    print("Press Ctrl + C to stop the execution")
    print(Border)

        # Wait till abort
        #while True:
         #   schedule.run_pending()
         #   time.sleep(1)

    
    print(Border)
    print("--------- Thank you for using our script ---------")
    print(Border)
    
    
if __name__ == "__main__":
    main()