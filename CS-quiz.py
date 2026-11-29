import time
global score
score = 0
pot = 0
sec1score = 0
sec2score = 0
pot1 = 0
def recall():
    print("""Today, you are someone looking for a job.
You have been given the opportunity to
apply for a storage designing company,
to be able to even get to the stage of
interviewing, you must first complete a
simple quiz on the structures, types
and overall use of storage devices.""")
    q1(score, pot)

def q1(score, pot):
    
    pot = pot + 5
    answer = input("What does RAM stand for? \n").lower()

    correct_words = ["access", "random", "memory"]
    user_words = answer.split()

    matches = 0
    for word in correct_words:
        if word in user_words:
            matches += 1

    if matches == 3 and answer.lower() == "random access memory":
        print("Great job!")
        score = score + 5
    elif matches == 3 and answer.lower() != "random access memory":
        print("Wrong order but right words!")
        score = score + 3
    elif matches == 2:
        print("Almost there!")
        score = score + 2
    elif matches == 1:
        print("You got one word correct.")
        score = score + 1
    else:
        print("Incorrect.")

    print("Current score:", score)
    
    q2(score, pot)


def q2(score, pot):
    pot = pot + 3
    
    answer = input("Does RAM or ROM play a part in Fetch, Decode, Execute cycle? \n")
    
    if answer.lower() == "ram":
        print("Great job")
        score = score + 3
    elif answer.lower() == "rom":
        print("Wrong one...")
    else:
        print("That wasn't even an option...")
        
    print("Current score:", score)
    q3(score, pot)
    
def q3(score, pot):
    
    pot = pot + 5
    answer = input("What does ROM stand for? \n").lower()

    correct_words = ["read", "only", "memory"]
    user_words = answer.split()

    matches = 0
    for word in correct_words:
        if word in user_words:
            matches += 1

    if matches == 3 and answer.lower() == "read only memory":
        print("Great job!")
        score = score + 5
    elif matches == 3 and answer.lower() != "read only memory":
        print("Wrong order but right words!")
        score = score + 3
    elif matches == 2:
        print("Almost there!")
        score = score + 2
    elif matches == 1:
        print("You got one word correct.")
        score = score + 1
    else:
        print("Incorrect.")

    print("Current score:", score)
    
    q4(score, pot)
    
def q4(score, pot):
    
    pot = pot + 5
    answer = input("What system does ROM hold that boots up the system? \n").lower()
    
    correct_words = ["basic", "input", "output", "system"]
    user_words = answer.split()

    matches = 0
    for word in correct_words:
        if word in user_words:
            matches += 1

    if matches == 4 and answer.lower() == "basic input output system" or answer.lower() == "bios" or answer.lower() == "basic input/output system":
        print("Great job!")
        score = score + 5
    elif matches == 4 and answer.lower() != "basic input output system" or matches == 4 and answer.lower() != "basic input/output system":
        print("Wrong order but right words!")
        score =  score + 3
    elif matches == 3:
        print("So close!")
        score = score + 3
    elif matches == 2:
        print("Almost there!")
        score = score + 2
    elif matches == 1:
        print("You got one word correct.")
        score = score + 1
    else:
        print("Incorrect.")

    print("Current score:", score)
    
    q5(score, pot)
    
def q5(score, pot):
    
    pot = pot + 3
    answer = input("What is RAM usually measure in? \n")
    
    if answer.lower() == "gb" or answer.lower() == "gigabytes":
        print("Great job")
        score = score + 3
    else:
        print("Incorrect")
        
    print("Current score:", score)
    q6(score, pot)

def q6(score, pot):
    
    pot = pot + 3
    answer = input("Which of RAM and ROM is non-volatile? \n")
    
    if answer.lower() == "rom":
        print("Great job")
        score = score + 3
    elif answer.lower() == "rom":
        print("Wrong one...")
    else:
        print("Incorrect")
        
    print("Current score:", score)
    q7(score, pot)

def q7(score, pot):
    
    pot = pot + 3
    answer = input("True or False: ROM is rewritable")
    if answer.lower() == "false":
        print("Good job!")
        score = score + 3
    elif answer.lower() == "true":
        print("You failed a 50/50 question!")
    else:
        print("Wrong")
        
    print("Current score:", score)
    sec(score, pot)


def sec(score, pot):
    
    print("Well done! You finished this section. Did you get a high enough score?")
    time.sleep(4)
    pot1 = pot
    req_score = pot*2/3
    so_close = pot/3
    if score >= req_score:
        print("Well done!!! You passed, onto secondary storage.")
    elif score >= so_close:
        ans = input("So close, want to try again?")
        if ans.lower() == "yes":
            q1()
        else:
            print("See you never")
    else:
        ans = input("Better luck next time, want to try again?")
        if ans.lower() == "yes":
            q1()
        else:
            print("See you never")
    sec1score=score
    score = 0
    pot = 0
    q8(score, pot)


