import re
import secrets

class PasswordModel:
    def __init__(self, password=''):
        self.password = password

    def check_strength(self):
        score = 0
        if len(self.password) >= 8:
            score += 1
        if re.search(r"\d", self.password):
            score += 1
        if re.search(r"[A-Z]", self.password):
            score += 1
        if re.search(r"[a-z]", self.password):
            score += 1
        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", self.password):
            score += 1
        return score

    def generate_password(self):
        chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
        return ''.join(secrets.choice(chars) for _ in range(12))
