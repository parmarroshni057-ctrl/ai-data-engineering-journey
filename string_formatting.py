file_name = "invoice.pdf"
valid_count = 8
rejected_count = 2
processing_time = 3.4567

print("File:", file_name)
print(f"Valid: {valid_count}, Rejected: {rejected_count}")
print("Total Documents: %d" %(valid_count + rejected_count))
print(f"Processing Time: {processing_time:.2f} seconds")

success_rate = 0.875
print(f"Success rate: {success_rate:.1%}")

