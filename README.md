# GIF Creator with Python

A simple Python project that converts multiple image frames into an animated GIF using the Pillow library.

## Features

- Converts JPG, JPEG, and PNG images into GIFs
- Automatically resizes images to a uniform size
- Creates a looping animated GIF
- Custom GIF speed using command-line arguments
- Easy to use and beginner-friendly

## Tech Stack

- Python
- Pillow
- VS Code
- Command Line

## Project Structure

```text
gif-maker-python/
│
├── frames/
├── output/
├── gif_creator.py
├── requirements.txt
└── README.md
```

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Place your images inside the `frames` folder.

Run:

```bash
py gif_creator.py 150
```
The number represents the frame duration in milliseconds.

- Lower values create faster GIFs.
- Higher values create slower GIFs.

The generated GIF will be saved inside the `output` folder.

## Author

Sahera
