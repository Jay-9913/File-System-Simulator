# 🗂️ Python File System Simulator

This project is a simple **command-line file system simulator** written in Python. 
It allows you to create directories, create and read files, write content, navigate between folders, and list items just like in a real file system.

## 🚀 Features

* Create directories and files
* Read and write file contents
* Navigate between directories (`cd`)
* List files and directories (`ls`)
* Track file size and modification time


## 💾 Usage

When you run the program, you’ll see a menu like this:

```
File System:
Choose operation from below:
1. Create DIR
2. Create File
3. Read File
4. Write File
5. List Files
6. Change DIR
7. Exit
```

### Example session:

1. Create a directory:

   ```
   Select from the menu:
   1
   DIR: Documents
   Directory 'Documents' created.
   ```

2. Move into that directory:

   ```
   Select from the menu:
   6
   DIR: Documents
   ```

3. Create a file:

   ```
   Select from the menu:
   2
   File Name: notes.txt
   File content: Python is awesome!
   File 'notes.txt' created successfully
   ```

4. Read the file:

   ```
   Select from the menu:
   3
   File: notes.txt
   Python is awesome!
   ```

5. List files:

   ```
   Select from the menu:
   5
   Listing: /root/Documents:
   - notes.txt
   ```

---

## 📌 Notes

* Use `6` → `..` to go **back one directory**.
* File sizes are measured as the number of characters in the file.
* Modification time updates whenever you overwrite file content.

---

## 📜 License

This project is for learning purposes. Feel free to fork and extend it.
