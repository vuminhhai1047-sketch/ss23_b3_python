



from datetime import datetime , timedelta
from package.manager import check_id as ci


def calculator(flights):
    print('----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----')
    while True:
        id_input = input('Nhập mã chuyến bay cần tính:').strip().upper()
        index = ci(flights , id_input)
        if index == -1:
            print('Mã chuyến bay không tồn tài - Xin vui lòng nhập lại')
        else:
            break
    depart_datetime  = datetime.strptime(
        flights[index]['depart_time'],
        "%Y-%m-%d %H:%M:%S"
    )
    eta = depart_datetime  + timedelta(minutes = flights[index]['duration_min'])
    print(f'-> Chuyến bay {id_input} cất cánh lúc:' , depart_datetime)
    print(f'-> Thời gian hạ cánh dự kiến (ETA):' , eta)

