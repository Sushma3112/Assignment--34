"""
1.Logging System

*Create a Logs/folder
*Store
	Backup start time
	File copied
	Zip file name
	Errors(if any)
"""
import sys
import schedule
import os
import shutil
import time
import hashlib
import zipfile


def make_zip(folder):
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")

    zip_name = folder + "_" +timestamp+ ".zip"

    zobj = zipfile.ZipFile(zip_name,"w",zipfile.ZIP_DEFLATED)

    for root,dirs,files in os.walk(folder):
        for file in files:
            full_path = os.path.join(root,file)
            relative_path=os.path.relpath(full_path,folder)

            zobj.write(full_path,relative_path)
    
    zobj.close()

    return zip_name



def CreateLog(Destination):

    Border = "_"*50
    Ret = False

    Ret = os.path.exists(Destination)
    if Ret == True:
        Ret = os.path.isdir(Destination)
        if Ret == False:
            print("Unable to create log")
     
            return
    else:
       os.mkdir(Destination)
        

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    logFile=os.path.join(Destination,"System%s.log"%timestamp)
    
    return logFile

def CalculateChecksum(path):

    hobj = hashlib.md5()

    fobj = open(path,"rb")

    while True:
        Data = fobj.read(1024)
        if not Data:
            break
        else:
            hobj.update(Data)
        
    fobj.close()
    return hobj.hexdigest()




def BackupFolder(Source,Destination):
    
    logFile= CreateLog("Logs")
    copied_file=[]
    print("Createing the Bckup folder for backup process")

    os.makedirs(Destination,exist_ok=True)

    fobj = open(logFile,"w")

    fobj.write("start time:%s %%\n"% time.ctime())


    for root ,dirs,files in os.walk(Source):
        for file in files:
            src_path = os.path.join(root,file)

            relative_path = os.path.join(src_path,Source)

            desk_path = os.path.join(Destination,relative_path)


            os.makedirs(os.path.dirname(desk_path),exist_ok=True)
            try:
                if not os.path.exists(desk_path) or (CalculateChecksum(src_path))!=(CalculateChecksum(desk_path)):
                    shutil.copy2(src_path,desk_path)
                    copied_file.append(relative_path)

                    fobj.write("Copied folder:%s %%\n"%relative_path)
            except FileNotFoundError:
                    print("No such file or directory")
        
        fobj.write("Copied file:%s %%\n"%len(copied_file))
        fobj.write("Backup Completed Successfully\n")

    
               

    return copied_file

def DirectoyBackupData(Destination="Data"):
    Border = "-"*50

    BackupName = "SystemBackup"

    files = BackupFolder(Destination,BackupName)

    zip_file = make_zip("Logs")

    
    print("Backup completed succesfully")
    print("Files copied : ",len(files))
    print("Zip file gets creatd : ",zip_file)
    

    
def main():

    Border = "-"*50
    print(Border)
    print("--------- logging System ----------")
    print(Border)

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This scipt is used to : ")
            print("1 : Takes auto backup at given time")
            print("2 : Backup only new and updated files")
            print("3 : Create an archive of the backup periodically")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Use the automation script as")
            print("ScriptName.py TimeInterval SourceDirectory")
            print("TimeInterval : The time in minutes for periodic scheduling")
            print("SourceDirectory : Name of directory to backed up")

        else:
            print("Unable to proceed as there is no such option")
            print("Please use --h or --u to get more details")
    
    # python Demo.py 5 Data
    elif(len(sys.argv) == 3):
        print("Inside projects logic")
        print("Time interval : ",sys.argv[1])
        print("Directory name : ",sys.argv[2])

        

        # Apply the schedular
        schedule.every(int(sys.argv[1])).minutes.do(DirectoyBackupData, sys.argv[2])

        print(Border)
        print("Data Sheild System started succesfully")
        print("Time interval in minutes: ",sys.argv[1])
        print("Press Ctrl + C to stop the execution")
        print(Border)

        # Wait till abort
        while True:
            schedule.run_pending()
            time.sleep(1)

    else:
        print("Invalid number of command line arguments")
        print("Unable to proceed as there is no such option")
        print("Please use --h or --u to get more details") 

    print(Border)
    print("--------- Thank you for using our script ---------")
    print(Border)
    
if __name__ == "__main__":
    main()