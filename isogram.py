def is_isogram(string):
    word= []
    for char in string.lower():
        if char.isalpha():
            if char in word:
                return False
            else:
                word.append(char)
    return True