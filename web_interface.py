#!/usr/bin/env python3
"""
ASCII Art Generator Web Interface
A Gradio-based web application for converting images to ASCII art.
"""

import gradio as gr
import os
import tempfile
from PIL import Image
from ascii_art_generator import ASCIIArtGenerator


class ASCIIArtWebApp:
    def __init__(self):
        self.generator = ASCIIArtGenerator()
    
    def process_image(self, image, width, use_detailed, output_format):
        """Process uploaded image and return ASCII art"""
        if image is None:
            return "Please upload an image first!", None
        
        try:
            # Save uploaded image to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix='.png') as tmp_file:
                image.save(tmp_file.name)
                temp_path = tmp_file.name
            
            # Generate ASCII art
            ascii_art = self.generator.image_to_ascii(
                temp_path, 
                width=width, 
                detailed=use_detailed
            )
            
            # Clean up temporary file
            os.unlink(temp_path)
            
            if ascii_art is None:
                return "Error processing image. Please try a different image.", None
            
            # Prepare download file if requested
            download_file = None
            if output_format == "Download as .txt file":
                download_file = self.create_download_file(ascii_art)
            
            return ascii_art, download_file
            
        except Exception as e:
            return f"Error: {str(e)}", None
    
    def create_download_file(self, ascii_art):
        """Create a temporary file for download"""
        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as tmp_file:
            tmp_file.write(ascii_art)
            return tmp_file.name
    
    def create_interface(self):
        """Create the Gradio interface"""
        
        # Custom CSS for better styling
        css = """
        .gradio-container {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        .ascii-output {
            font-family: 'Courier New', Courier, monospace;
            font-size: 12px;
            line-height: 1.0;
            white-space: pre;
            overflow: auto;
            background-color: #1e1e1e;
            color: #ffffff;
            padding: 10px;
            border-radius: 5px;
        }
        .title {
            text-align: center;
            margin-bottom: 20px;
        }
        """
        
        with gr.Blocks(css=css, title="ASCII Art Generator") as interface:
            gr.Markdown(
                """
                # 🎨 ASCII Art Generator
                
                Transform any image into beautiful ASCII art! Upload an image and customize the settings to create text-based artwork.
                """,
                elem_classes="title"
            )
            
            with gr.Row():
                with gr.Column(scale=1):
                    gr.Markdown("### Upload & Settings")
                    
                    # Image upload
                    image_input = gr.Image(
                        label="Upload Image",
                        type="pil",
                        height=300
                    )
                    
                    # Settings
                    width_slider = gr.Slider(
                        minimum=30,
                        maximum=200,
                        value=100,
                        step=10,
                        label="ASCII Width (characters)",
                        info="Larger values = more detail, but may be hard to view"
                    )
                    
                    detailed_checkbox = gr.Checkbox(
                        label="Use Detailed Character Set",
                        value=False,
                        info="70 characters for finer gradation (vs 9 for simple)"
                    )
                    
                    output_format = gr.Radio(
                        choices=["Display only", "Download as .txt file"],
                        value="Display only",
                        label="Output Format"
                    )
                    
                    # Generate button
                    generate_btn = gr.Button(
                        "🎨 Generate ASCII Art",
                        variant="primary",
                        size="lg"
                    )
                
                with gr.Column(scale=2):
                    gr.Markdown("### ASCII Art Output")
                    
                    # ASCII output
                    ascii_output = gr.Textbox(
                        label="ASCII Art",
                        lines=25,
                        max_lines=50,
                        show_copy_button=True,
                        elem_classes="ascii-output",
                        placeholder="Your ASCII art will appear here...",
                        interactive=False
                    )
                    
                    # Download file
                    download_file = gr.File(
                        label="Download ASCII Art",
                        visible=False
                    )
            
            # Examples section
            gr.Markdown("### 💡 Tips for Best Results")
            gr.Markdown(
                """
                - **Portrait images**: Use width 50-80 characters
                - **Landscape images**: Use width 100-150 characters  
                - **High contrast images**: Work best with simple character set
                - **Detailed photos**: Enable "Use Detailed Character Set"
                - **Large displays**: Can handle wider ASCII art
                - **Social sharing**: Smaller widths work better on mobile
                """
            )
            
            # Example images (if available)
            gr.Markdown("### 🖼️ Try These Examples")
            
            example_files = []
            if os.path.exists("sample_pattern.png"):
                example_files.append(["sample_pattern.png", 80, True, "Display only"])
            
            if example_files:
                gr.Examples(
                    examples=example_files,
                    inputs=[image_input, width_slider, detailed_checkbox, output_format],
                    label="Click to try:"
                )
            
            # Event handlers
            def update_download_visibility(format_choice):
                return gr.update(visible=(format_choice == "Download as .txt file"))
            
            output_format.change(
                fn=update_download_visibility,
                inputs=[output_format],
                outputs=[download_file]
            )
            
            generate_btn.click(
                fn=self.process_image,
                inputs=[image_input, width_slider, detailed_checkbox, output_format],
                outputs=[ascii_output, download_file]
            )
            
            # Auto-generate on image upload (with default settings)
            image_input.change(
                fn=lambda img: self.process_image(img, 100, False, "Display only") if img else ("", None),
                inputs=[image_input],
                outputs=[ascii_output, download_file]
            )
        
        return interface
    
    def launch(self, share=False, server_name="127.0.0.1", server_port=7860):
        """Launch the web application"""
        interface = self.create_interface()
        
        print("🚀 Starting ASCII Art Generator Web App...")
        print(f"📱 Local URL: http://{server_name}:{server_port}")
        
        if share:
            print("🌐 Public URL will be generated...")
        
        interface.launch(
            share=share,
            server_name=server_name,
            server_port=server_port,
            show_error=True
        )


def main():
    """Main function to run the web app"""
    app = ASCIIArtWebApp()
    
    # Launch with options
    app.launch(
        share=False,  # Set to True to create public URL
        server_name="127.0.0.1",  # Change to "0.0.0.0" to allow external access
        server_port=7860
    )


if __name__ == "__main__":
    main()
