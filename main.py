import os
from PIL import Image
from docx import Document
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def convert_images_to_formats(input_folder):
    # Create output folders
    word_folder = os.path.join(input_folder, 'word format')
    pdf_folder = os.path.join(input_folder, 'pdf format')
    os.makedirs(word_folder, exist_ok=True)
    os.makedirs(pdf_folder, exist_ok=True)

    # Process each image in the input folder
    for filename in os.listdir(input_folder):
        file_path = os.path.join(input_folder, filename)
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            try:
                # Save image to Word document
                doc = Document()
                doc.add_picture(file_path)
                word_output_path = os.path.join(word_folder, f"{os.path.splitext(filename)[0]}.docx")
                doc.save(word_output_path)

                # Save image to PDF
                pdf_output_path = os.path.join(pdf_folder, f"{os.path.splitext(filename)[0]}.pdf")
                image = Image.open(file_path)
                pdf_canvas = canvas.Canvas(pdf_output_path, pagesize=letter)
                pdf_canvas.drawImage(file_path, 50, 500, width=500, height=300, preserveAspectRatio=True, anchor='c')
                pdf_canvas.save()

                print(f"Processed: {filename}")
            except Exception as e:
                print(f"Failed to process {filename}: {e}")

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Convert images to Word and PDF formats.")
    parser.add_argument("input_folder", help="Path to the folder containing images.")
    args = parser.parse_args()

    convert_images_to_formats(args.input_folder)