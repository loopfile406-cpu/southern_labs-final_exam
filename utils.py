# Author : Nhlanhla Radebe

def calculate_grade(score):
    ''' This function takes in an int or floating point score value and returns its string grade score
         param: score
         return: string grade
    '''
    if score > 0 and score <= 100 :
        if score >= 75 :
            return 'Distinction'
        elif score >=50 :
            return 'Pass'
        else:
            return 'Fail'
    else:
        return 'invalid Score'



def sum_even_in_range(start, end):
    ''' the function accepts two integers, and uses a for loop , modulus to return the sum of all even numbers between start and end'''
    sum_of_even = 0
    for i in range(start, end + 1):
        if i % 2 ==0 :
            sum_of_even += i

    return sum_of_even



def countdown_with_skip(start_num, skip_num):
    '''the function accepts two positive integers and returns the total count of numbers that are printed , making use of while loop, continue and break statements'''
    i = start_num
    count_of_num =0
    while i > 0:
        if i == skip_num :
            continue
        elif i ==0:
            break
        else:
            print(i)
            count_of_num +=1
            i -=1
    return count_of_num


if __name__ == "__main__":
    grade = calculate_grade(60)
    sum_even = sum_even_in_range(1, 10)
    coutnt = countdown_with_skip(4, 2)
    


            

