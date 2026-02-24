import random
head_count=0
tail_count=0
def show_menu():
    global head_count,tail_count
    while True:
        print("------MENU------")
        print("1.flip coin")
        print("2.view coin")
        print("3.reset counts")
        print("4.Exit")
        user_choice=int(input("Enter the choice you want to perform with:"))
        if user_choice==1:
            random_choice=random.randint(0,1)
            if random_choice==0:
                print("Heads!")
                head_count += 1
            else:
                print("Tails!")
                tail_count += 1
        elif user_choice==2:
            total_flips = head_count + tail_count
            if total_flips==0:
                print("No flips yet")
            else:
                print("Heads",head_count)
                print("Tails",tail_count)
                heads_percentage=(head_count/total_flips)*100
                tails_percentage=(tail_count/total_flips)*100
                print("Heads=",heads_percentage)
                print("Tails=",tails_percentage)
        elif user_choice==3:
            head_count=0
            tail_count=0
            print("counts resets")
            
           
        elif user_choice==4:
            print("🙏🏼🙏🏼🙏🏼🙏🏼🙏🏼 Thanks for playing")
            break


show_menu()

