def job_scheduling(jobs):
    # Urutkan berdasarkan profit menurun
    jobs.sort(key=lambda x: x[2], reverse=True)
    
    max_deadline = max(jobs, key=lambda x: x[1])[1]
    slot = [None] * max_deadline
    total_profit = 0

    for job_id, deadline, profit in jobs:
        for i in range(deadline - 1, -1, -1):
            if slot[i] is None:
                slot[i] = job_id
                total_profit += profit
                break

    return slot, total_profit


# Data
jobs = [
    ('J1', 2, 100),
    ('J2', 1, 19),
    ('J3', 2, 27),
    ('J4', 1, 25),
    ('J5', 3, 15)
]

jadwal, total = job_scheduling(jobs)

print("Jadwal pekerjaan :", jadwal)
print("Total profit     :", total)
