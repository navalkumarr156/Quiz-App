# Qiuz mania

print("Quiz: General--->Science---->Math")


General = {
    "What is the capital of France? ": "paris",
    "What is 5 + 7? ": "12",
    "What is the color of the sky? ": "blue",
    "How many continents are there in the world? " : "7",
    "Which day comes after Friday? ": "saturday",
    "Which country is called the 'Land of the Rising Sun'? ": "japan",
    "Which is the smallest planet in our Solar System? ": "mercury",
    "Who invented the telephone? " : "alexandar graham bell",
    "In which year did India gain independence? " : "1947"
}

Science = {
    "How many planets are there in our Solar System? " : "8",
    "Which gas do humans need to breathe to survive? ": "oxygen",
    "What is the boiling point of water (at sea level)? ": "100 c",
    "Which part of the plant makes food? ": "leaf",
    "Which animal is called the 'King of the Jungle'? ": "lion",
    "Which planet is known as the 'Red Planet'? ": "mars",
    "What is the hardest natural substance on Earth? ": "diamond",
    "Which vitamin is produced in the body when exposed to sunlight? ": "vitamin d",
    "What is the chemical symbol of Gold? ": "au",
    "Who is known as the 'Father of Computers'? ": "charles babbage"
}

Math = {
    "What is 10 × 2? ": "20",
    "Half of 100 is? ": "50",
    "What is 15 – 6? ": "9",
    "How many sides does a triangle have? ": "3",
    "The square root of 144 is? ": "12",
    "If a train travels 60 km in 1 hour, how far will it go in 3 hours? ": "180 km",
    "A leap year has how many days? ": "366",
    "What is 25% of 200? ": "50",
    "Which number is a prime: 29 or 30? ": "29"
}

score = 0
points = 0
remark = 0
    
print("General Questions.")
for q, ans in General.items():
    user_ans = input(q).lower()
    if user_ans == ans:
        score += 1
        print(f"Your score: {score}/{len(General)}")
    

print("Science Questions.")
for q, ans in Science.items():
    user_ans = input(q).lower()
    if user_ans == ans:
        points += 1
        print(f"Your score: {points}/{len(Science)}")


print("Math Questions.")
for q, ans in Math.items():
    user_ans = input(q).lower()
    if user_ans == ans:
        remark += 1
        print(f"Your score: {remark}/{len(Math)}")
    