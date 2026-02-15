# Automatically import all tests in this directory so they get registered.
import os
import glob
import importlib

# Get list of all .py files in this directory (excluding __init__.py)
modules = glob.glob(os.path.join(os.path.dirname(__file__), "*.py"))
__all__ = [os.path.basename(f)[:-3] for f in modules if os.path.basename(f) != "__init__.py"]

# Explicitly import them to trigger decorators
for module in __all__:
    importlib.import_module(f".{module}", package=__name__)
