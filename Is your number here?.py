list_of_no=[1,2,3,4,5,6,7,8,9,10]
search=int(input("What number are you looking for? "))
index=0
found=False

while index!=9:
    if list_of_no[index] == search:
        print("Number is found")
        found=True
        index=9
    else:
        index=index+1

if found==False:
    print("Your number isnt there.")