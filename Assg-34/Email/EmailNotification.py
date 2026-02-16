"""
2.Email Notification

* Send an email after backup completion
*Attach:
	*Logfile
	Zip file name
"""
import os
import sys
import schedule
import time
from email.message import EmailMessage
import smtplib
import zipfile
import hashlib
import shutil

def Make_zip(folder):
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

def CreateLog(FolderName):
    Ret = False

    Ret = os.path.exists(FolderName)
    if(Ret == True):
        Ret == os.path.isdir(FolderName)

        if(Ret == False):
            print("Unable to create log")
            return
    else:
        os.mkdir(FolderName)

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    LogFile = os.path.join(FolderName,"Email%s.log"%timestamp)

    return LogFile
    #fobj = open(LogFile,"w")
    #print(LogFile)
def calculate_hash(path):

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

def BackupFiles(Source, Destination):

    logfile = CreateLog("Logs")
    copied_files = []

    print("Createing the Bckup folder for backup process")

    os.makedirs(Destination, exist_ok= True)
    fobj = open(logfile,"w")
    fobj.write("start time:%s %%\n"% time.ctime())


    for root, dirs, files in os.walk(Source):
        for file in files:
            src_path = os.path.join(root,file)

            relative = os.path.relpath(src_path,Source)
            dest_path = os.path.join(Destination, relative)

            os.makedirs(os.path.dirname(dest_path),exist_ok= True)
    
            # Copy the files if its new
            try:
                if((not os.path.exists(dest_path)) or (calculate_hash(src_path) != calculate_hash(dest_path))):
                    shutil.copy2(src_path, dest_path)
                    copied_files.append(relative)
                fobj.write("Copied folder:%s %%\n"%relative)
            except FileNotFoundError:
                 print("No such file or directory")

    fobj.write("Copied file:%s %%\n"%len(copied_files))
    fobj.write("Backup Completed Successfully\n")
    fobj.close()
    return logfile
   # return copied_files as list error file read time
def MarvellousDataShieldStart(Source = "Data"):
    Border = "-"*50
    
    BackupName = "MarvellousBackup"

    print(Border)
    print("Backup Process Started succesfully at : ",time.ctime())
    print(Border)

    logfile = BackupFiles(Source, BackupName)

    zip_file = Make_zip(BackupName)

    print(Border)
    print("Backup completed succesfully")
    print("Files copied : ",len(logfile))
    print("Zip file gets creatd : ",zip_file)
    print(Border)

    return logfile,zip_file

def SendingMail(sender,app_password,receiver,subject,body,logfile,zip_file):
    
    msg = EmailMessage()

    msg["from"] = sender
    msg["To"] = receiver
    msg["subject"] = subject
    msg.set_content(body)

    # log file 
    fobj= open(logfile, "rb") 
    file_data = fobj.read()
    file_name = os.path.basename(logfile)

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="octet-stream",
        filename=file_name
    )
      # zip file

    zobj = open(zip_file,"rb")
    file_data = zobj.read()
    file_name = os.path.basename(zip_file)

    msg.add_attachment(
        file_data,
        maintype ="application",
        subtype="octet-stream",
        filename = file_name
    )

    try:
        smtp = smtplib.SMTP_SSL("smtp.gmail.com",465)
        smtp.login(sender,app_password)
        smtp.send_message(msg)
        smtp.quit()
        
    except smtplib.SMTPAuthenticationError:
        print("Authentication failed. Use Gmail App Password.")
        
       
        return

    print("Mail sent successfully")
# sending process with attach log file
def sendReport():
   
   
    logfile,zip_file= MarvellousDataShieldStart(sys.argv[2])
    sender = "patiltestsushma@gmail.com"
    app_password = "wnah gkug zhdq onfr"
    receiver = "patiltestmahi@gmail.com"
    subject = "Test Mail from Python Script"
    body = "Jay Ganesh"

    SendingMail(sender,app_password,receiver,
                
                "Attach File Backup",
                "Please find attached system report.",
                logfile,
                zip_file
                )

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
        #sendReport()

        

        # Apply the schedular
        schedule.every(int(sys.argv[1])).minutes.do(sendReport,sys.argv[2])

        print(Border)
        print("Email Backup started succesfully")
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