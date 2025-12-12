def save():
    code=input("course code:")
    title=input("Enter course title:")
    credit=input("enter the number of crdits:")
    file=open("course1.text","a")
    file.write(title)
    file.close()
    with open("course 1.csv","a")as file:
        file.write(f"{code},{title},{credit}\n")
        print("course saved successfully")
def read():
    print("________________________________")
    print(f"code\t\|Title\|credit")
    print("____________________________________")
    with open("course1.csv","r")as file:
        for line in file:
            code,title,credit,=line.strip().split(",")
            print(f"{code}\t|{title}\t|{credit}")
def main():
    print("________________________________________")
    print("welecume to the course management system")
    print("____________________________________________")
    while True:
        print("1. Add new course")
        print("2. view avaliable courses")
        print("3.exit")
        choice=input("enter your choice:")
        if choice=="1":
            save()
        elif choice=="2":
            read()
        elif choice=="3":
            print("exiting the program.Goodbye!")
            break
        else:
            print("invalid choice.please try again.")
if __name__=="__main__":
    main()
            
        
        


