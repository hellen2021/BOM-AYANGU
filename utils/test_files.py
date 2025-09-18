import os

# Base directory for test data
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST_DATA_PATH = os.path.join(BASE_DIR, "test_data")

# File paths
PASSPORT_PHOTO = os.path.join(TEST_DATA_PATH, "passport_photo.jpg")
KRA_PIN = os.path.join(TEST_DATA_PATH, "sample_document.pdf")
TAX_COMPLIANCE = os.path.join(TEST_DATA_PATH, "sample_document.pdf")
PWD_CERTIFICATE = os.path.join(TEST_DATA_PATH, "sample_document.pdf")
TAX_RETURN = os.path.join(TEST_DATA_PATH, "sample_document.pdf")
BANK_UPLOAD = os.path.join(TEST_DATA_PATH, "sample_document.pdf")
ALLOCATION_UPLOAD = os.path.join(TEST_DATA_PATH, "sample_document.pdf")