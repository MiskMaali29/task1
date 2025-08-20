
name = input("Enter your name :")
note = input("Enter your note :")

with open('file.txt' , "a") as f :
  f.write(f"Name: {name} \n Note: {note}\n\n\n")
with open("file.txt" , "r") as f:
  print(f.read())
