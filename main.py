"""Chương trình menu dòng lệnh bảng thông báo Tiki. Chạy: python main.py"""
from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    feed = make_feed()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            k_text = input("Nhập số thông báo mới nhất: ")
            try:
                for i, text in enumerate(latest(feed, k_text), start=1):
                    print(f"{i}. {text}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            text = input("Nhập thông báo: ")
            try:
                push(feed, text)
                print(f"Đã thêm. Có {feed.size} thông báo.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            i_text = input("Nhập thứ tự thông báo: ")
            try:
                print(notice_at(feed, i_text))
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            kind = input("Chọn phép đo (1. Thêm vào đầu, 2. Đọc theo vị trí): ").strip()
            try:
                if kind == "1":
                    for n, list_ms, feed_ms in bench_front(FRONT_SIZES):
                        print(f"n={n}: list={list_ms:.3f} ms, danh sách liên kết={feed_ms:.3f} ms")
                elif kind == "2":
                    for n, list_ms, feed_ms in bench_index(INDEX_SIZES):
                        print(f"n={n}: list={list_ms:.3f} ms, danh sách liên kết={feed_ms:.3f} ms")
                else:
                    print("Lựa chọn không hợp lệ.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            print("Cảm ơn bạn đã mua sắm trên Tiki!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
