import logging
from pos_logic import InvalidQuantityError, ItemNotFoundError

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

current_order = []


def view_menu():
    print("--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")


def add_to_order(drink_code: str, quantity_str: str):
    code = drink_code.strip().upper()
    if code not in DRINK_MENU:
        logger.warning(f"ItemNotFoundError - Code: {code}")
        raise ItemNotFoundError(code)

    try:
        quantity = int(quantity_str)
    except ValueError:
        logger.error("ValueError - Invalid quantity input")
        raise ValueError

    if quantity <= 0:
        logger.warning(f"InvalidQuantityError - Quantity: {quantity}")
        raise InvalidQuantityError(quantity)

    current_order.append({
        "code": code,
        "name": DRINK_MENU[code]["name"],
        "price": DRINK_MENU[code]["price"],
        "quantity": quantity
    })
    logger.info(f"Added {quantity} of {code} to order")
    print(f"Đã thêm {quantity} x {DRINK_MENU[code]['name']} vào giỏ hàng.")


def calculate_total(order_list) -> int:
    return sum(item["price"] * item["quantity"] for item in order_list)


def view_order():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return False

    print("--- GIỎ HÀNG HIỆN TẠI ---")
    print(
        f"{'Mã SP':<6} | {'Tên đồ uống':<20} | {'Đơn giá':<8} | "
        f"{'Số lượng':<8} | {'Thành tiền'}"
    )
    print("-" * 64)
    for item in current_order:
        subtotal = item["price"] * item["quantity"]
        print(
            f"{item['code']:<6} | {item['name']:<20} | "
            f"{item['price']:,:<8} | {item['quantity']:<8} | "
            f"{subtotal:,} VNĐ"
        )
    print("-" * 64)
    total = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")
    return True


def checkout():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    print("--- THANH TOÁN ---")
    total = calculate_total(current_order)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")
    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").strip()

    if confirm == "y":
        logger.info("Checkout successful")
        print("Thanh toán thành công.")
        current_order.clear()
        print("Giỏ hàng đã được làm trống.")
    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")


def main():
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn")
        print("2. Thêm món vào giỏ")
        print("3. Xem giỏ hàng & Tính tổng tiền")
        print("4. Thanh toán & Xóa giỏ hàng")
        print("5. Thoát ca làm việc")
        print("========================================")
        choice = input("Chọn chức năng (1-5): ").strip()
        print()

        if choice == "1":
            view_menu()
        elif choice == "2":
            print("--- THÊM MÓN VÀO GIỎ ---")
            drink_code = input("Nhập mã đồ uống: ")
            quantity_str = input("Nhập số lượng: ")
            try:
                add_to_order(drink_code, quantity_str)
            except ItemNotFoundError:
                print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
            except ValueError:
                print("Vui lòng nhập số lượng là một số nguyên!")
            except InvalidQuantityError:
                print("Số lượng phải lớn hơn 0!")
        elif choice == "3":
            view_order()
        elif choice == "4":
            checkout()
        elif choice == "5":
            logger.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
        else:
            print("Vui lòng nhập từ 1-5!")

if __name__ == "__main__":
    main()