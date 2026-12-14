HOC_PHI = 60000

lop = [
    {"ma": "L01", "ten": "Kỹ năng thuyết trình", "si_so": 2, "ds_sv": []},
    {"ma": "L02", "ten": "Tiếng Anh giao tiếp", "si_so": 3, "ds_sv": []},
    {"ma": "L03", "ten": "Thiết kế đồ họa", "si_so": 2, "ds_sv": []},
]


def dang_ky(ma_lop, ma_sv):
    pass


def xem_lop():
    pass


def chuyen_lop(ma_sv, lop_cu, lop_moi):
    src = _tim_lop(lop_cu)
    dst = _tim_lop(lop_moi)

    if src is None or dst is None:
        return False
    if ma_sv not in src["ds_sv"]:
        return False
    if ma_sv in dst["ds_sv"]:
        return False
    if len(dst["ds_sv"]) >= dst["si_so"]:
        return False

    return True


if __name__ == "__main__":
    print("Đăng ký lớp kỹ năng")