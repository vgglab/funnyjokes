import random

programming_jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "99 little bugs in the code, 99 bugs in the code… take one down, patch it around, 127 bugs in the code!",
    "There are only 10 types of people in the world: those who understand binary and those who don’t."
]

general_jokes = [
    "Why don’t skeletons fight each other? Because they don’t have the guts!",
    "I told my wife she was drawing her eyebrows too high. She looked surprised."
]

hindi_jokes = [
    "Masterji: Tum exam me late kyun aaye? 😠 Student: Sir, sapne me exam de raha tha, usme late ho gaya!",
    "Ek aadmi doctor ke paas gaya: Doctor saab, mujhe bhoolne ki bimaari hai. Doctor: Kab se? Aadmi: Kab se kya?"
]

def get_joke(category="general"):
    if category == "programming":
        return random.choice(programming_jokes)
    elif category == "hindi":
        return random.choice(hindi_jokes)
    else:
        return random.choice(general_jokes)
