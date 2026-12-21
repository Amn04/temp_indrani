from flask import Flask

app = Flask(__name__)

high_priority_queue_1 = []
medium_priority_queue = []
low_priority_queue = []

db = []  # Simulated database for storing jobs

def execute_job(high_priority_queue, medium_priority_queue, low_priority_queue):
    while True:
        if high_priority_queue:
            job = high_priority_queue.pop(0)
            # Execute high priority job
            print(f"Executing high priority job: {job}")
        elif medium_priority_queue:
            job = medium_priority_queue.pop(0)
            # Execute medium priority job
            print(f"Executing medium priority job: {job}")
        elif low_priority_queue:
            job = low_priority_queue.pop(0)
            # Execute low priority job
            print(f"Executing low priority job: {job}")
        else:
            break  # No jobs to execute

def queue_job(priority, job_type, data, arguments, job_execution_time):
    if priority == "high" and job_execution_time <60:
        # Add job to high priority queue immidetattly for execution
        # async add to db
        high_priority_queue.append((job_type, data, arguments, job_execution_time))
        db.append((job_type, data, arguments, job_execution_time)) #async add to db
        
    elif priority == "medium" and job_execution_time < 60:
        # Add job to medium priority queue for execution
        medium_priority_queue.append((job_type, data, arguments, job_execution_time))
        db.append((job_type, data, arguments, job_execution_time)) #async add to db
        
    elif priority == "low" and job_execution_time < 60:
        # Add job to low priority queue for execution
        low_priority_queue.append((job_type, data, arguments, job_execution_time))
        db.append((job_type, data, arguments, job_execution_time)) #async add to db
    else: 
        db.append((job_type, data, arguments, job_execution_time)) #async add to db

@app.route("/submit_job", methods=["POST"])
def submit_job():
    priority = request.form.get("priority")
    job_type = request.form.get("job_type")
    data = request.form.get("data")
    arguments = request.form.get("arguments")
    job_execution_time = request.form.get("job_execution_time")

    # valdiation layer

    # types

    queue_job(priority, job_type, data, arguments, job_execution_time)    
    return "Job submitted successfully!"
