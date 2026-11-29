#this is a program to check if message containes any suspicious words
text = input ("Enter your message:").lower()
#checking if the message has trigger words
from word_bank import trigger_words ###this has list of trigger words###
if any(word in text for word in trigger_words):
    print("The message contains trigger words.")
else:
    print("The message does not contain trigger words.")
    
