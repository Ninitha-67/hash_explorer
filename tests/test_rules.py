import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from rules import generate_variants
def test_variants():
    v = generate_variants('pass')
    assert 'Pass' in v or 'pass123' in v
