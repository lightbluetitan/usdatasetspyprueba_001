"""
Utility helpers for usdatasets.
"""

def format_dataset_name(name):
    """
    Format dataset names for display purposes.
    """
    return name.replace("_", " ").title()
