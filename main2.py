#Print the first line
file=open("dummy.txt", "r")
print(file.readline())
file.close()
#Priny the 1st three sentences in the file
file=open("dummy.txt", "r")
print("-----------------------")
print(file.readline())
print(file.readline())
print(file.readline())
file.close()
#Looping through the lines in a file
file=open("dummy.txt", "r")
print("-----------------")
for line in file:
    print(line)
file.close()