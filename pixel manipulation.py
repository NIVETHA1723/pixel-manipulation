def encrypt_decrypt_image(input_image_path, output_image_path, key):
    # Convert image to RGB to avoid RGBA error
    img = Image.open(input_image_path).convert("RGB")
    pixels = img.load()

    width, height = img.size

    for x in range(width):
        for y in range(height):
            r, g, b = pixels[x, y]

            r_new = r ^ key
            g_new = g ^ key
            b_new = b ^ key

            pixels[x, y] = (r_new, g_new, b_new)

    img.save(output_image_path)
    print("Operation completed successfully.")


# ===== Main Program =====
print("=== Image Encryption Tool ===")
input_path = input("Enter input image path: ")
output_path = input("Enter output image path: ")
key = int(input("Enter secret key (0–255): "))

encrypt_decrypt_image(input_path, output_path, key)