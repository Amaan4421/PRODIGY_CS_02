# 13-07-2026
# Amaan Sajina
# Prodigy_CS_02 Image Encryption Tool

from PIL import Image

# Function to encrypt image
def encrypt_image(input_path, output_path, key):

    #get original image from user
    image = Image.open(input_path)

    #convert image to RGB format to get pixels
    image = image.convert("RGB")

    #load all pixels and get image size 
    pixels = image.load()

    width, height = image.size

    #start XOR manipulation on each pixel
    for x in range(width):
        for y in range(height):

            r, g, b = pixels[x, y]

            #change pixel value based on key provided
            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b)

    #save new image
    image.save(output_path)

    print("Image encrypted successfully!")
    print("Saved as:", output_path)



# Function to decrypt image
def decrypt_image(input_path, output_path, key):

    #get encrpyted image from user
    image = Image.open(input_path)

    #convert image to RGB format to get pixels
    image = image.convert("RGB")

    #load all pixels and get image size 
    pixels = image.load()

    width, height = image.size

    #start XOR manipulation on each encrypted pixel to get original pixel
    for x in range(width):
        for y in range(height):

            r, g, b = pixels[x, y]

            #XOR again to restores original values
            r = r ^ key
            g = g ^ key
            b = b ^ key

            pixels[x, y] = (r, g, b)

    image.save(output_path)

    print("Image decrypted successfully!")
    print("Saved as:", output_path)



# Main program
def main():

    print("===== Image Encryption Tool =====")

    while True:

        print("\nChoose an option:")
        print("1. Encrypt Image")
        print("2. Decrypt Image")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":

            input_image = input("Enter image name with image format: ")
            output_image = input("Enter output encrypted image name: ")

            key = int(input("Enter encryption key (0-255): "))

            encrypt_image(
                input_image,
                output_image,
                key
            )


        elif choice == "2":

            input_image = input("Enter encrypted image name with image format: ")
            output_image = input("Enter output decrypted image name: ")

            key = int(input("Enter decryption key (0-255): "))

            decrypt_image(
                input_image,
                output_image,
                key
            )


        elif choice == "3":

            print("Exiting program...")
            break


        else:

            print("Invalid choice! Try again.")



if __name__ == "__main__":
    main()