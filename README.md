# Image Processing Scripts

This project contains two Python scripts, `main.py` and `main2.py`, designed to process images in a specified folder. Each script has a distinct purpose, and this README provides a thorough explanation of their functionality, requirements, and usage.

---

## `main.py`

### Purpose
The `main.py` script extracts text from images using Optical Character Recognition (OCR) and saves the extracted text in two formats:
1. Microsoft Word documents (`.docx`)
2. PDF files (`.pdf`)

### How It Works
1. The script takes an input folder containing images.
2. It creates two subfolders in the input folder:
   - `word conversion`: Stores the extracted text as Word documents.
   - `pdf conversion`: Stores the extracted text as PDF files.
3. For each image in the folder:
   - The text is extracted using `pytesseract`.
   - The extracted text is saved in both Word and PDF formats.

### Usage
Run the script with the following command:
```bash
python main.py <input_folder>
```
Replace `<input_folder>` with the path to the folder containing the images.

### Example
```bash
python main.py wetransfer_image00001-jpeg_2023-02-13_1701
```

### Requirements
- Python 3.8 or higher
- Dependencies:
  - `Pillow`
  - `python-docx`
  - `reportlab`
  - `pytesseract`
- Tesseract-OCR installed on your system. [Installation Guide](https://github.com/tesseract-ocr/tesseract)

---

## `main2.py`

### Purpose
The `main2.py` script converts images into two formats without extracting text:
1. Microsoft Word documents (`.docx`)
2. PDF files (`.pdf`)

### How It Works
1. The script takes an input folder containing images.
2. It creates two subfolders in the input folder:
   - `word format`: Stores the images embedded in Word documents.
   - `pdf format`: Stores the images embedded in PDF files.
3. For each image in the folder:
   - The image is added to a Word document.
   - The image is scaled to fit the page and added to a PDF file.

### Usage
Run the script with the following command:
```bash
python main2.py <input_folder>
```
Replace `<input_folder>` with the path to the folder containing the images.

### Example
```bash
python main2.py wetransfer_image00001-jpeg_2023-02-13_1701
```

### Requirements
- Python 3.8 or higher
- Dependencies:
  - `Pillow`
  - `python-docx`
  - `reportlab`

---

## Installation
1. Clone the repository or download the scripts.
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - On Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```
4. Install the required dependencies:
   ```bash
   pip install Pillow python-docx reportlab pytesseract
   ```

---

## Notes
- Ensure that Tesseract-OCR is installed and added to your system's PATH for `main.py` to work.
- Both scripts are designed to handle common image formats such as `.png`, `.jpg`, `.jpeg`, `.bmp`, and `.gif`.
- If you encounter any issues, ensure that the input folder path is correct and that the required dependencies are installed.

---

## License
This project is licensed under the MIT License. Feel free to use and modify the scripts as needed.