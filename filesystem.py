# filesystem.py

class FileSystem:
    def __init__(self):
        self.files = {} 

    def create_file(self, filename):
        if filename in self.files:
            print(f"Error: {filename} already exists.")
        else:
            self.files[filename] = ""
            print(f"File '{filename}' created.")

    def write_file(self, filename, content):
        if filename not in self.files:
            print(f"Error: {filename} not found.")
        else:
            self.files[filename] = content
            print(f"Written to '{filename}'.")

    def read_file(self, filename):
        if filename not in self.files:
            print(f"Error: {filename} not found.")
        else:
            print(self.files[filename])

    def delete_file(self, filename):
        if filename in self.files:
            del self.files[filename]
            print(f"File '{filename}' deleted.")
        else:
            print(f"Error: {filename} not found.")

    def list_files(self):
        if not self.files:
            print("No files in system.")
        else:
            for filename in self.files.keys():
                print(filename)
