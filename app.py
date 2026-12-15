HOC_PHI = 30000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    if not ma_lop or not ma_sv:
        return False

    for item in lop:
        if item["ma"] == ma_lop:
            da_day = len(item["ds_sv"]) >= item["si_so"]
            da_co = ma_sv in item["ds_sv"]
            if da_day or da_co:
                return False
            item["ds_sv"].append(ma_sv)
            return True

    return False


def xem_lop():
    for item in lop:
        so_sv = len(item["ds_sv"])
        tong_hp = so_sv * HOC_PHI
        ds_hien_thi = ", ".join(item["ds_sv"]) if item["ds_sv"] else "Chưa có"
        print(
            f"{item['ma']} - {item['ten']} | "
            f"Sĩ số: {so_sv}/{item['si_so']} | "
            f"SV: {ds_hien_thi} | "
            f"Học phí: {tong_hp:,}đ"
        )


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
