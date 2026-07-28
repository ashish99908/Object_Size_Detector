# Import Libraries
import cv2
import numpy as np
from utils import order_points, A4_WIDTH_CM


# Detect A4 Paper
def find_paper(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    _, thresh = cv2.threshold(
        blur,
        0,
        255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if not contours:
        return None

    paper = max(contours, key=cv2.contourArea)

    peri = cv2.arcLength(paper, True)

    approx = cv2.approxPolyDP(
        paper,
        0.02 * peri,
        True
    )

    if len(approx) != 4:
        return None

    return approx.reshape(4, 2)


# Process Image
def process_image(image):

    paper = find_paper(image)

    if paper is None:
        return None, "A4 paper not detected."

    rect = order_points(paper)

    scale = 10

    width = int(A4_WIDTH_CM * scale)
    height = int(29.7 * scale)

    dst = np.array([
        [0, 0],
        [width - 1, 0],
        [width - 1, height - 1],
        [0, height - 1]
    ], dtype="float32")

    matrix = cv2.getPerspectiveTransform(
        rect,
        dst
    )

    warped = cv2.warpPerspective(
        image,
        matrix,
        (width, height)
    )

    margin = 5

    warped = warped[
        margin:height-margin,
        margin:width-margin
    ]

    pixels_per_cm = scale
    gray = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    _, thresh = cv2.threshold(
        blur,
        0,
        255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )

    kernel = np.ones((5, 5), np.uint8)

    thresh = cv2.morphologyEx(
        thresh,
        cv2.MORPH_OPEN,
        kernel
    )

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if not contours:
        return None, "Object not detected."

    obj = max(contours, key=cv2.contourArea)

    if cv2.contourArea(obj) < 500:
        return None, "Object not detected."

    rect = cv2.minAreaRect(obj)

    w, h = rect[1]

    width_cm = round(min(w, h) / pixels_per_cm, 2)
    height_cm = round(max(w, h) / pixels_per_cm, 2)
    area_cm = round(width_cm * height_cm, 2)

    box = cv2.boxPoints(rect)
    box = np.intp(box)

    cv2.drawContours(
        warped,
        [box],
        0,
        (0, 255, 0),
        3
    )

    cv2.putText(
        warped,
        f"Width : {width_cm} cm",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        warped,
        f"Height : {height_cm} cm",
        (10, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    cv2.putText(
        warped,
        f"Area : {area_cm} cm²",
        (10, 90),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 0, 255),
        2
    )

    return {
        "image": warped,
        "width": width_cm,
        "height": height_cm,
        "area": area_cm
    }, None