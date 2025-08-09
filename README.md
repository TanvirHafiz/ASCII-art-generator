# 🎨 ASCII Art Generator

[![Python](https://img.shields.io/badge/Python-3.6+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Convert any image into ASCII art based on brightness values! This tool analyzes the grayscale intensity of each pixel and maps it to ASCII characters, creating beautiful text-based representations of your images.

![ASCII Art Example](https://via.placeholder.com/600x300/2c3e50/ffffff?text=ASCII+Art+Generator)

## Features

- **Smart Resizing**: Automatically maintains aspect ratio while resizing
- **Dual Character Sets**: Choose between simple or detailed ASCII character mapping
- **Flexible Output**: Display in terminal or save to file
- **Customizable Width**: Control the size of your ASCII art
- **High Quality**: Accounts for character aspect ratio for proper proportions

## 🚀 Quick Start

### Installation

1. **Clone the repository:**
```bash
git clone https://github.com/yourusername/ASCII-art.git
cd ASCII-art
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv ascii_art_env

# Windows
ascii_art_env\Scripts\activate

# macOS/Linux
source ascii_art_env/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage
```bash
python ascii_art_generator.py your_image.jpg
```

### Advanced Options
```bash
# Custom width (default is 100 characters)
python ascii_art_generator.py image.jpg -w 150

# Use detailed character set for better gradation
python ascii_art_generator.py image.jpg -d

# Save output to file
python ascii_art_generator.py image.jpg -o output.txt

# Combine options
python ascii_art_generator.py image.jpg -w 80 -d -o my_ascii_art.txt
```

### Command Line Arguments

- `image_path`: Path to your input image (required)
- `-w, --width`: Width of ASCII output in characters (default: 100)
- `-d, --detailed`: Use detailed character set with more gradation levels
- `-o, --output`: Save ASCII art to specified file instead of displaying

## How It Works

1. **Image Loading**: Uses PIL (Pillow) to load various image formats
2. **Resizing**: Maintains aspect ratio while resizing to desired width
3. **Grayscale Conversion**: Converts image to grayscale for brightness analysis
4. **Character Mapping**: Maps brightness values (0-255) to ASCII characters
5. **Output Formatting**: Arranges characters in proper grid format

## Character Sets

- **Simple** (default): `@%#*+=-:. ` (9 characters)
- **Detailed** (`-d` flag): `$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,\"^`'. ` (70 characters)

The detailed set provides much finer gradation for complex images.

## Supported Image Formats

Thanks to PIL, this tool supports most common image formats:
- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- GIF (.gif)
- TIFF (.tiff)
- And many more!

## Tips for Best Results

- **Portrait images**: Use smaller widths (50-80 characters)
- **Landscape images**: Can handle larger widths (100-150 characters)
- **High contrast images**: Work best with simple character set
- **Detailed photos**: Use the detailed character set (`-d` flag)
- **Terminal viewing**: Keep width under your terminal's column limit

## Examples

```bash
# Convert a photo with medium detail
python ascii_art_generator.py photo.jpg -w 80

# Create highly detailed ASCII art and save it
python ascii_art_generator.py landscape.jpg -w 120 -d -o landscape_ascii.txt

# Quick conversion for terminal viewing
python ascii_art_generator.py logo.png -w 60
```

## Requirements

- Python 3.6+
- Pillow (PIL) 10.1.0+

## 🌐 Web Interface

### Flask Web App (Recommended)

Launch the beautiful web interface:

```bash
python flask_web_app.py
```

Then open your browser to: **http://127.0.0.1:5000**

**Features:**
- 🖼️ **Drag & Drop Upload**: Easy image selection
- 🎚️ **Real-time Controls**: Adjust width and character sets
- 📱 **Responsive Design**: Works on desktop and mobile
- 💾 **Download Options**: Save ASCII art as .txt files
- 🎨 **Live Preview**: See results instantly

### Alternative Interfaces

```bash
# Simple Gradio interface (if you prefer)
python simple_web_interface.py

# Interactive launcher with options
python launch_web_app.py
```

The web interface provides:
- **Drag & Drop Image Upload**: Easy image selection
- **Real-time Preview**: See ASCII art as you adjust settings
- **Interactive Controls**: Sliders and checkboxes for all options
- **Download Options**: Save ASCII art as .txt files
- **Responsive Design**: Works on desktop and mobile
- **Example Images**: Built-in samples to try

### Web Interface Features

- 🖼️ **Image Upload**: Support for all image formats (JPG, PNG, BMP, GIF, TIFF)
- 🎚️ **Width Control**: Slider from 30-200 characters
- 🎨 **Character Sets**: Toggle between simple (9 chars) and detailed (70 chars)
- 💾 **Download**: Save ASCII art as .txt files
- 📱 **Mobile Friendly**: Responsive design for all devices
- ⚡ **Auto-Preview**: Instant ASCII generation on image upload

### Launch Options

1. **Local Only**: `http://127.0.0.1:7860` (default)
2. **Network Access**: `http://0.0.0.0:7860` (accessible to other devices)
3. **Public Sharing**: Creates a public URL for sharing

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request. For major changes, please open an issue first to discuss what you would like to change.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Built with [Pillow (PIL)](https://pillow.readthedocs.io/) for image processing
- Web interface powered by [Flask](https://flask.palletsprojects.com/)
- Inspired by classic ASCII art generators

## 📧 Contact

If you have any questions or suggestions, feel free to open an issue or contact the maintainers.

---

**Enjoy creating ASCII art from your favorite images!** 🎨

⭐ **Star this repository if you found it helpful!** 