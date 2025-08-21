# Day 1: Hello AI 🚀

# Step 1: Basic print
print("Hello AI! 🚀 My setup works.")

# Step 2: Show Python doing math (so we know it runs code, not just text)
x = 7
y = 3
print("7 + 3 =", x + y)

# Step 3: A tiny "AI flavor" - let Python decide something
import random

moods = ["curious 🤔", "excited 😃", "focused 🎯", "tired 😴"]
print("Today my AI feels:", random.choice(moods))

# Step 4: Wrap it in a function (good coding habit)
def greet_ai(name):
    return f"Hello {name}, welcome to the world of AI! 🌍"

print(greet_ai("Sohaib"))

# Step 5: Your first loop (AI "thinking" process)
for i in range(3):
    print("AI is learning... step", i+1)