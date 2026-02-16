import os
def main():
    DirectoryName = input("Enter the name of directory:")

    print("Contents of the directory are:")

    for FolderName,SubFolderName,FileName in os.walk(DirectoryName):
        print("Folder name:",FolderName)

        for Subf in SubFolderName:        # two loop o/p SubFolderName SubFolderName
            print("SubFolderName:",Subf)

        for fname in FileName:      # 5 times
            print("FileName:",fname)    
    
if __name__ == "__main__":
    main()