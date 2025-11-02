# 🎨 Post-Processing Magic Workshop
# Generate and enhance AI images with Python and Pillow

from huggingface_hub import InferenceClient
from PIL import Image, ImageEnhance, ImageFilter

def generate_image_from_text(prompt, api_key):
    """
    Generate an image from a text prompt using Hugging Face's Stable Diffusion model.
    """
    client = InferenceClient(token=api_key)
    image = client.text_to_image(prompt)  # Returns a PIL.Image object
    return image.convert("RGB")

def post_process_image(image):
    """
    Apply post-processing effects to enhance the image.
    Includes brightness, contrast, and Gaussian blur adjustments.
    """
    # Increase brightness
    enhancer = ImageEnhance.Brightness(image)
    image = enhancer.enhance(1.2)

    # Boost contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(1.3)

    # Add soft-focus (Gaussian blur)
    image = image.filter(ImageFilter.GaussianBlur(radius=2))
    
    return image

def main():
    print("🎨 Welcome to the Post-Processing Magic Workshop!")
    print("Generate images from text prompts and enhance them with creative effects.")
    print("Type 'exit' anytime to quit.\n")

    api_key = input("Enter your Hugging Face API Key: ").strip()

    while True:
        prompt = input("Enter a text description for your image (or 'exit' to quit): ").strip()
        if prompt.lower() == "exit":
            print("Goodbye! Thanks for creating art today. 🎉")
            break

        try:
            print("\nGenerating image... Please wait.")
            image = generate_image_from_text(prompt, api_key)

            print("Applying post-processing effects...")
            processed_image = post_process_image(image)

            processed_image.show()

            save = input("Do you want to save this image? (yes/no): ").strip().lower()
            if save == "yes":
                filename = input("Enter a filename (without extension): ").strip()
                processed_image.save(f"{filename}.png")
                print(f"✅ Image saved as {filename}.png\n")
            else:
                print("Image not saved.\n")

        except Exception as e:
            print(f"⚠️ An error occurred: {e}\n")

if __name__ == "__main__":
    main()
