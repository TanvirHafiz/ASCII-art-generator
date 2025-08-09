#!/usr/bin/env python3
"""
Example usage of the ASCII Art Generator
Shows how to use the generator programmatically in your own code.
"""

from ascii_art_generator import ASCIIArtGenerator
import os


def demo_usage():
    """Demonstrate different ways to use the ASCII art generator"""
    
    # Create generator instance
    generator = ASCIIArtGenerator()
    
    print("ASCII Art Generator Demo")
    print("=" * 50)
    
    # Example image path (you'll need to provide your own image)
    example_image = "sample_image.jpg"  # Replace with your image path
    
    if not os.path.exists(example_image):
        print(f"Please add an image file named '{example_image}' to test the generator.")
        print("You can use any image format: .jpg, .png, .bmp, .gif, etc.")
        return
    
    print(f"\nConverting '{example_image}' to ASCII art...\n")
    
    # Example 1: Basic conversion
    print("1. Basic ASCII Art (width=60):")
    print("-" * 40)
    ascii_art = generator.image_to_ascii(example_image, width=60)
    
    # Example 2: Detailed character set
    print("\n\n2. Detailed ASCII Art (width=80, detailed=True):")
    print("-" * 50)
    ascii_art_detailed = generator.image_to_ascii(example_image, width=80, detailed=True)
    
    # Example 3: Save to file
    print("\n\n3. Saving ASCII art to file...")
    output_file = "my_ascii_art.txt"
    generator.image_to_ascii(example_image, width=100, detailed=True, output_file=output_file)
    
    # Example 4: Different sizes
    print(f"\n4. Different sizes comparison:")
    print("Small (30 chars wide):")
    print("-" * 25)
    generator.image_to_ascii(example_image, width=30)
    
    print(f"\nLarge (150 chars wide):")
    print("-" * 25)
    generator.image_to_ascii(example_image, width=150)


def create_sample_pattern():
    """Create a simple pattern for testing if no image is available"""
    from PIL import Image, ImageDraw
    
    # Create a simple gradient image for testing
    width, height = 200, 200
    image = Image.new('L', (width, height))
    draw = ImageDraw.Draw(image)
    
    # Create a radial gradient
    for y in range(height):
        for x in range(width):
            # Distance from center
            distance = ((x - width//2)**2 + (y - height//2)**2)**0.5
            max_distance = (width**2 + height**2)**0.5 / 2
            brightness = int(255 * (1 - distance / max_distance))
            brightness = max(0, min(255, brightness))
            image.putpixel((x, y), brightness)
    
    image.save('sample_pattern.png')
    print("Created 'sample_pattern.png' for testing")
    
    # Test with the created pattern
    generator = ASCIIArtGenerator()
    print("\nConverting sample pattern to ASCII:")
    print("-" * 40)
    generator.image_to_ascii('sample_pattern.png', width=50)


if __name__ == "__main__":
    # Try the demo with an existing image
    demo_usage()
    
    # If no image exists, create and use a sample pattern
    print("\n" + "="*60)
    print("Creating sample pattern for demonstration:")
    create_sample_pattern() 