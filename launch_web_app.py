#!/usr/bin/env python3
"""
Quick launcher for the ASCII Art Generator Web App
"""

from web_interface import ASCIIArtWebApp

if __name__ == "__main__":
    print("🎨 ASCII Art Generator - Web Interface")
    print("=" * 50)
    
    app = ASCIIArtWebApp()
    
    # Launch with public sharing option
    print("Choose launch mode:")
    print("1. Local only (127.0.0.1:7860)")
    print("2. Local network (0.0.0.0:7860) - accessible to other devices on your network")
    print("3. Public sharing (creates public URL)")
    
    choice = input("\nEnter choice (1-3, default=1): ").strip()
    
    if choice == "2":
        app.launch(share=False, server_name="0.0.0.0", server_port=7860)
    elif choice == "3":
        app.launch(share=True, server_name="127.0.0.1", server_port=7860)
    else:
        app.launch(share=False, server_name="127.0.0.1", server_port=7860)
