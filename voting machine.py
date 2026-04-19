candidates=["David","Jais","Sila"]
votes={"David":0,"Jais":0,"Sila":0}

voted_users=[]


while True:
    print("1.vote")
    print("2.view result")
    print("3.exit")
    choice = input("Enter your choice:")


    if choice=="1":
       user = input("enter in your name:")
       if user in voted_users:
           print("you already voted!")
       else:   
           print("candidates:")


           for i in range(len(candidates)):
               print(i+1,candidates[i])
           selected =int(input("selected candidate number:"))
       if 1 <=selected<=len(candidates):
         selected_candidate=candidates[selected-1]
         votes[selected_candidate]+=1
         voted_users.append(user)
         print("vote successfull") 
       else:
           print("invalid choice!")


    elif choice =="2":
      print("\nvoting result:")
      for candidates in candidates:
           print(candidates,":",votes[candidates])


    elif choice=="3":
     print("exiting program...")
    break

else:
    print("invalid option!")