import os


UPLOAD_FOLDER = "uploads"


def save_uploaded_file(uploaded_file):
    """
    Saves the uploaded file into the uploads folder.
    Returns the saved file path.
    """

    # Create uploads folder if it doesn't exist
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # File path
    file_path = os.path.join(UPLOAD_FOLDER, uploaded_file.name)

    # Save file
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path