#---Even or Odd Checker---

def menu():
    while True:
        print("\033[93m---Even or Odd Checker---\033[0m")
        print("\033[94m1 - Checking a number\033[0m")
        print("\033[95m2 - Multiple number checking/statistics\033[0m")
        print('0 - Exit')
        choice=int(input(''))
        if choice >= 0 and choice <= 2:
            if choice == 0:
                break
            elif choice == 1:
                normal()
            elif choice == 2:
                Multiple()
            elif choice == 0:
                break

def normal():
    while True:
        print("\033[94m---Checking a number---\033[0m")
        x=int(input('Enter a number'))
        if x %2==0:
            print("\033[92mThe number is even\033[0m")
            a=input('Continue or quit (c/q)')
        elif x %2==1:
            print("\033[91mThe number is odd\033[0m")
            a=input('Continue or quit (c/q)')

        if a == 'c':
            normal()
        elif a == 'q':
            menu()
        while a not in ['c', 'q']:
            a=input('Continue or quit (c/q)')

def Multiple():
    while True:
        numbers=[]
        print("\033[95m---Multiple number checking/statistics---\033[0m")
        y=int(input('How many numbers do you want to check:'))
        for i in range(y):
            number=int(input(f'Enter the {i+1}. number:'))
            numbers.append(number)

        average=round(sum(numbers) / len(numbers), 2)

        even=[]
        odd=[]
        for number in numbers:
            if number %2==0:
                even.append(number)
            elif number %2==1:
                odd.append(number)
                
        print('Numbers:', sorted(numbers))
        print('----statistics----')
        print(f'The largest number: {max(numbers)}')
        print(f'The smallest number: {min(numbers)}')
        print(f'Average: {average}')
        print(f'Even numbers: {even}')
        print(f'Odd numbers: {odd}')
        a=input('Continue or quit (c/q)')

        if a == 'c':
            Multiple()
        elif a == 'q':
            menu()
        while a not in ['c', 'q']:
            a=input('Continue or quit (c/q)')

menu()