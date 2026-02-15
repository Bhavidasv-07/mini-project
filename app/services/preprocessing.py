from pathlib import Path


def preprocess_image(file_path: Path) -> Path:
    try:
        import cv2
    except ImportError:
        return file_path

    image = cv2.imread(str(file_path))
    if image is None:
        return file_path

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    denoised = cv2.fastNlMeansDenoising(gray)
    _, binary = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    output_path = file_path.with_name(f"preprocessed_{file_path.name}")
    cv2.imwrite(str(output_path), binary)
    return output_path
