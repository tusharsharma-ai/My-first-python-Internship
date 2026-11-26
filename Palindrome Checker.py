def is_palindrome(text):
  cleaned_text = text.lower().replace(" ", "")
  reversed_text = cleaned_text[::-1]
  if cleaned_text == reversed_text:
    return True
  else:
    return False
word1 = "madam"
word2 = "racecar"
word3 = "hello"
print(f"'{word1}' is palindrome? {is_palindrome(word1)}")  
print(f"'{word2}' is palindrome? {is_palindrome(word2)}")  
print(f"'{word3}' is palindrome? {is_palindrome(word3)}")  