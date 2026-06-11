"""
QR Code Generator
-----------------
A simple program that turns text or a URL into a QR code image (PNG).
Supports single and bulk QR code generation.
"""

import os
import re
from datetime import datetime

import qrcode

# Name of the folder where QR code images are saved
OUTPUT_FOLDER = "generated_qr"

# Maximum characters allowed inside a QR code (keeps input reasonable)
MAX_QR_CONTENT_LENGTH = 2000

# Maximum length for a custom file name (not counting ".png")
MAX_FILENAME_LENGTH = 100

# Maximum QR codes allowed in one bulk run (prevents accidental huge batches)
MAX_BULK_COUNT = 50

# Characters that Windows does not allow in file names
INVALID_FILENAME_PATTERN = re.compile(r'[<>:"/\\|?*]')


def validate_qr_content(content):
    """
    Check whether text/URL content is valid for a QR code.

    Args:
        content (str): The text the user wants to encode.

    Returns:
        tuple: (True/False, error message or empty string)
    """
    if not content:
        return False, "Input cannot be empty."

    if len(content) > MAX_QR_CONTENT_LENGTH:
        return (
            False,
            f"Input is too long ({len(content)} characters). "
            f"Maximum allowed is {MAX_QR_CONTENT_LENGTH}.",
        )

    return True, ""


def get_qr_count():
    """
    Ask the user how many QR codes they want to create.

    Returns:
        int: A valid count between 1 and MAX_BULK_COUNT.
    """
    prompt = "How many QR codes do you want to generate? "

    while True:
        user_input = input(prompt).strip()

        # isdigit() checks that the input is a whole number like "3", not "3.5" or "abc"
        if not user_input.isdigit():
            print("Error: Please enter a whole number (for example: 1, 3, or 5).\n")
            continue

        count = int(user_input)

        if count < 1:
            print("Error: You must generate at least 1 QR code.\n")
            continue

        if count > MAX_BULK_COUNT:
            print(f"Error: Maximum allowed in one batch is {MAX_BULK_COUNT}.\n")
            continue

        return count


def get_qr_content(item_number=None):
    """
    Ask the user to type text or a URL that will go inside the QR code.

    Args:
        item_number (int, optional): Used in bulk mode to label each QR code
                                     (example: "QR code #2 of 5").

    Returns:
        str: Valid, non-empty content to encode.
    """
    if item_number is None:
        prompt = "Enter text or a URL to encode in the QR code: "
    else:
        prompt = f"Enter text or URL for QR code #{item_number}: "

    content = input(prompt).strip()

    while True:
        is_valid, error_message = validate_qr_content(content)

        if is_valid:
            return content

        print(f"Error: {error_message} Please try again.\n")
        content = input(prompt).strip()


def is_valid_filename(name):
    """
    Check whether a custom file name is safe to use on Windows.

    Args:
        name (str): File name without the ".png" extension.

    Returns:
        tuple: (True/False, error message or empty string)
    """
    if not name or not name.strip():
        return False, "File name cannot be empty or only spaces."

    if len(name) > MAX_FILENAME_LENGTH:
        return False, f"File name must be {MAX_FILENAME_LENGTH} characters or fewer."

    if INVALID_FILENAME_PATTERN.search(name):
        return False, 'File name cannot contain these characters: \\ / : * ? " < > |'

    if ".." in name:
        return False, "File name cannot contain '..'"

    return True, ""


def get_file_name():
    """
    Ask the user for a custom PNG file name (single QR mode only).

    If the user presses Enter without typing anything, a timestamp is used
    automatically (example: qr_code_20260611_143000.png).

    Returns:
        str: A file name ending with ".png".
    """
    prompt = "Enter a file name (leave blank to use a timestamp): "
    custom_name = input(prompt).strip()

    if not custom_name:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        return f"qr_code_{timestamp}.png"

    if custom_name.lower().endswith(".png"):
        custom_name = custom_name[:-4].strip()

    while True:
        is_valid, error_message = is_valid_filename(custom_name)

        if is_valid:
            return f"{custom_name}.png"

        print(f"Error: {error_message}\n")
        custom_name = input(prompt).strip()

        if not custom_name:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            return f"qr_code_{timestamp}.png"

        if custom_name.lower().endswith(".png"):
            custom_name = custom_name[:-4].strip()


