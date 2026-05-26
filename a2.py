Amount =int(input("Please Enter An Amount For Withdrawal: "))
note_500 = Amount//500
note_200 = (Amount%500)//200
note_100 = ((Amount%500)%200)//100
note_50 = (((Amount%500)%200)%100)//50
note_10 = ((((Amount%500)%200)%100)%50)//10
note_5 = (((((Amount%500)%200)%100)%50)%10)//5
note_1 = ((((((Amount%500)%200)%100)%50)%10)%5)//1



print("notes of 500 rupee" , note_500)
print("notes of 200 rupee" , note_200)
print("notes of 100 rupee" , note_100)
print("notes of 50 rupee" , note_50)
print("notes of 10 rupee" , note_10)
print("notes of 5 rupee" , note_5)
print("notes of 1 rupee" , note_1)