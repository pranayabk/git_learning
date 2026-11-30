# storing the essay and importing tools
essay = "Power of thought is real. What you think and manifest become true to some degree. You think and keep telling yourself you are a fat person and are addicted to junk food. You cannot help yourself but give into your craving for food, you never take the first step to help make better choices and decision."
#instruction to exclude the punctuations 
import string
instruction = str.maketrans("", "" , string.punctuation)
clean_txt = essay.translate(instruction)
word_count = len((clean_txt).lower().split())
print(f"The word count of the essay is {word_count}.")