def create_batch_id():
    """
    Create a unique ID for a bulk batch using the current date and time.

    All files in the same bulk run share this ID so names stay unique
    and easy to group together (example: 20260611_143000).

    Returns:
        str: A timestamp string used in bulk file names.
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def build_bulk_file_name(index, batch_id):
    """
    Build an automatic file name for one QR code in a bulk batch.

    Args:
        index (int): Position in the batch (1, 2, 3, ...).
        batch_id (str): Shared timestamp for this bulk run.

    Returns:
        str: File name like "qr_20260611_143000_1.png".
    """
    return f"qr_{batch_id}_{index}.png"


def ensure_output_folder(folder_name=OUTPUT_FOLDER):
    """
    Create the output folder if it does not already exist.

    Args:
        folder_name (str): Name of the folder where QR images will be saved.

    Returns:
        str: The folder path.

    Raises:
        OSError: If the folder cannot be created (permissions, disk error, etc.).
    """
    os.makedirs(folder_name, exist_ok=True)
    return folder_name


def create_qr_code(data):
    """
    Build a QR code object from the given text or URL.

    Args:
        data (str): The content to encode inside the QR code.

    Returns:
        qrcode.QRCode: A ready-to-render QR code object.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )

    qr.add_data(data)
    qr.make(fit=True)

    return qr


def save_qr_code(qr, folder, file_name):
    """
    Save the QR code as a PNG file inside the given folder.

    Args:
        qr (qrcode.QRCode): The QR code to save.
        folder (str): Folder path where the PNG will be written.
        file_name (str): Name of the PNG file (must end with ".png").

    Returns:
        str: Full path to the saved PNG file.

    Raises:
        OSError: If the image cannot be written to disk.
    """
    image = qr.make_image(fill_color="black", back_color="white")
    file_path = os.path.join(folder, file_name)
    image.save(file_path)
    return file_path


def generate_single_qr_code(output_folder):
    """
    Generate one QR code with a custom or timestamp-based file name.

    Args:
        output_folder (str): Folder where the PNG will be saved.

    Returns:
        str: Path to the saved PNG file.
    """
    content = get_qr_content()
    file_name = get_file_name()
    qr = create_qr_code(content)
    saved_path = save_qr_code(qr, output_folder, file_name)
    print_success_message(saved_path)
    return saved_path


def generate_bulk_qr_codes(count, output_folder):
    """
    Generate multiple QR codes in a loop and save each one as a separate PNG.

    Args:
        count (int): How many QR codes to create.
        output_folder (str): Folder where all PNG files will be saved.

    Returns:
        list: Paths to every saved PNG file, in order.
    """
    # One batch ID is shared by all files in this run
    batch_id = create_batch_id()
    saved_paths = []

    print(f"\nBulk mode: you will enter {count} text/URL values.\n")

    # Loop from 1 up to count (inclusive)
    # range(1, count + 1) gives: 1, 2, 3, ... count
    for index in range(1, count + 1):
        print(f"--- QR Code {index} of {count} ---")

        # Ask for this QR code's content (item_number shows which one we are on)
        content = get_qr_content(item_number=index)

        # Each file gets its own name: qr_BATCHID_1.png, qr_BATCHID_2.png, etc.
        file_name = build_bulk_file_name(index, batch_id)

        qr = create_qr_code(content)
        saved_path = save_qr_code(qr, output_folder, file_name)
        saved_paths.append(saved_path)

        print(f"  Saved as: {file_name}")

    print_bulk_success_message(saved_paths, output_folder)
    return saved_paths


def print_success_message(saved_path):
    """
    Show a clear success message with the exact location of the saved file.

    Args:
        saved_path (str): Relative or absolute path to the PNG file.
    """
    absolute_path = os.path.abspath(saved_path)

    print("\n" + "=" * 50)
    print("SUCCESS! Your QR code was created.")
    print("=" * 50)
    print(f"File name : {os.path.basename(saved_path)}")
    print(f"Saved to  : {absolute_path}")
    print("\nTip: Open the PNG and scan it with your phone camera or a QR app.")


def print_bulk_success_message(saved_paths, output_folder):
    """
    Show a summary after all bulk QR codes have been saved.

    Args:
        saved_paths (list): List of paths to each saved PNG file.
        output_folder (str): Folder where the files were written.
    """
    absolute_folder = os.path.abspath(output_folder)

    print("\n" + "=" * 50)
    print(f"SUCCESS! {len(saved_paths)} QR codes were created.")
    print("=" * 50)
    print(f"Folder: {absolute_folder}\n")
    print("Files created:")

    # Loop through every saved file and print its name
    for saved_path in saved_paths:
        print(f"  - {os.path.basename(saved_path)}")

    print("\nTip: Open the folder above to find and scan all your QR codes.")


def main():
    """Run the QR code generator in single or bulk mode."""
    print("=== QR Code Generator ===\n")

    try:
        # Ask how many QR codes the user wants (1 = single, 2+ = bulk)
        count = get_qr_count()

        output_folder = ensure_output_folder(OUTPUT_FOLDER)

        if count == 1:
            # Single mode: custom file name option is available
            generate_single_qr_code(output_folder)
        else:
            # Bulk mode: loop collects many inputs and saves separate files
            generate_bulk_qr_codes(count, output_folder)

    except OSError as error:
        print("\nFile system error: Could not save the QR code.")
        print(f"Details: {error}")

    except Exception as error:
        print("\nUnexpected error: Something went wrong while creating the QR code.")
        print(f"Details: {error}")


if __name__ == "__main__":
    main()
