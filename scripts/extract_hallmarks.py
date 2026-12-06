import cv2
import os

INPUT_DIR = r"Z:\HallmarkSearch\output"

CROP_DIR = r"Z:\HallmarkSearch\crops"

os.makedirs(
    CROP_DIR,
    exist_ok=True
)

for filename in os.listdir(INPUT_DIR):

    if not filename.lower().endswith(".jpg"):
        continue

    image_path = os.path.join(
        INPUT_DIR,
        filename
    )

    image = cv2.imread(
        image_path
    )

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    thresh = cv2.threshold(
        gray,
        200,
        255,
        cv2.THRESH_BINARY_INV
    )[1]

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    count = 0

    for contour in contours:

        x,y,w,h = cv2.boundingRect(
            contour
        )

        area = w*h

        if area < 500:
            continue

        crop = image[
            y:y+h,
            x:x+w
        ]

        count += 1

        crop_file = os.path.join(
            CROP_DIR,
            f"{filename}_{count}.jpg"
        )

        cv2.imwrite(
            crop_file,
            crop
        )

    print(
        filename,
        count
    )