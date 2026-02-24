def read_file(path):
    """
    Read and return the contents of a text file.
    
    Args:
        path (str): The file path to read
        
    Returns:
        str: The contents of the file
    """
    with open(path, "r") as f:
        return f.read()
