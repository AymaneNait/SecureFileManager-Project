
from app.cryptography.generators import generate_salt, generate_key
from app.cryptography.converters import text_to_numbers, numbers_to_text


class CustomCrypt:

    def crypt(self, password):
        # Generate salt
        salt = generate_salt(password)

        # Combine password and salt
        combined_text = password + salt

        # Convert text into numbers
        numbers = text_to_numbers(combined_text)

        # Generate random key
        key = generate_key(len(password), len(salt))

        # Encrypt each character  ENCRYPTION : E = (C + K) % 128
        encrypted_numbers = []

        for i in range(len(numbers)):
            encrypted_value = (numbers[i] + key[i]) % 128
            encrypted_numbers.append(encrypted_value)

        # Convert encrypted numbers into text
        encrypted_text = numbers_to_text(encrypted_numbers)

        return encrypted_text, key, salt


    def decrypt(self, encrypted_text, key, salt):
        # Convert encrypted text into numbers
        numbers = text_to_numbers(encrypted_text)

        decrypted_numbers = []

        # Reverse the encryption  DECREPTION : C = (E - K) % 128)
        for i in range(len(numbers)):
            value = (numbers[i] - key[i]) % 128
            decrypted_numbers.append(value)

        # Convert numbers back into text
        decrypted_text = numbers_to_text(decrypted_numbers)

        # Remove the salt
        password = decrypted_text[:-len(salt)]

        return password
