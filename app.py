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


def _tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    if not ma_sv or not lop_cu or not lop_moi or lop_cu == lop_moi:
        return False

    class_cu = _tim_lop(lop_cu)
    class_moi = _tim_lop(lop_moi)
    if not class_cu or not class_moi:
        return False

    if ma_sv not in class_cu["ds_sv"]:
        return False

    da_day = len(class_moi["ds_sv"]) >= class_moi["si_so"]
    da_co = ma_sv in class_moi["ds_sv"]
    if da_day or da_co:
        return False

    class_cu["ds_sv"].remove(ma_sv)
    class_moi["ds_sv"].append(ma_sv)
    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")
