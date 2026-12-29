from PIL import Image
from pypdf import PdfReader, PdfWriter
import os
import logging

logging.basicConfig(
    filename="/content/pdf_tool.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    force=True
)

# PDF TEXT EXTRACTION
def extract_text():

    path = input("Enter PDF path: ")
    reader = PdfReader(path)

    for i, page in enumerate(reader.pages):
        print(f"\nPage {i+1}")
        print(page.extract_text())
    logging.info("PDF text extracted")


# IMAGE TO PDF
def image_to_pdf():

    path = input("Enter image path: ")
    output = input("Enter output PDF name: ")

    image = Image.open(path).convert("RGB")
    image.save(output)

    logging.info("Image converted to PDF")
    print("Image converted to PDF!")

# DELETE PDF PAGE
def delete_page():

    path = input("Enter PDF path: ")
    page_num = int(input("Enter page number to delete: "))

    reader = PdfReader(path)
    writer = PdfWriter()

    for i, page in enumerate(reader.pages):

        if i != page_num - 1:
            writer.add_page(page)

    with open("Deleted.pdf", "wb") as file:
        writer.write(file)
    logging.info("PDF page deleted")
    print("Page deleted!")


# REARRANGE PDF
def rearrange_pdf():

    path = input("Enter PDF path: ")
    reader = PdfReader(path)
    writer = PdfWriter()

    print("Enter page order (example: 2,1,3)")
    order = input("Order: ")

    order = [int(x.strip()) - 1 for x in order.split(",")]

    for i in order:
        writer.add_page(reader.pages[i])

    with open("Rearranged.pdf", "wb") as file:
        writer.write(file)
    logging.info("PDF rearranged")
    print("PDF rearranged!")

# MERGE TWO PDFs
def merge_pdf():

    path1 = input("Enter first PDF path: ")
    path2 = input("Enter second PDF path: ")

    reader1 = PdfReader(path1)
    reader2 = PdfReader(path2)

    writer = PdfWriter()

    for page in reader1.pages:
        writer.add_page(page)

    for page in reader2.pages:
        writer.add_page(page)

    with open("Merged.pdf", "wb") as file:
        writer.write(file)
    logging.info("PDFs merged")
    print("PDFs merged!")


# SPLIT PDF
def split_pdf():

    path = input("Enter PDF path: ")
    reader = PdfReader(path)

    for i, page in enumerate(reader.pages):

        writer = PdfWriter()
        writer.add_page(page)

        with open(f"part{i+1}.pdf", "wb") as file:
            writer.write(file)
    logging.info("PDF split")
    print("PDF split into individual pages!")


# INSERT IMAGE INTO PDF
def insert_image():

    path = input("Enter PDF path: ")
    image_path = input("Enter image path: ")

    reader = PdfReader(path)
    writer = PdfWriter()

    image = Image.open(image_path).convert("RGB")
    image.save("temp_image.pdf")

    image_pdf = PdfReader("temp_image.pdf")

    if len(reader.pages) > 0:
        writer.add_page(reader.pages[0])

    if len(image_pdf.pages) > 0:
        writer.add_page(image_pdf.pages[0])

    for page in reader.pages[1:]:
        writer.add_page(page)

    with open("Inserted.pdf", "wb") as file:
        writer.write(file)
    logging.info("Image inserted into PDF")
    print("Image inserted into PDF!")


# ROTATE PDF
def rotate_pdf():

    path = input("Enter PDF path: ")
    angle = int(input("Enter the angle:"))
    if angle % 90 != 0:
      print("Invalid angle")
      return
    reader = PdfReader(path)
    writer = PdfWriter()

    for page in reader.pages:
        page.rotate(angle)
        writer.add_page(page)

    with open("Rotated.pdf", "wb") as file:
        writer.write(file)
    logging.info("PDF rotated to %s",angle)
    print("PDF rotated!")


# ADD PASSWORD
def add_password():

    path = input("Enter PDF path: ")
    password = input("Enter password: ")

    reader = PdfReader(path)
    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    writer.encrypt(password)

    with open("Protected.pdf", "wb") as file:
        writer.write(file)
    logging.info("PDF password added")
    print("Password added!")


# DECRYPT PDF
def decrypt_pdf():

    path = input("Enter protected PDF path: ")
    password = input("Enter password: ")

    reader = PdfReader(path)

    result = reader.decrypt(password)

    if not result:
        print("Incorrect password!")
        return

    writer = PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    with open("Unlocked.pdf", "wb") as file:
        writer.write(file)
    logging.info("PDF decrypted")
    print("PDF unlocked!")


# MULTIPLE IMAGES TO ONE PDF
def multiple_images_to_pdf():

    paths = input("Enter image paths separated by commas: ")

    paths = [x.strip() for x in paths.split(",")]

    images = []

    for path in paths:
        image = Image.open(path).convert("RGB")
        images.append(image)

    images[0].save(
        "Multiple.pdf",
        save_all=True,
        append_images=images[1:]
    )
    logging.info("Multiple images converted to PDF")
    print("Multiple images converted into one PDF!")


# EXIT
def exit_tool():
    print("Exiting PDF Tool...")
    print("Thank you!")


# MAIN MENU
def main():

    while True:

        print("\n-----------------------------")
        print("|         PDF TOOL          |")
        print("-----------------------------")

        print("1. Extract PDF Text")
        print("2. Image to PDF")
        print("3. Delete PDF Page")
        print("4. Rearrange PDF")
        print("5. Merge PDFs")
        print("6. Split PDF")
        print("7. Insert Image into PDF")
        print("8. Rotate PDF")
        print("9. Add Password")
        print("10. Decrypt PDF")
        print("11. Multiple Images to PDF")
        print("12. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            extract_text()

        elif choice == "2":
            image_to_pdf()

        elif choice == "3":
            delete_page()

        elif choice == "4":
            rearrange_pdf()

        elif choice == "5":
            merge_pdf()

        elif choice == "6":
            split_pdf()

        elif choice == "7":
            insert_image()

        elif choice == "8":
            rotate_pdf()

        elif choice == "9":
            add_password()

        elif choice == "10":
            decrypt_pdf()

        elif choice == "11":
            multiple_images_to_pdf()

        elif choice == "12":
            exit_tool()
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()

logging.info("Testing PDF Tool logging")

import os
print(os.path.exists("/content/pdf_tool.log"))

import sqlite3

# Connect to database
conn = sqlite3.connect("/content/pdf_tool.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS pdf_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    operation TEXT,
    input_file TEXT,
    output_file TEXT
)
""")

# Save changes
conn.commit()

# Close connection
conn.close()

print("Database created successfully!")