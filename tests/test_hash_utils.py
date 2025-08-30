import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from hash_utils import hash_text, identify_hash

def test_hash_and_identify():
    h = hash_text('hello', 'md5')
    assert identify_hash(h) == 'md5'
