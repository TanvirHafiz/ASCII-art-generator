#!/usr/bin/env python3
"""
Simple ASCII Art Generator Web Interface
A simplified Gradio-based web application for converting images to ASCII art.
"""

import gradio as gr
import os
import tempfile
from PIL import Image
from ascii_art_generator import ASCIIArtGenerator


def process_image(image, width, use_detailed):
    """Process uploaded image and return ASCII art"""
    if image is None:
        return "Please upload an image first!"
    
    try:
        generator = ASCIIArtGenerator()
        
        # Save uploaded image to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
            image.save(tmp_file.name)
            temp_path = tmp_file.name
        
        # Generate ASCII art
        ascii_art = generator.image_to_ascii(
            temp_path, 
            width=int(width), 
            detailed=use_detailed
        )
        
        # Clean up temporary file
        os.unlink(temp_path)
        
        if ascii_art is None:
            return "Error processing image. Please try a different image."
        
        return ascii_art
        
    except Exception as e:
        return f"Error: {str(e)}"


def create_interface():
    """Create a simple Gradio interface"""
    
    with gr.Blocks(title="ASCII Art Generator") as demo:
        gr.Markdown("# 🎨 ASCII Art Generator")
        gr.Markdown("Upload an image and convert it to ASCII art!")
        
        with gr.Row():
            with gr.Column():
                image_input = gr.Image(label="Upload Image", type="pil")
                width_slider = gr.Slider(30, 150, value=80, step=10, label="Width (characters)")
                detailed_checkbox = gr.Checkbox(label="Detailed characters", value=False)
                generate_btn = gr.Button("Generate ASCII Art", variant="primary")
            
            with gr.Column():
                output_text = gr.Textbox(
                    label="ASCII Art Output",
                    lines=20,
                    max_lines=30,
                    show_copy_button=True
                )
        
        # Event handler
        generate_btn.click(
            fn=process_image,
            inputs=[image_input, width_slider, detailed_checkbox],
            outputs=output_text
        )
        
        # Auto-generate on image upload
        image_input.change(
            fn=lambda img: process_image(img, 80, False) if img else "",
            inputs=image_input,
            outputs=output_text
        )
        
        # Examples
        gr.Markdown("### Tips:")
        gr.Markdown("- Portrait images: Use width 50-80")
        gr.Markdown("- Landscape images: Use width 100-150")
        gr.Markdown("- Enable 'Detailed characters' for better quality")
    
    return demo


def main():
    """Launch the web application"""
    print("🚀 Starting Simple ASCII Art Generator...")
    
    demo = create_interface()
    
    try:
        demo.launch(
            share=False,
            server_name="127.0.0.1",
            server_port=7860,
            show_error=True,
            quiet=False
        )
    except Exception as e:
        print(f"Error launching web interface: {e}")
        print("Trying with share=True...")
        try:
            demo.launch(share=True)
        except Exception as e2:
            print(f"Failed to launch: {e2}")


if __name__ == "__main__":
    main()
