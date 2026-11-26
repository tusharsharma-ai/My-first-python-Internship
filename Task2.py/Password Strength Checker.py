import re
def check_password_strength(password):
  score = 0
  feedback = []
  if len(password) >= 8:
    score += 1
  else:
    feedback.append("Password should be at least 8 characters long.")
  if re.search(r"[a-z]", password):
    score += 1
  else:
    feedback.append("Include at least one lowercase letter (a-z).")
  if re.search(r"[A-Z]", password):
    score += 1
  else:
    feedback.append("Include at least one uppercase letter (A-Z).")
  if re.search(r"[0-9]", password):
    score += 1
  else:
    feedback.append("Include at least one number (0-9).")
  if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1
  else:
    feedback.append("Include at least one special character (e.g., !, @, #, $).")
  if score == 5:
    strength = "Strong 🟢"
  elif 3 <= score < 5:
    strength = "Moderate 🟡"
  else:
    strength = "Weak 🔴"
  return strength, feedback
if __name__ == "__main__":
  print("--- Password Strength Checker ---")
  user_password = input("Enter a password to evaluate: ")
  strength, suggestions = check_password_strength(user_password)
  print(f"\nPassword Strength: {strength}")
  if suggestions:
    print("\nSuggestions to improve your password:")
    for suggestion in suggestions:
      print(f"- {suggestion}")