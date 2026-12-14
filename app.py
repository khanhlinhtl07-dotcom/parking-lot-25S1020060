PHI_MOI_GIO = 1000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}
bai_xe = []  # mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}


def gui_xe(bien_so, loai, gio_vao):
    if len(bai_xe) >= SUC_CHUA:
        return False
    if loai not in GIA_CO_BAN:
        return False
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False
    bai_xe.append({
        "bien_so": bien_so,
        "loai": loai,
        "gio_vao": gio_vao
    })
    return True

def xem_bai_xe():
    if not bai_xe:
        print("Bãi xe hiện đang trống.")
    else:
        for xe in bai_xe:
            print(f"Biển số: {xe['bien_so']} | Loại xe: {xe['loai']} | Giờ vào: {xe['gio_vao']}h")
    return SUC_CHUA - len(bai_xe)


def lay_xe(bien_so, gio_ra):
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            if gio_ra < xe["gio_vao"]:
                return -1
            so_gio = gio_ra - xe["gio_vao"]
            phi = GIA_CO_BAN[xe["loai"]]
            if so_gio > 2:
                phi += (so_gio - 2) * PHI_MOI_GIO
            bai_xe.remove(xe)
            return phi
    return -1


if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
    print("Gửi xe 1:", gui_xe("75A-12345", "xe_may", 8))
    print("Gửi xe trùng biển:", gui_xe("75A-12345", "xe_may", 9))
    print("Số chỗ còn trống:", xem_bai_xe())
    print("Phí lấy xe (12h):", lay_xe("75A-12345", 12))
    print("Số chỗ trống sau khi lấy xe:", xem_bai_xe())