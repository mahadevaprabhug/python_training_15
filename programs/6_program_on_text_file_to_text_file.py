"""
Get data from sample_data.txt

then

extract
IP
DATE
URL

then

write extracted to log_report_3.txt

Expected log_report_3.txt file content
------------------
    IP                          DATE                        URL
123.123.123.123     26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000         http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF
123.123.123.123     26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123     26/Apr/2000         http://www.jafsoft.com/asctortf/
------------------
"""

print("Get data from sample_data.txt")
print("-"*20)
# -----------------

my_sample_data_file_handle = open(file="sample_data.txt", mode="r")
my_sample_data_file_content = my_sample_data_file_handle.readlines()
my_sample_data_file_handle.close()

print(my_sample_data_file_content)

print("#"*40, end="\n\n")
##############################

print("Extract Info and print")
print("-"*20)
# -----------------

for each_line in my_sample_data_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")

        ip = sp[0]

        raw_date = sp[3]
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        raw_url = sp[10]
        final_url = raw_url[1:-1]
        print(ip, dt, final_url, sep="\t\t")

print("#"*40, end="\n\n")
##############################

print("Extract Info and write to log_report_3.txt")
print("-"*20)
# -----------------

my_log_report_file_handle = open(file="log_report_3.txt", mode="w")

# Write Heading
print("IP", "DATE", "URL", sep="\t", file=my_log_report_file_handle)

for each_line in my_sample_data_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")

        ip = sp[0]

        raw_date = sp[3]
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        raw_url = sp[10]
        final_url = raw_url[1:-1]
        print(ip, dt, final_url, sep="\t", file=my_log_report_file_handle)

my_log_report_file_handle.close()

print("Created log_report_3.txt, Please check")

print("#"*40, end="\n\n")
##############################


print("Extract Info and write to log_report_4.csv")
print("-"*20)
# -----------------

my_log_report_file_handle = open(file="log_report_4.csv", mode="w")

# Write Heading
print("IP", "DATE", "URL", sep=",", file=my_log_report_file_handle)

for each_line in my_sample_data_file_content:
    if each_line.startswith("123"):
        sp = each_line.split(" ")

        ip = sp[0]

        raw_date = sp[3]
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index:end_index]

        raw_url = sp[10]
        final_url = raw_url[1:-1]
        print(ip, dt, final_url, sep=",", file=my_log_report_file_handle)

my_log_report_file_handle.close()

print("Created log_report_4.csv, Please check")

print("#"*40, end="\n\n")
##############################
