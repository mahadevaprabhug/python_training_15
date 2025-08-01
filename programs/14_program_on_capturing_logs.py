"""
logging library: to capture output in file
https://docs.python.org/3/library/logging.html
"""

print("Configure the logging library or logger")
print("-"*20)
# -----------------

import logging

logging.basicConfig(level=logging.DEBUG,
                    format='%(levelname)s : %(asctime)s : %(filename)s : %(message)s',
                    filename='my_program_logs.log',
                    filemode='w',
                    )

my_logger = logging.getLogger("my_logger")

print("Configuration of the logger is done.")
print("Now we can make use of my_logger start capturing the log")

print("#"*40, end="\n\n")
##############################

print("Testing my_logger")
print("-"*20)
# -----------------

my_logger.info("This is my info message")
my_logger.debug("This is my debug message")
my_logger.critical("This is my critical message")
my_logger.error("This is my error message")
my_logger.warning("This is my warning message")

# Instead of print function, we are using this

print("Testing my_logger log, captured in my_program_logs.log")

print("#"*40, end="\n\n")
##############################

print("Capturing log ")
print("-"*20)
# -----------------

try:
    my_logger.info("Reached try block")
    my_file_handle = open(file=r"D:\some\wrong\path.txt", mode="w") # ERROR
except Exception as e:
    my_logger.info("Reached except block")
    my_logger.error(f"Error message is: {e}" )
    my_logger.info("In this except block, we are writing logic to solve file open error")
    my_logger.info("like file-not-found, permission-error etc")
else:
    my_logger.info("Reached else block")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
finally:
    my_logger.info("Reached finally block")
    try:
        my_logger.info("Closing file handle")
        my_file_handle.close()
    except Exception as e:
        my_logger.info("Not able to close file handle")
        my_logger.error(f"Error message is: {e}")

print("Captured program log in my_program_logs.log")

print("#"*40, end="\n\n")
##############################
