import sys
import os

# Add parent directory (nlp-service) to sys.path so imports work cleanly
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)
