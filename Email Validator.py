import re
def validate_email(email):
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if re.match(pattern,email):
        return True
    else:
        return False
test_emails = [
    "tusharsharma8787@gmail.com",
    "deveshkumargmail.com",
    "ramduttsharma@",

]
for email in test_emails:
    if validate_email(email):
        print(f"'{email}' $\rightarrow$ **Valid Email**")
    else:
        print(f"'{email}' $\rightarrow$ **Invalid Email**")