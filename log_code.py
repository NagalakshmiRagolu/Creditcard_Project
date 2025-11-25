import logging

def setup_logging(script_name):
    # Create a logger object
    logger = logging.getLogger(script_name)
    logger.setLevel(logging.DEBUG)

    # Create a file handler for the script
    handler = logging.FileHandler(r'C:\Users\nagalakshmiragolu\OneDrive\Desktop\DATA SCIENCE\credit_card_project\log_files\{script_name}.log',mode='w')
    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    return logger

