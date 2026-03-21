import random
import math

IDLE = 0
BUSY = 1
Q_LIMIT = 100

# Globals
server_status = IDLE
num_in_q = 0
time_arrival = [0.0] * (Q_LIMIT + 1)

sim_time = 0.0
time_last_event = 0.0

num_custs_delayed = 0
total_of_delays = 0.0
area_num_in_q = 0.0
area_server_status = 0.0

time_next_event = [0.0, 0.0, 0.0]
next_event_type = 0

mean_interarrival = 1.0
mean_service = 0.5
num_delays_required = 10


def expon(mean):
    return -mean * math.log(random.random())



# INITIALIZE

def initialize():
    global sim_time, server_status, num_in_q, time_last_event
    global num_custs_delayed, total_of_delays
    global area_num_in_q, area_server_status
    global time_next_event

    sim_time = 0.0
    server_status = IDLE
    num_in_q = 0
    time_last_event = 0.0

    num_custs_delayed = 0
    total_of_delays = 0.0
    area_num_in_q = 0.0
    area_server_status = 0.0

    # Schedule first arrival
    time_next_event[1] = sim_time + expon(mean_interarrival)

    # No departure yet
    time_next_event[2] = float('inf')



# TIMING

def timing():
    global sim_time, next_event_type

    min_time = float('inf')
    next_event_type = 0

    for i in [1, 2]:
        if time_next_event[i] < min_time:
            min_time = time_next_event[i]
            next_event_type = i

    if next_event_type == 0:
        print("Event list empty")
        exit(1)

    sim_time = min_time


# UPDATE STATS

def update_time_avg_stats():
    global time_last_event, area_num_in_q, area_server_status

    time_since_last = sim_time - time_last_event
    time_last_event = sim_time

    area_num_in_q += num_in_q * time_since_last
    area_server_status += server_status * time_since_last



# ARRIVAL

def arrive():
    global num_in_q, server_status, num_custs_delayed
    global total_of_delays

    # Schedule next arrival
    time_next_event[1] = sim_time + expon(mean_interarrival)

    if server_status == BUSY:
        num_in_q += 1

        if num_in_q > Q_LIMIT:
            print("Queue overflow")
            exit(2)

        time_arrival[num_in_q] = sim_time

    else:
        delay = 0.0
        total_of_delays += delay

        num_custs_delayed += 1
        server_status = BUSY

        # Schedule departure
        time_next_event[2] = sim_time + expon(mean_service)



# DEPARTURE

def depart():
    global num_in_q, server_status, num_custs_delayed
    global total_of_delays

    if num_in_q == 0:
        server_status = IDLE
        time_next_event[2] = float('inf')

    else:
        num_in_q -= 1

        delay = sim_time - time_arrival[1]
        total_of_delays += delay

        num_custs_delayed += 1

        # Schedule next departure
        time_next_event[2] = sim_time + expon(mean_service)

        # Shift queue
        for i in range(1, num_in_q + 1):
            time_arrival[i] = time_arrival[i + 1]



# REPORT

def report():
    print("\nAverage delay in queue:",
          total_of_delays / num_custs_delayed)

    print("Average number in queue:",
          area_num_in_q / sim_time)

    print("Server utilization:",
          area_server_status / sim_time)

    print("Time simulation ended:", sim_time)


# MAIN

def main():
    initialize()

    while num_custs_delayed < num_delays_required:
        timing()
        update_time_avg_stats()

        if next_event_type == 1:
            arrive()
        elif next_event_type == 2:
            depart()

    report()


# Run simulation
main()
