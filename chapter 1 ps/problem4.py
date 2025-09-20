import os

# Specify the directory path
directory = '/Video 53 - Project_NETFLIX CLONE'

try:
    # Get and print the contents of the directory
    contents = os.listdir(directory)
    for item in contents:
        print(item)
except FileNotFoundError:
    print(f"The directory {directory} does not exist.")
except PermissionError:
    print(f"Permission denied to access {directory}.")
