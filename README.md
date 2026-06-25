# PDF Manipulator

A lightweight and robust Python tool designed to automate PDF management. It allows you to merge specific pages from multiple PDF files into a single document and selectively apply watermarks to designated pages.

## 🚀 Features

- **Selective Merging:** Combine specific pages from different PDFs using a clean dictionary-based configuration.
- **Dynamic Watermarking:** Apply a watermark background only to specified pages in the final output.
- **Input Validation:** Built-in validation to handle missing files, out-of-bounds page indices, and invalid data types gracefully.
- **Resource Management:** Uses Python context managers (`with` statements) to ensure safe file operations.

## 📁 Project Structure

```text
pdf-manipulator/
│
├── documents/              # Place your input PDFs and watermark here
├── manipulador_pdf.py      # Core class containing the PDF logic
└── main.py                 # Script to configure and run the process
```

## 🛠️ Requirements

Make sure you have Python 3.x installed. This project relies on `PyPDF2`.

Install the required dependency via terminal:
```bash
pip install PyPDF2
```

## 💻 How to Use

1. Clone this repository to your local machine.
2. Create a folder named `documents` in the root directory.
3. Place your target PDFs and your watermark PDF inside the `documents` folder.
4. Run the script:
```bash
python main.py
```

## 📝 Code Configuration Example

Inside `main.py`, you can easily customize the files, pages, and watermark targets:

```python
# Define which pages to extract from each PDF
input_structure = {
    "sample1.pdf":,        # Extracts the 1st page
    "sample2.pdf":,  # Extracts the 1st, 2nd, and 3rd pages
}

# Define which pages of the final output should receive the watermark (0-indexed)
watermark_pages = [0, 2] # 1st and 3rd pages of the final PDF
```

## 📄 License

This project is licensed under the MIT License.
