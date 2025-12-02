def remove_nth_occurrence(sentence, word, n):
    words = sentence.split()
    count = 0

    for i in range(len(words)):
        if words[i] == word:
            count += 1
            if count == n:
                words.pop(i)
                break

    return " ".join(words)

sentence = input("Enter the sentence: ")
word = input("Enter the word: ")
n = int(input("Enter occurrence number: "))

print(remove_nth_occurrence(sentence, word, n))