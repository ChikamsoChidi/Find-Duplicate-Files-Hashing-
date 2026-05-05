import os, hashlib

duplicates = {}
hash_dict = {}

# Define the hash function
def hash (file_path):
    try: # Check if the file can be converted
        with open (file_path, "rb") as f:
            file_size = os.fstat(f.fileno()).st_size
            threshold = 300  * 1024 # 300KB threshold 
            if file_size < threshold:
                file_bytes = f.read()
                hash = hashlib.md5()
                hash.update(file_bytes)
            else:
                file_bytes = f.read(threshold)
                hash = hashlib.md5()
                hash.update(file_bytes) # If the file is larger than the threshold, only read the first 300KB and hash it. 
            return hash.hexdigest()
    except Exception as e: # Get why the file cannot be hashed
        print(f"File error: File was not hashed due to {e}")

# Define the comparison algorithm
def is_duplicate (hashed, file_path, hash_dict):
    if hashed in hash_dict.keys(): # Check if the hash already exists
        if hashed not in duplicates: # If the hash isn't in the duplicates, create a list and append the hash into it
            duplicates[hashed] = []
        duplicates[hashed].append(file_path)
    else:
        hash_dict[hashed] = file_path # If the file isn't in the dictionary, add it

# Get the list of files and folders in this directory 
def files_folders (path):
        dir = {
            "files":[],
            "folders":[]
        }
        with os.scandir(path) as entries:
            for entry in entries:
                if entry.is_file():
                    dir["files"].append(entry.name)
                elif entry.is_dir():
                    dir["folders"].append(entry.name)
                else:
                    print(f"{entry.name} is not a folder or a file. Data inconclusive.")
        return dir


# Main function to run the program
def main (path):
    # Get all the files and folders in that path
    all_files_folders = files_folders(path)
    all_files = all_files_folders["files"]
    all_folders = all_files_folders["folders"]
    for file in all_files: # add all the hashes into the hash dictionary while checking for duplicacy
        print("Hashing file: " + path + "\\" + file)
        file_hash = hash(path + "\\" + file)
        is_duplicate(file_hash, path + "\\" + file, hash_dict)
    if all_folders:
        for folder in all_folders:
            print ("Entering folder: " + folder)
            main(path + "\\" + folder)
    
if __name__ == "__main__":
    try:
        path = input("Enter the path to the directory you want to check for duplicates: ")
        main(path)
        print("Duplicate files: ")
        for key in duplicates.keys():
            print(duplicates[key])
    except Exception as e:
        print("An error occurred: ", e)