import time

phrase = "Python is fun"
word_count= len(phrase.split())

print(f"Your Phrase is: \n{phrase}")
input("press enter to start: ")

while True:
    start = time.time()
    attempt = input("Type the phrase: ")
    if attempt == phrase:
        end = time.time()
        elapsed = end - start
        wpm =(word_count/elapsed) * 60
        print(f'elapsed {elapsed:.2f} seconds')
        print(f'speed: {wpm:.1f} WPM')
        break
    else:
        print("try again")

