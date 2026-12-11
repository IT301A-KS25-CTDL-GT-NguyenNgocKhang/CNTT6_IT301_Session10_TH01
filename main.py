from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    draft = Draft()
    for word in ("Chào", "anh", "Hùng"):
        type_word(draft, word)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Tin nhắn: {draft.text()}")
        elif choice == "2":
            text = input("Từ: ")
            try:
                type_word(draft, text)
                print(f"Tin nhắn: {draft.text()}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                action, word = undo(draft)
                print(f'Đã hoàn tác ({action} "{word}"). Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            try:
                action, word = redo(draft)
                print(f'Đã làm lại ({action} "{word}"). Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "6":
            print("Đã lưu bản nháp. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
