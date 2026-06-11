# QR Code Generator and Scanner

A beginner-friendly Python project that allows users to generate and scan QR codes. The application supports bulk QR code generation, custom file names, and QR code scanning using OpenCV.

## Features

* Generate single or multiple QR codes
* Save QR codes as PNG images
* Custom file naming option
* Automatic timestamp-based file names
* Scan existing QR code images
* User-friendly menu system
* Error handling for invalid inputs
* Automatically creates output folder

## Technologies Used

* Python
* qrcode
* Pillow
* OpenCV

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/qr-code-generator-python.git
cd qr-code-generator-python
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Requirements

```text
qrcode
Pillow
opencv-python
```

## Usage

Run the application:

```bash
python main.py
```

### Menu Options

1. Generate QR Codes
2. Scan QR Code
3. Exit

### Generate QR Code

* Enter the number of QR codes to generate.
* Provide text or URLs.
* Choose custom file names or use automatic names.
* Generated images are saved inside the `generated_qr` folder.

### Scan QR Code

* Select option 2.
* Enter the path of an existing QR code image.
* The program displays the decoded content.

## Project Structure

```text
qr-code-generator/
│
├── main.py
├── requirements.txt
├── README.md
└── generated_qr/
```

## Example Output

```text
1. Generate QR Codes
2. Scan QR Code
3. Exit

Enter your choice: 1

How many QR codes do you want to generate? 2

QR Code saved successfully!
```

## Future Improvements

* GUI using Tkinter
* Colored QR codes
* QR code logo embedding
* Export generation history
* Batch scanning support

## Author

Akshay Krishna C
B.Tech Computer Science Student
