from time import sleep
print("Hello World!")
asked_time = float(input("Delay: "))
user_input = input("Input: ")
for i in user_input:
    sleep(asked_time)
    print(i, end="")