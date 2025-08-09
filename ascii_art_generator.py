#!/usr/bin/env python3
"""
ASCII Art Generator
Converts images to ASCII art based on brightness values.
"""

import argparse
import sys
from PIL import Image


class ASCIIArtGenerator:
    def __init__(self):
        # ASCII characters ordered from darkest to lightest
        # More characters = better gradation
        self.ascii_chars = "@%#*+=-:. "
        # Alternative character set for different styles
        self.ascii_chars_detailed = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
        
    def resize_image(self, image, new_width=100):
        """Resize image while maintaining aspect ratio"""
        width, height = image.size
        # ASCII characters are taller than they are wide, so adjust ratio
        ratio = height / width / 1.65  # 1.65 is typical char height/width ratio
        new_height = int(new_width * ratio)
        return image.resize((new_width, new_height))
    
    def grayscale_image(self, image):
        """Convert image to grayscale"""
        return image.convert("L")
    
    def pixels_to_ascii(self, image, ascii_chars=None):
        """Convert grayscale pixels to ASCII characters"""
        if ascii_chars is None:
            ascii_chars = self.ascii_chars
            
        pixels = image.getdata()
        ascii_str = ""
        
        for pixel in pixels:
            # Map pixel brightness (0-255) to ASCII character index
            # Ensure index is within bounds
            index = min(pixel // (256 // len(ascii_chars)), len(ascii_chars) - 1)
            ascii_str += ascii_chars[index]
            
        return ascii_str
    
    def image_to_ascii(self, image_path, width=100, detailed=False, output_file=None):
        """Main function to convert image to ASCII art"""
        try:
            # Load and process image
            image = Image.open(image_path)
            image = self.resize_image(image, width)
            image = self.grayscale_image(image)
            
            # Choose character set
            chars = self.ascii_chars_detailed if detailed else self.ascii_chars
            
            # Convert to ASCII
            ascii_str = self.pixels_to_ascii(image, chars)
            
            # Format as lines
            img_width = image.width
            ascii_lines = []
            for i in range(0, len(ascii_str), img_width):
                ascii_lines.append(ascii_str[i:i+img_width])
            
            ascii_art = "\n".join(ascii_lines)
            
            # Output result
            if output_file:
                with open(output_file, 'w') as f:
                    f.write(ascii_art)
                print(f"ASCII art saved to {output_file}")
            else:
                print(ascii_art)
                
            return ascii_art
            
        except FileNotFoundError:
            print(f"Error: Could not find image file '{image_path}'")
            return None
        except Exception as e:
            print(f"Error processing image: {str(e)}")
            return None


def main():
    parser = argparse.ArgumentParser(description="Convert images to ASCII art")
    parser.add_argument("image_path", help="Path to the input image")
    parser.add_argument("-w", "--width", type=int, default=100, 
                       help="Width of ASCII output in characters (default: 100)")
    parser.add_argument("-d", "--detailed", action="store_true",
                       help="Use detailed character set for better gradation")
    parser.add_argument("-o", "--output", help="Output file path (optional)")
    
    args = parser.parse_args()
    
    # Create generator and convert image
    generator = ASCIIArtGenerator()
    generator.image_to_ascii(args.image_path, args.width, args.detailed, args.output)


if __name__ == "__main__":
    main() 