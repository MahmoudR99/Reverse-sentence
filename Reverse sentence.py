sentence = input("Please enter a sentence \n")
words = sentence.split()
slice_words = words[::-1]
new_words_joined = " ".join(slice_words)
print(new_words_joined)