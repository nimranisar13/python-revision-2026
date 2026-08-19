import os
# specify the directory you want to list
#for geting all the directorys list write use forward slash : example is [directory_path = '/']

#for only check the list of folder in specific folder like bioinformatics_2026
directory_path = '/Bioinformatics_2026'

# list all directories and files in specific path

content = os.listdir(directory_path)

#print each file and directory name
for item in content:
      print(item)
