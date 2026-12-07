
from PIL import Image

def encrypt_image(image, key):
    pixels = image.load()

    for x in range(image.width):
        for y in range(image.height):
            r, g, b = pixels[x, y]

            pixels[x, y] = (
                (r + key) % 256,
                (g + key) % 256,
                (b + key) % 256
            )

    return image


def decrypt_image(image, key):
    pixels = image.load()

    for x in range(image.width):
        for y in range(image.height):
            r, g, b = pixels[x, y]

            pixels[x, y] = (
                (r - key) % 256,
                (g - key) % 256,
                (b - key) % 256
            )

    return image


img = Image.open("input.png").convert("RGB")

key = 50

encrypted = encrypt_image(img.copy(), key)
encrypted.save("encrypted.png")

decrypted = decrypt_image(encrypted.copy(), key)
decrypted.save("decrypted.png")

print("Image Encrypted Successfully!")
print("Encrypted image saved as encrypted.png")
print("Image Decrypted Successfully!")
print("Decrypted image saved as decrypted.png")
