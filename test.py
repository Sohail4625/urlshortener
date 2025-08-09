from datetime import datetime, timedelta
import requests

url = "http://127.0.0.1:8000/short"
data = {
    "url": "https://www.github.com"
}

# Initialize total time as timedelta
total_time = timedelta(0)

# Perform the test 5 times
for j in range(5):
    start_time = datetime.now()
    
    # Send 100 POST requests in one go
    for i in range(100):
        response = requests.get(url)
    
    end_time = datetime.now()
    
    # Add the duration for this iteration
    total_time += (end_time - start_time)

# Calculate the average time by dividing by 5
average_time = total_time / 5

# Print the average time per test
print("Average time per 100 requests:", average_time)
