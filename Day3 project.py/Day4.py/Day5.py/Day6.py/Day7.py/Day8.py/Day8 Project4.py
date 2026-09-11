# Caesar cipher function
# It is the part of Decryption process. it is decoded by shifting the letter of the alphabet.
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i',
'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r',
's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
direction = input("Type 'encoded' to encrypt , type 'decode' to decrypt:\n").lower()
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))
def decryption(original_text, shift_amount):
    output_text = ""
    for latter in original_text:
        shifted_position = alphabet.index(latter) - shift_amount
        shifted_position %= len(alphabet)
        output_text += alphabet[shifted_position]
    print(f"Here is the decoded result:{output_text}")
decryption(original_text = text , shift_amount=shift)
        
    
