# Author: Nhlanhla Radebe

PASS_MARK = 50

student_records = { 'Thabo': 70,
                   'Lisaa': 23,
                   'Argusto': 80,
                   'Nthabie': 10
                   }

def main():
    while True:
        user_value = input('press  \'s\' for continue and \'q\' to exit: ')
        if user_value == 's':
            print("""1. Add or Update Student Score
            2. Search Student Record
            3. Display Full Class Report
            4. Rmove Student Record
            5. Exit""")
             
            user_input = int(input( 'press any number you wish to access 1- 5: '))
            if user_iput >=5 or user_input >= 1:
                if user_input == 1:
                    print('You may add')
                elif user_input == 2:
                    print('You may search')
                elif user_input == 3 :
                    print(student_records)
                elif user_input == 4:
                    print('Remove student Record')
                else:
                    print('Exit')
            else:
                print('number invalid'

        elif user_value == 'q':
            break




if __name__ == '__main__':
    main()





student_name= input('Enter student name:')
stduent_score =int(input('Enter score(0-100): ')

while true:
    stduent_score =int(input('Enter score(0-100): ')
    if score > 0 and score < 0:
        break

student_records.update({'Thabo':60})
print(student_records)



        
