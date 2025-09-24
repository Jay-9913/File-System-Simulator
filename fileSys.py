from datetime import datetime

# a class representing a file (any file e.g note.txt) in the dir
class File:
    def __init__(self, name, content=""):
        self.name = name
        self.content = content

        # adding timestamps helping me keep track of when the file was created and modified
        self.created_at = datetime.now()
        self.modified_at = datetime.now()

    def size(self):                         #this is for a number of char like file size in bytes
        return len(self.content)


    def read(self):
        return self.content             #       reading the data inside the file

    def write(self, new_content, append=False):
        if append:
            self.content += new_content         #adding new data at the very end of the existing data. 
        else:
            self.content = new_content
            self.modified_at = datetime.now()

# creating a class that represents the Dir
class Directory:
    def __init__(self, name, parent=None) -> None: 
        self.name = name                 #                    name of the directory
        self.files = {}                  #                       a map(dict) to store file objects
        self.subdirs = {}                #                       another map for Dir objects
        self.parent = parent             #                          this is linked tp parent director (whichever)

    def add_file(self, file):
        self.files[file.name] = file 

    def add_subdir(self, subdir):
        subdir.parent = self                    #                     set the parent when adding
        self.subdirs[subdir.name] = subdir


class FileSystem:
    def __init__(self) -> None:
        self.root = Directory("root")     #                         starting point 
        self.current = self.root           #                    where I am now
    
    def get_path(self):
        parts = []
        temp = self.current
        while temp is not None:                 #                   CLIMB TO THE ROOT
            parts.insert(0, temp.name)          #                   (optional function)
            temp = temp.parent
        return "/" + "/".join(parts)
    
    def ls(self):
        # list all the files in the curr dir
        print(f"\nListing: {self.get_path()}:")
        for f in self.current.files:
            print(f"- {f}")
        for d in self.current.subdirs:
            print(f"[DIR] {d}")

    def cd(self, dirname):
        if dirname == "..":                          #  go back up one level
            if self.current.parent:                     #checking if it exists and then we can go back
                self.current = self.current.parent
            else:    
                print("Already at root, cannot go back") 
            return
        
        if dirname in self.current.subdirs:
            self.current = self.current.subdirs[dirname]
        else:
            print(f"No such dir: {dirname}")

    def create_file(self, name, content):
        if name in self.current.files:
            print(f"File '{name} already already exist...")

        else:
            new_file = File(name, content)
            self.current.add_file(new_file)
            print(f"File ' {name}' created successfully")
    
    def create_dir(self, name):
        if name in self.current.subdirs:
            print(f"Directory '{name}' already exists...")
        else:
            new_dir = Directory(name)
            self.current.add_subdir(new_dir)
            print(f"Directory '{name}' created.")

    def read_file(self, name):
        f = self.current.files.get(name)        #fetching the file from our file object
        if not f:
            print(f"No such file: {name}")
            return
        else:
            print(f.read())

    def write_file(self, name, content, append=False):
        f = self.current.files.get(name)
        if f:
            f.write(content, append=append)
            print(f"Updated '{name}'- size: {f.size()} bytes - modified: {f.modified_at} ")


fs = FileSystem()
# fs.create_dir("Documents")
# fs.cd("Documents")
# fs.create_file("Java.txt", "I love java programming")
# fs.ls()
# fs.read_file("Java.txt")
# fs.cd("..")
# fs.ls()


while True:
    print("File System: ")
    print("Choose operation from below: ")
    operations = ["1. Create DIR", "2. Create File","3. Read File", 
                  "4. Write File", "5. List Files", 
                  "6. Change DIR", "7. Exit"]
    for user_choice in operations:
        print(user_choice)

    user_input = input("Select from the menu:\n")

    if user_input == "7":
        print("Exiting the programm...")
        break

    elif user_input == "1":
        DIR = input("DIR: ")
        fs.create_dir(DIR)

    elif user_input == "2":
        file_name = input("File Name: ")
        file_content = input("File content: ")
        fs.create_file(file_name, file_content)

    elif user_input == "3":
        file_name = input("File: ")
        fs.read_file(file_name)

    elif user_input == "4":
        file_name = input("File name: ")
        new_content = input("new content: ")
        fs.write_file(file_name, new_content)

    elif user_input == "5":
        fs.ls()
        
    elif user_input == "6":
        dir_name = input("DIR: ")
        fs.cd(dir_name)
    
    else:
        print("Invaid choice...")
    





# fs.cd("Pictures")
# fs.create_dir("New Pictures")
# fs.cd("New Pictures")

# fs.ls()
# fs.cd("..")
# fs.ls()