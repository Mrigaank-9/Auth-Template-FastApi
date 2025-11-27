import hashlib

class PasswordManager:

    def hash_password(self, password: str) -> str:
        """Hash a password or token using SHA-256"""
        hashed = hashlib.sha256(password.encode('utf-8')).hexdigest()
        return hashed
    
    def check_password(self, password: str, stored_password: str) -> bool:
        """Check if the password matches the stored hash"""
        return self.hash_password(password) == stored_password
