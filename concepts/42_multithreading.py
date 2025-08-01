"""
python supports both

1) multithreading
    Library Documentation: https://docs.python.org/3/library/threading.html

2) multiprocessing
    Library Documentation: https://docs.python.org/3/library/multiprocessing.html
"""

"""
When we run this program, this program will run as one process. This we can
check in task-manager
"""

"""
To speedup: 

multithreading:
    - We can split one-program i.e, one-process into smaller-programs called threads
        and run
    - In python, multithreading is not parallel
    - If one thread is waiting for some resource then during that waiting time, another
        thread will execute.
        SO, we are making use threads waiting time. 

multiprocessing:
    - We can split one-program into smaller-programs and we can create SEPARATE process
        for each smaller program and run parallelly
    - In python, multiprocessing is parallel 

NOTE: If we want parallel processing, we need to use multiprocessing
"""

"""
We are discussing on multithreading
"""
print("WITHOUT multithreading")
print("-"*20)
# -----------------
import time

start_time = time.time()

def my_txt_file_function(input_files_list):
    for each_file in input_files_list:
        print("Processing TEXT file: ", each_file)

def my_json_file_function(input_files_list):
    for each_file in input_files_list:
        print("Processing JSON file: ", each_file)


my_text_files = ["text_file_1.txt", "text_file_2.txt", "text_file_3.txt"]
my_json_files = ["json_file_1.json", "json_file_2.json", "json_file_3.json"]

my_txt_file_function(my_text_files)
my_json_file_function(my_json_files)

end_time = time.time()

print("Time Taken: ", end_time - start_time)

print("#"*40, end="\n\n")
##############################

print("USING multithreading")
print("-"*20)
# -----------------
import time

start_time = time.time()

def my_txt_file_function(input_files_list):
    for each_file in input_files_list:
        print("Processing TEXT file: ", each_file)

def my_json_file_function(input_files_list):
    for each_file in input_files_list:
        print("Processing JSON file: ", each_file)


my_text_files = ["text_file_1.txt", "text_file_2.txt", "text_file_3.txt"]
my_json_files = ["json_file_1.json", "json_file_2.json", "json_file_3.json"]

from threading import Thread

my_txt_file_function_thread = Thread(target=my_txt_file_function, args=(my_text_files,))
my_json_file_function_thread = Thread(target=my_json_file_function, args=(my_json_files,))

my_txt_file_function_thread.start()
my_json_file_function_thread.start()
# Both will just start() the thread and proceed to next line,
# it will not wait for that thread to complete

my_txt_file_function_thread.join() # Wait here, till this thread completes it execution
my_json_file_function_thread.join() # Wait here, till this thread completes it execution

end_time = time.time()

print("Time Taken: ", end_time - start_time)

print("#"*40, end="\n\n")
##############################

print("WITH DELAY: WITHOUT multithreading")
print("-"*20)
# -----------------
import time

start_time = time.time()

def my_txt_file_function(input_files_list):
    for each_file in input_files_list:
        print("Processing TEXT file: ", each_file)
        time.sleep(0.1)

def my_json_file_function(input_files_list):
    for each_file in input_files_list:
        print("Processing JSON file: ", each_file)
        time.sleep(0.1)


my_text_files = ["text_file_1.txt", "text_file_2.txt", "text_file_3.txt"]
my_json_files = ["json_file_1.json", "json_file_2.json", "json_file_3.json"]

my_txt_file_function(my_text_files)
my_json_file_function(my_json_files)

end_time = time.time()

print("Time Taken: ", end_time - start_time)

print("#"*40, end="\n\n")
##############################

print("WITH DELAY: USING multithreading")
print("-"*20)
# -----------------
import time

start_time = time.time()

def my_txt_file_function(input_files_list):
    for each_file in input_files_list:
        print("Processing TEXT file: ", each_file)
        time.sleep(0.1)

def my_json_file_function(input_files_list):
    for each_file in input_files_list:
        print("Processing JSON file: ", each_file)
        time.sleep(0.1)


my_text_files = ["text_file_1.txt", "text_file_2.txt", "text_file_3.txt"]
my_json_files = ["json_file_1.json", "json_file_2.json", "json_file_3.json"]

from threading import Thread

my_txt_file_function_thread = Thread(target=my_txt_file_function, args=(my_text_files,))
my_json_file_function_thread = Thread(target=my_json_file_function, args=(my_json_files,))

my_txt_file_function_thread.start()
my_json_file_function_thread.start()
# Both will just start() the thread and proceed to next line,
# it will not wait for that thread to complete

my_txt_file_function_thread.join() # Wait here, till this thread completes it execution
my_json_file_function_thread.join() # Wait here, till this thread completes it execution

end_time = time.time()

print("Time Taken: ", end_time - start_time)

print("#"*40, end="\n\n")
##############################
