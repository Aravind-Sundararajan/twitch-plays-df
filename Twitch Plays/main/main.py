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
            msg = message['message'].lower()
            username = message['username'].lower()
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
            if msg == "c9": keyholder.press('alt','9');
            if msg == "c8": keyholder.press('alt','8');
            if msg == "c7": keyholder.press('alt','7');
            if msg == "c6": keyholder.press('alt','6');
            if msg == "c5": keyholder.press('alt','5');
            if msg == "c4": keyholder.press('alt','4');
            if msg == "c3": keyholder.press('alt','3');
            if msg == "c2": keyholder.press('alt','2');
            if msg == "c1": keyholder.press('alt','1');
            #upward
            if msg == "u9": keyholder.press('shift','9');
            if msg == "u8": keyholder.press('shift','8');
            if msg == "u7": keyholder.press('shift','7');
            if msg == "u6": keyholder.press('shift','6');
            if msg == "u5": keyholder.press('shift','5');
            if msg == "u4": keyholder.press('shift','4');
            if msg == "u3": keyholder.press('shift','3');
            if msg == "u2": keyholder.press('shift','2');
            if msg == "u1": keyholder.press('shift','1');
            #ascend/descend
            if msg == "<": keyholder.press('shift',',');
            if msg == ">": keyholder.press('shift','.');
            #waiting
            if msg == ".": keyholder.press('.');
            if msg == ",": keyholder.press(',');
            #terrain
            if msg == "j": keyholder.press('j');
            if msg == "h": keyholder.press('h');
            #posture
            if msg == "s": keyholder.press('s');
            if msg == "S": keyholder.press('shift','s');
            if msg == "m": keyholder.press('m');
            #travel keys
            if msg == "T": keyholder.press('shift','t');
            if msg == "c": keyholder.press('c');
            if msg == "d": keyholder.press('d');
            if msg == "K": keyholder.press('shift','k');
            if msg == "Q": keyholder.press('shift','q');
            if msg == "Z": keyholder.press('shift','z');
            #time/weather
            if msg == "D": keyholder.press('shift','d');
            if msg == "P": keyholder.press('shift','p');
            if msg == "W": keyholder.press('shift','w');
            #eating
            if msg == "e": keyholder.press('e');
            #information
            if msg == " ": keyholder.press('spacebar');
            if msg == "a": keyholder.press('a');
            if msg == "Q": keyholder.press('shift','q');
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
            #environment
            #if msg == "I": keyholder.press('shift','i');
            if msg == "L": keyholder.press('shift','l');
            if msg == "k": keyholder.press('k');
            if msg == "K": keyholder.press('shift','k');
            if msg == "ak": keyholder.press('alt','k');
            if msg == "c": keyholder.press('c');
            if msg == "E": keyholder.press('shift','e');
            if msg == "o": keyholder.press('o');
            if msg == "O": keyholder.press('shift','o');
            if msg == "u": keyholder.press('u');
            if msg == "y": keyholder.press('y');
            #combat
            if msg == "left": keyholder.press('left_arrow');
            if msg == "right": keyholder.press('right_arrow');
            if msg == "up": keyholder.press('up_arrow');
            if msg == "down": keyholder.press('down_arrow');
            if msg == "A": keyholder.press('shift','a');
            if msg == "f": keyholder.press('f');
            if msg == "t": keyholder.press('t');
            if msg == "C": keyholder.press('shift','c');
            #ui
            if msg == "enter": keyholder.press('enter');
            if msg == "esc": keyholder.press('esc');