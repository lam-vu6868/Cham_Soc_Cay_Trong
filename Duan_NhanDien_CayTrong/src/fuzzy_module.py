# File: fuzzy_module.py
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def tinh_toan_tuoi_nuoc(ten_cay, do_am_thuc_te):
    # 1. Khai báo biến đầu vào và đầu ra
    do_am = ctrl.Antecedent(np.arange(0, 101, 1), 'do_am')
    thoi_gian_tuoi = ctrl.Consequent(np.arange(0, 31, 1), 'thoi_gian_tuoi')

    # 2. Định nghĩa hàm thuộc tính (Tiếng Việt)
    do_am['Thap'] = fuzz.trimf(do_am.universe, [0, 0, 45])
    do_am['Trung_Binh'] = fuzz.trimf(do_am.universe, [35, 55, 75])
    do_am['Cao'] = fuzz.trimf(do_am.universe, [65, 100, 100])

    thoi_gian_tuoi['Khong_Tuoi'] = fuzz.trimf(thoi_gian_tuoi.universe, [0, 0, 0])
    thoi_gian_tuoi['Tuoi_It'] = fuzz.trimf(thoi_gian_tuoi.universe, [5, 10, 15])
    thoi_gian_tuoi['Tuoi_Nhieu'] = fuzz.trimf(thoi_gian_tuoi.universe, [15, 25, 30])

    # 3. Thiết lập các luật (Rules) dựa trên loại cây
    if ten_cay == "Cà chua":
        luat1 = ctrl.Rule(do_am['Thap'], thoi_gian_tuoi['Tuoi_It'])
        luat2 = ctrl.Rule(do_am['Trung_Binh'], thoi_gian_tuoi['Khong_Tuoi'])
        luat3 = ctrl.Rule(do_am['Cao'], thoi_gian_tuoi['Khong_Tuoi'])
    else: # Mặc định là Lúa
        luat1 = ctrl.Rule(do_am['Thap'], thoi_gian_tuoi['Tuoi_Nhieu'])
        luat2 = ctrl.Rule(do_am['Trung_Binh'], thoi_gian_tuoi['Tuoi_It'])
        luat3 = ctrl.Rule(do_am['Cao'], thoi_gian_tuoi['Khong_Tuoi'])

    # 4. Tạo hệ thống điều khiển
    he_thong_dieukhien = ctrl.ControlSystem([luat1, luat2, luat3])
    mo_phong = ctrl.ControlSystemSimulation(he_thong_dieukhien)

    # 5. Tính toán
    mo_phong.input['do_am'] = do_am_thuc_te
    mo_phong.compute()

    return mo_phong.output['thoi_gian_tuoi']

# --- Test thử ---
# ket_qua = tinh_toan_tuoi_nuoc("Lúa", 40)
# print(f"Thời gian tưới cho Lúa ở độ ẩm 40%: {ket_qua:.2f} giây")