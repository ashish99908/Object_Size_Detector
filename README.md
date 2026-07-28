# 📏 Object Size Detector Using OpenCV

## Overview

The **Object Size Detector Using OpenCV** is a simple mini project developed using **Python**, **OpenCV**, and **Streamlit**. It measures the **Width**, **Height**, and **Area** of an object placed on an **A4 sheet**. The A4 paper is used as a reference to convert pixel measurements into real-world centimetres.

This project uses only basic image processing techniques and does not require any Machine Learning or Deep Learning models.

---

## Features

- Upload an image
- Automatic A4 paper detection
- Perspective correction
- Object detection
- Measure Width and Height in centimetres
- Calculate object area
- Display measured image
- Download the result image

---

## Technologies Used

- Python
- Streamlit
- OpenCV
- NumPy
- Pillow

---

## Image Processing Techniques

The project uses the following OpenCV techniques:

- Grayscale Conversion
- Gaussian Blur
- Otsu Thresholding
- Contour Detection
- Perspective Transformation
- Object Measurement

---

## Project Structure

```text
Object_Size_Detector/
│
├── app.py
├── detector.py
├── utils.py
├── requirements.txt
└── README.md
```

---

## How It Works

1. Upload an image containing an object placed on an A4 sheet.
2. Detect the A4 paper.
3. Apply perspective correction.
4. Detect the object on the paper.
5. Calculate the Width and Height.
6. Calculate the Area.
7. Display the result.
8. Download the processed image.

---

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Run the Project

Start the Streamlit application:

```bash
streamlit run app.py
```

After running the command, open the URL shown in the terminal (usually):

```text
http://localhost:8501
```

---

## Input Requirements

For accurate measurements:

- Use a white A4 sheet.
- Place the object completely on the paper.
- Ensure all four corners of the A4 sheet are visible.
- Capture the image from a top view.
- Use good lighting.
- Avoid shadows and reflections.

---

## Output

The application displays:

- Processed Image
- Width (cm)
- Height (cm)
- Area (cm²)

Users can also download the processed image.

---

## Limitations

- Works best with one object at a time.
- Requires the complete A4 paper to be visible.
- Accuracy may decrease if the image is tilted or poorly lit.

---

## Future Improvements

- Live camera support
- Multiple object detection
- Automatic object identification
- Export measurements to PDF or Excel

---

## Conclusion

This project demonstrates how basic image processing techniques in OpenCV can be used to measure the dimensions of an object accurately using an A4 sheet as a reference. It is a beginner-friendly project suitable for learning computer vision concepts and practical OpenCV applications.