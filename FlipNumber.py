def flipnum(n):
    if (n // 10 == 0):
        return n

    last_digit = n % 10
    rest = flipnum(n // 10)

    return last_digit * pow(10 , len(str(rest))) + rest

print("the Flip Number of 123 is : " , flipnum(123)) 
print("the Flip Number of 853 is : " , flipnum(853)) 

guess=int(input("Enter the flip number of 603 :"))

print("your Guess : " , guess)
print("The Flipnum of 603 :" , flipnum(603))
 