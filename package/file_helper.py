




import os


def create_log_folder(flights):
    print('------ KHỞI TẠO THƯ MỤC HỆ THỐNG --------')

    folder_name = 'aviation_logs'

    if os.path.exists(folder_name):
        print(f"[SYSTEM] Thư mục '{folder_name}' đã tồn tại")
    else:
        print(f"[SYSTEM] Thư mục '{folder_name} chưa tồn tại. Đang tiến hành khởi tạo")

        os.mkdir(folder_name)

        print('[SYSTEM] Tạo thư mục thành công!')


