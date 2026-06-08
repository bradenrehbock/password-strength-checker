def password_strength(password):
    if password == "":
        return 0, "Neutral", []

    score = 0
    warnings = []
    weak_words = ["password", "admin", "qwerty"]
    sequences = ["123", "abc", "qwerty", "456", "789"]

    if len(password) >= 8:
        score += 1

    if len(password) >= 10:
        score += 1

    if len(password) >= 12:
        score += 1

    if len(password) >= 14:
        score += 1

    if any(char.isupper() for char in password):
        score += 2

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 2

    if any(not char.isalnum() for char in password):
        score += 2

    if any(word in password.lower() for word in weak_words):
        warnings.append("Avoid common words like password or admin.")
        score -= 3

    if any(seq in password.lower() for seq in sequences):
        warnings.append("Avoid simple sequences like 1234 or abcd.")
        score -= 2

    if any(password[i] == password[i+1] == password[i+2] == password[i+3] for i in range(len(password) - 3)):
        warnings.append("Avoid repeated characters like aaaa or 1111.")
        score -= 2

    score = max(0, min(score, 10))

    if score <= 3:
        label = "weak"
    elif score <= 6:
        label = "medium"
    else:
        label = "strong"

    return score, label, warnings
