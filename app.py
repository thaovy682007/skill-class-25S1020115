HOC_PHI = 60000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def _tim_lop(ma_lop):
    for item in lop:
        if item["ma"] == ma_lop:
            return item
    return None


def dang_ky(ma_lop, ma_sv):
    target = _tim_lop(ma_lop)
    if target is None:
        return False
    if ma_sv in target["ds_sv"]:
        return False
    if len(target["ds_sv"]) >= target["si_so"]:
        return False
    target["ds_sv"].append(ma_sv)
    return True

def xem_lop():
    tong_sv = 0
    for item in lop:
        da_dang_ky = len(item["ds_sv"])
        tong_sv += da_dang_ky
        print(
            f"{item['ma']} - {item['ten']}: {da_dang_ky}/{item['si_so']} sinh viên"
        )
    return tong_sv * HOC_PHI

def chuyen_lop(ma_sv, lop_cu, lop_moi):
    pass


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")