def q8(score, pot):
    
    pot = pot + 3
    answer = input("True or False: Secondary storage is volatile? \n")
    if answer.lower() == "false":
        print("Good job!")
        score = score + 3
    elif answer.lower() == "true":
        print("You failed a 50/50 question!")
    else:
        print("Wrong")
    
    print("Current score:", score)
    q9(score, pot)
    
def q9(score, pot):
    
    pot = pot + 5
    answer = input("What are the three types of secondary storage? (p.s. use underscores for spaces in 2 word answers) \n").lower()

    correct_words = ["optical", "magnetic", "solid_state"]
    user_words = answer.split()

    matches = 0
    for word in correct_words:
        if word in user_words:
            matches += 1

    if matches == 2:
        print("Great job!")
        score = score + 5
    elif matches == 2:
        print("Almost there!")
        score = score + 2
    elif matches == 1:
        print("You got one word correct.")
        score = score + 1
    else:
        print("Incorrect.")

    print("Current score:", score)
    
    q10(score, pot)

def q10(score, pot):
    
    pot = pot + 3
    answer = input("What kind of secondary storage is a floppy disk? \n")
    if answer.lower() == "magnetic":
        print("Good job!")
        score = score + 3
    elif answer.lower() == "solid state" or answer.lower() == "optical":
        print("It was a 1 in 3!")
    else:
        print("Wrong")

    print("Current score:", score)
    q11(score, pot)

def q11(score, pot):
    
    pot = pot + 3
    answer = input("What kind of secondary storage is an SD card? \n")
    if answer.lower() == "solid state":
        print("Good job!")
        score = score + 3
    elif answer.lower() == "magnetic" or answer.lower() == "optical":
        print("It was a 1 in 3!")
    else:
        print("Wrong")
    
    print("Current score:", score)
    q12(score, pot)
    
def q12(score, pot):
    
    pot = pot + 3
    answer = input("What kind of secondary storage is a Blue Ray? \n")
    if answer.lower() == "optical":
        print("Good job!")
        score = score + 3
    elif answer.lower() == "magnetic" or answer.lower() == "solid state":
        print("It was a 1 in 3!")
    else:
        print("Wrong")
    
    print("Current score:", score)
    q13(score, pot)

def q13(score, pot):
    
    pot = pot + 3
    answer = input("Which type of secondary storage has the least capacity? \n")
    if answer.lower() == "optical":
        print("Good job!")
        score = score + 3
    elif answer.lower() == "magnetic" or answer.lower() == "solid state":
        print("It was a 1 in 3!")
    else:
        print("Wrong")
    
    print("Current score:", score)
    q14(score, pot)
    

def q14(score, pot):
    
    pot = pot + 3
    answer = input("""Harry is a photographer, and he has ventured into the jungle to take some
photographs of the wild animals in their natural habitats. Before entering the
jungle, he bought a new camera that came pre-installed with a storage device.
What kind of storage device did he have? \n""")

    if answer.lower() == "solid state":
        print("Good job!")
        score = score + 3
    elif answer.lower() == "magnetic" or answer.lower() == "optical":
        print("It was a 1 in 3!")
    else:
        print("Wrong")
    
    print("Current score:", score)
    q15(score, pot)
    
def q15(score, pot):
    
    pot = pot + 3
    answer = input("""Ash is a Mathmatician, he needs to move all of his higher level maths gcse papers
on seperate storage items even though they are only 350 MB.
However, Ash is broke and cant spend too much on storage, what secondary storage type should he use? \n""")

    if answer.lower() == "optical":
        print("Good job!")
        score = score + 3
    elif answer.lower() == "magnetic" or answer.lower() == "solid state":
        print("It was a 1 in 3!")
    else:
        print("Wrong")
    
    print("Current score:", score)
    end(score, pot)

def end(score, pot):
    print("Well done! You finished the quiz. Did you get a high enough score?")
    sec2score = score
    tot_score = sec1score + sec2score
    tot_pot = pot + pot1
    req_score = tot_pot*2/3
    so_close = tot_pot/3
    time.sleep(2)
    print("Section 1 score: ", sec1score, "/", pot1)
    time.sleep(2)
    print("Section 2 score: ", sec2score, "/", pot)
    time.sleep(2)
    print("Your final score was \n")
    time.sleep(0.5)
    print(".")
    time.sleep(0.5)
    print("..")
    time.sleep(0.5)
    print("...")
    time.sleep(0.5)
    print(tot_score, "/", tot_pot)
    if score >= req_score:
        print("Well done!!! You passed, was this your first try?")
    elif score >= so_close:
        ans = input("So close, want to try again?")
        if ans.lower() == "yes":
            q1()
        else:
            print("Thanks for playing")
    else:
        ans = input("Better luck next time, want to try again?")
        if ans.lower() == "yes":
            q1()
        else:
            print("Thanks for playing")
    


















recall()
