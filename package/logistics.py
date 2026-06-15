



import math


def display(flights):
    print('----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----')
    for index , values in enumerate(flights , start = 1):
        container = values['passengers'] / 10
        print(f"{index}. Mã:{values['flight_id'] :<10} | Số khách: {values['passengers'] :<10} | Khởi hành: {values['depart_time']} | Dự phòng: {math.ceil(container)} thùng nước | Số phút: {values['duration_min']}")
