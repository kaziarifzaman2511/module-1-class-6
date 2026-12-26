Day = input("What is the day today? : ").strip().capitalize()
Weather = input("What is the weather right now? sunny/rainy/cloudy : ").strip().lower()
Homework = input("Have you completed your homework? yes/no : ").strip().lower()
if Day in ("Friday", "Saturday") :
    print("Enjoy your holiday!")
elif Day == "Thursday" :
    print("It is the middle of the week.")
elif Day == "Sunday" :
    print("The week has just begun.")
else :
    print("It is a regular school day!")
if Weather == "sunny" and Homework != "no" :
    print("You can go to the park!")
if Weather == "rainy" or Weather == "cloudy" :
   print("Tip : Carry an umbrella.")
if not Homework == "yes" :
    print("Finish your homework.")
if Weather == "rainy" and Homework != "yes" :
    print("Day tip : Stay home & finish your homework.")
else :
    print("Have a wonderful day!")
print("Plan Completed!") 
