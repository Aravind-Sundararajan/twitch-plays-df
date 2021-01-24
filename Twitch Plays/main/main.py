#Define the imports
import twitch
import keypresser
import keyholder
t = twitch.Twitch();
k = keypresser.Keypresser();
 
#Enter your twitch username and oauth-key below, and the app connects to twitch with the details.
#Your oauth-key can be generated at http://twitchapps.com/tmi/
username = "risingsunz";
key = "oauth:8ylwe2tdhnbyanoxluh37mrs5xg3tj";
t.twitch_connect(username, key);
 
#The main loop
while True:
    #Check for new mesasages
    new_messages = t.twitch_recieve_messages();
 
    if not new_messages:
        #No new messages...
        continue
    else:
        for message in new_messages:
            #Wuhu we got a message. Let's extract some details from it
            msg = message['message']#.lower()
            username = message['username']#.lower()
            print(username + ": " + msg);
 
            #This is where you change the keys that shall be pressed and listened to.
            #The code below will simulate the key q if "q" is typed into twitch by someone
            #.. the same thing with "w"
            #Change this to make Twitch fit to your game!
            #standard movement
            if msg == "9": keyholder.press(msg);
            if msg == "8": keyholder.press(msg);
            if msg == "7": keyholder.press(msg);
            if msg == "6": keyholder.press(msg);
            if msg == "5": keyholder.press(msg);
            if msg == "4": keyholder.press(msg);
            if msg == "3": keyholder.press(msg);
            if msg == "2": keyholder.press(msg);
            if msg == "1": keyholder.press(msg);
            #careful
            if msg == "c9": keyholder.pressHoldRelease('alt','9');
            if msg == "c8": keyholder.pressHoldRelease('alt','8');
            if msg == "c7": keyholder.pressHoldRelease('alt','7');
            if msg == "c6": keyholder.pressHoldRelease('alt','6');
            if msg == "c5": keyholder.pressHoldRelease('alt','5');
            if msg == "c4": keyholder.pressHoldRelease('alt','4');
            if msg == "c3": keyholder.pressHoldRelease('alt','3');
            if msg == "c2": keyholder.pressHoldRelease('alt','2');
            if msg == "c1": keyholder.pressHoldRelease('alt','1');
            #upward
            if msg == "u9": keyholder.pressHoldRelease('shift','9');
            if msg == "u8": keyholder.pressHoldRelease('shift','8');
            if msg == "u7": keyholder.pressHoldRelease('shift','7');
            if msg == "u6": keyholder.pressHoldRelease('shift','6');
            if msg == "u5": keyholder.pressHoldRelease('shift','5');
            if msg == "u4": keyholder.pressHoldRelease('shift','4');
            if msg == "u3": keyholder.pressHoldRelease('shift','3');
            if msg == "u2": keyholder.pressHoldRelease('shift','2');
            if msg == "u1": keyholder.pressHoldRelease('shift','1');
            #downward
            if msg == "d9": keyholder.pressHoldRelease('ctrl','9');
            if msg == "d8": keyholder.pressHoldRelease('ctrl','8');
            if msg == "d7": keyholder.pressHoldRelease('ctrl','7');
            if msg == "d6": keyholder.pressHoldRelease('ctrl','6');
            if msg == "d5": keyholder.pressHoldRelease('ctrl','5');
            if msg == "d4": keyholder.pressHoldRelease('ctrl','4');
            if msg == "d3": keyholder.pressHoldRelease('ctrl','3');
            if msg == "d2": keyholder.pressHoldRelease('ctrl','2');
            if msg == "d1": keyholder.pressHoldRelease('ctrl','1');
            #ascend/descend
            if msg == "<": keyholder.pressHoldRelease('shift',',');
            if msg == ">": keyholder.pressHoldRelease('shift','.');
            #waiting
            if msg == ".": keyholder.press('.');
            if msg == ",": keyholder.press(',');
            #terrain
            if msg == "j": keyholder.press('j');
            if msg == "h": keyholder.press('h');
            #posture
            if msg == "s": keyholder.press('s');
            if msg == "S": keyholder.pressHoldRelease('shift','s');
            if msg == "m": keyholder.press('m');
            #travel keys
            if msg == "T": keyholder.pressHoldRelease('shift','t');
            if msg == "c": keyholder.press('c');
            if msg == "d": keyholder.press('d');
            if msg == "K": keyholder.pressHoldRelease('shift','k');
            if msg == "Q": keyholder.pressHoldRelease('shift','q');
            if msg == "Z": keyholder.pressHoldRelease('shift','z');
            #time/weather
            if msg == "D": keyholder.pressHoldRelease('shift','d');
            if msg == "P": keyholder.pressHoldRelease('shift','p');
            if msg == "W": keyholder.pressHoldRelease('shift','w');
            #eating
            if msg == "e": keyholder.press('e');
            #information
            if msg == " ": keyholder.press('spacebar');
            if msg == "a": keyholder.press('a');
            if msg == "Q": keyholder.pressHoldRelease('shift','q');
            #items
            if msg == "i": keyholder.press('i');
            #if msg == "d": keyholder.press('d');
            if msg == "g": keyholder.press('g');
            if msg == "p": keyholder.press('p');
            if msg == "r": keyholder.press('r');
            if msg == "w": keyholder.press('w');
            if msg == "I": keyholder.press('shift','i');
            if msg == "x": keyholder.press('x');
            if msg == "b": keyholder.press('b');
            if msg == "q": keyholder.press('q');
            if msg == "v": keyholder.press('v');
            #environment
            #if msg == "I": keyholder.press('shift','i');
            if msg == "L": keyholder.pressHoldRelease('shift','l');
            if msg == "k": keyholder.press('k');
            if msg == "K": keyholder.pressHoldRelease('shift','k');
            if msg == "ak": keyholder.pressHoldRelease('alt','k');
            if msg == "c": keyholder.press('c');
            if msg == "E": keyholder.pressHoldRelease('shift','e');
            if msg == "o": keyholder.press('o');
            if msg == "O": keyholder.pressHoldRelease('shift','o');
            if msg == "u": keyholder.press('u');
            if msg == "y": keyholder.press('y');
            #combat
            if msg == "left": keyholder.press('left_arrow');
            if msg == "right": keyholder.press('right_arrow');
            if msg == "up": keyholder.press('up_arrow');
            if msg == "down": keyholder.press('down_arrow');
            if msg == "A": keyholder.pressHoldRelease('shift','a');
            if msg == "f": keyholder.press('f');
            if msg == "t": keyholder.press('t');
            if msg == "C": keyholder.pressHoldRelease('shift','c');
            #ui
            if msg == "enter": keyholder.press('enter');
            if msg == "esc": keyholder.press('esc');
            if msg == "+": keyholder.press('+');
            if msg == "-": keyholder.press('-');
            if msg == "alt+y": keyholder.pressHoldRelease('alt','y');