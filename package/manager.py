

from datetime import datetime

def check_id(flights , id_input):
    for index , values in enumerate(flights):
        if id_input == values['flight_id']:
            return index
    return -1

def add_new_flight(flights):
    while True:
        input_id = input('Nhập mã chuyến bay:').strip().upper()
        if check_id(flights , input_id) != -1:
            print('Mã chuyến bay đã bị trùng - Xin vui lòng nhập lại')
        else:
            break
    while True:
        try:
            number_passengers = int(input('Nhập số lượng hành khách:'))
            if number_passengers < 0:
                print('Số lượng hành khách không hợp lệ - Xin vui lòng nhập lại')
            else:
                break
        except ValueError:
            print('Bạn phải nhập số - Xin vui lòng nhập lại')
    while True:
        time_fly = input('Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS):')
        try:
            datetime.strptime(
                time_fly , "%Y-%m-%d %H:%M:%S"
            )

            break
        except ValueError:
            print('Lỗi - Thời gian không hợp lệ!\n'
                "Định dạng đúng: YYYY-MM-DD HH:MM:SS"
            )
    while True:
        try:
            minutes_input = int(input('Nhập số phút bay:'))
            if minutes_input < 0:
                print('Bạn phải nhập số phút lớn hơn 0')
            else:
                break
        except ValueError:
            print('Bạn phải nhập số')
    
    flights.append(
        {
            'flight_id' : input_id,
            'passengers' : number_passengers,
            'depart_time' : time_fly,
            'duration_min' : minutes_input
        }
    )
    print('Đã thêm chuyến bay thành công')