def smart_hall_booking(requests):
    sorted_requests = sorted(requests, key=lambda x: x[2])
    selected = [sorted_requests[0]]
    last_finish = sorted_requests[0][2]
    for i in range(1, len(sorted_requests)):
        if sorted_requests[i][1] >= last_finish:
            selected.append(sorted_requests[i])
            last_finish = sorted_requests[i][2]
    return selected

lectures = [
    ("Algorithms", 8, 10),
    ("Databases", 9, 11),
    ("OS", 10, 12),
    ("AI", 11, 13),
    ("Security", 12, 14),
    ("Networks", 9, 14),
    ("ML", 13, 16),
    ("Compilers", 14, 16)
]

result = smart_hall_booking(lectures)
for name, start, finish in result:
    print(f"{name}: {start} - {finish}")
