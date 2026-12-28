"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    time_str = text.strip()
    if len(time_str) != 5 or time_str[2] != ":":
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hh = time_str[:2]
    mm = time_str[3:]
    if not (hh.isdigit() and mm.isdigit()):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour = int(hh)
    minute = int(mm)
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return time_str


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = code.strip().upper()
    for show in shows:
        if show[0].upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    show_code = code.strip().upper()
    if not show_code:
        raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")
    for show in shows:
        if show[0].upper() == show_code:
            raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")

    film_name = film.strip()
    if not film_name:
        raise ValueError("Tên phim không được để trống")

    show_time = check_time(time_text)

    seats_str = seats_text.strip()
    if not seats_str.isdigit():
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    seats = int(seats_str)
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([show_code, film_name, show_time, seats])
    return show_code


def _compare_shows(a, b, mode):
    """Trả True nếu suất a đứng SAU suất b (cần đổi chỗ)."""
    if mode == "gio":
        if a[2] != b[2]:
            return a[2] > b[2]
        return a[0] > b[0]
    else:  # mode == "ghe"
        if a[3] != b[3]:
            return a[3] < b[3]
        return a[0] > b[0]


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if not shows:
        return ([], 0)
    data = shows[:]
    n = len(data)
    passes = 0
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if _compare_shows(data[j], data[j + 1], mode):
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        passes += 1
        if not swapped:
            break
    return (data, passes)


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    qty_str = qty_text.strip()
    if not qty_str.isdigit():
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_str)
    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]
