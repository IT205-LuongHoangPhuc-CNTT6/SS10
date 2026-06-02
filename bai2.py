playlist = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DANH SÁCH PHÁT NHẠC =====")
    print("""
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và Trích xuất danh sách
5. Thoát chương trình!
    """)
    
    choice = input("Nhập vào lựa chọn của bạn: ").strip()
    
    match choice:
        case "1":
            print("\n-- Thêm Bài Hát -- ")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể")
            sub_choice = input("Lựa chọn cách thêm: ").strip()
            
            match sub_choice:
                case "1":
                    song_name = input("Nhập tên bài hát: ").strip()
                    playlist.append(song_name)
                    print(f"-> Đã thêm thành công! Playlist hiện có {len(playlist)} bài hát.")
                case "2":
                    song_name = input("Nhập tên bài hát: ").strip()
                    try:
                        pos = int(input("Nhập vị trí muốn chèn (bắt đầu từ 1): "))
                        if 1 <= pos <= len(playlist) + 1:
                            playlist.insert(pos - 1, song_name)
                            print(f"-> Đã chèn thành công! Playlist hiện có {len(playlist)} bài hát.")
                        else:
                            print("-> Vị trí không hợp lệ!")
                    except ValueError:
                        print("-> Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
                case _:
                    print("-> Lựa chọn không hợp lệ!")
                    
        case "2":
            if not playlist:
                print("-> Danh sách phát hiện đang trống!")
            else:
                print("\n-- Danh Sách Phát Hiện Tại -- ")
                for index, song in enumerate(playlist, start=1):
                    print(f"{index}. {song}")
                    
        case "3":
            if not playlist:
                print("-> Danh sách phát hiện đang trống!")
            else:
                print("\n-- Xóa Bài Hát -- ")
                print("1. Xóa theo tên bài hát")
                print("2. Xóa theo số thứ tự")
                sub_choice = input("Lựa chọn cách xóa: ").strip()
                
                match sub_choice:
                    case "1":
                        song_name = input("Nhập tên bài hát cần xóa: ").strip()
                        if song_name in playlist:
                            playlist.remove(song_name)
                            print(f"-> Đã xóa bài hát '{song_name}' khỏi danh sách.")
                        else:
                            print("-> Không tìm thấy bài hát trong danh sách phát.")
                    case "2":
                        try:
                            pos = int(input(f"Nhập số thứ tự cần xóa (1 - {len(playlist)}): "))
                            if 1 <= pos <= len(playlist):
                                deleted_song = playlist.pop(pos - 1)
                                print(f"-> Đã xóa bài hát '{deleted_song}' khỏi danh sách.")
                            else:
                                print("-> Vị trí không hợp lệ!")
                        except ValueError:
                            print("-> Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
                    case _:
                        print("-> Lựa chọn không hợp lệ!")

        case "4":
            if not playlist:
                print("-> Danh sách phát hiện đang trống!")
            else:
                print("\n-- Sắp Xếp & Trích Xuất -- ")
                print("1. Sắp xếp danh sách theo bảng chữ cái")
                print("2. Nghe thử 3 bài hát đầu tiên")
                sub_choice = input("Nhập lựa chọn: ").strip()
                
                match sub_choice:
                    case "1":
                        playlist.sort(key=str.lower)
                        print("-> Đã sắp xếp danh sách theo bảng chữ cái (A-Z).")
                    case "2":
                        print("-> 3 Bài hát đầu tiên:")
                        for index, song in enumerate(playlist[:3], start=1):
                            print(f"{index}. {song}")
                    case _:
                        print("-> Lựa chọn không hợp lệ!")
                        
        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5!")