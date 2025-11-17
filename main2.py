import os
from PIL import Image
from docx import Document
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

# Function to convert images to Word and PDF formats
def convert_images_to_formats(input_folder):
    # Create output folders for Word and PDF formats
    word_folder = os.path.join(input_folder, 'word format')
    pdf_folder = os.path.join(input_folder, 'pdf format')
    os.makedirs(word_folder, exist_ok=True)
    os.makedirs(pdf_folder, exist_ok=True)

    # Process each image in the input folder
    for filename in os.listdir(input_folder):
        file_path = os.path.join(input_folder, filename)
        # Check if the file is an image based on its extension
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
            try:
                # Save the image to a Word document
                doc = Document()
                doc.add_picture(file_path)  # Add the image to the Word document
                word_output_path = os.path.join(word_folder, f"{os.path.splitext(filename)[0]}.docx")
                doc.save(word_output_path)  # Save the Word document

                # Save the image to a PDF
                pdf_output_path = os.path.join(pdf_folder, f"{os.path.splitext(filename)[0]}.pdf")
                image = Image.open(file_path)  # Open the image using Pillow
                pdf_canvas = canvas.Canvas(pdf_output_path, pagesize=letter)  # Create a PDF canvas

                # Get image dimensions and page dimensions
                img_width, img_height = image.size
                page_width, page_height = letter

                # Calculate scaling factor to fit the image within the page while maintaining aspect ratio
                scale = min(page_width / img_width, page_height / img_height)
                new_width = img_width * scale
                new_height = img_height * scale

                # Center the image on the page
                x = (page_width - new_width) / 2
                y = (page_height - new_height) / 2

                # Draw the image on the PDF canvas
                pdf_canvas.drawImage(file_path, x, y, width=new_width, height=new_height, preserveAspectRatio=True)
                pdf_canvas.save()  # Save the PDF

                print(f"Processed: {filename}")  # Print a success message
            except Exception as e:
                # Print an error message if processing fails
                print(f"Failed to process {filename}: {e}")

# Main entry point of the program
if __name__ == "__main__":
    import argparse

    # Set up argument parsing for the input folder
    parser = argparse.ArgumentParser(description="Convert images to Word and PDF formats.")
    parser.add_argument("input_folder", help="Path to the folder containing images.")
    args = parser.parse_args()

    # Call the function to process images
    convert_images_to_formats(args.input_folder)
