#Opening a file
file=open("dummy.txt","r")
#Print the content of the file
print(file.read())
#Close the file
file.close()
#Read the first eight characters of the file
file=open("dummy.txt","r")
print("--------------------------------------------------------")
print(file.read())
file.close()
