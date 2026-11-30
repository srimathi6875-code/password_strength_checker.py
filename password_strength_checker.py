import re

def check_password_strength(password):
    score = 0
    feedback = []

    # 1. Check Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append("Increase length to at least 12 characters for stronger protection.")
    else:
        feedback.append("Password is too short. Use at least 8 characters (12+ recommended).")

    # 2. Check Uppercase Letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # 3. Check Lowercase Letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # 4. Check Numbers
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    # 5. Check Special Characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=\[\]\\/'~`;]", password):
        score += 1
    else:
        feedback.append("Include at least one special character (e.g., @, #, $, !, %).")

    # 6. Check Common Weak Patterns
    common_patterns = ["password", "123456", "qwerty", "admin", "welcome", "letmein"]
    if any(pattern in password.lower() for pattern in common_patterns):
        score = max(0, score - 2)
        feedback.append("Avoid common words or predictable sequences (e.g., '123456', 'password').")

    # Classify Strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, score, feedback


def main():
    print("=== Password Strength Checker ===")
    user_password = input("Enter a password to evaluate: ")

    if not user_password:
        print("Error: Password cannot be empty.")
        return

    strength, score, feedback = check_password_strength(user_password)

    print(f"\nStrength Rating : {strength} ({score}/6)")
    
    if feedback:
        print("\nSuggestions to improve security:")
        for tip in feedback:
            print(f" - {tip}")
    else:
        print("\nGreat job! Your password meets all security best practices.")


if __name__ == "__main__":
    main()
