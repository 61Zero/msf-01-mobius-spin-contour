import math

MU_B = 9.2740100783e-24
K_B = 1.380649e-23
N_A = 6.02214076e23

def calculate_spin_cycle(
    temp_k=300.0,
    pressure_pa=101325.0,
    b_max_tesla=2.0,
    grad_b=10.0,
    volume_m3=0.001,
    inversion_efficiency=0.85
):
    n_density = pressure_pa / (K_B * temp_k)
    g_factor = 2.0023
    spin_s = 1.0
    
    chi_paramag = (n_density * (g_factor ** 2) * (MU_B ** 2) * spin_s * (spin_s + 1)) / (3 * K_B * temp_k)
    magnetization_in = chi_paramag * b_max_tesla
    
    force_capture = magnetization_in * grad_b * volume_m3
    force_eject = force_capture * inversion_efficiency
    total_separation_force = force_capture + force_eject
    
    return {
        "n_density_m3": n_density,
        "magnetization_A_m": magnetization_in,
        "force_capture_N": force_capture,
        "force_eject_N": force_eject,
        "total_cycle_force_N": total_separation_force
    }

if __name__ == "__main__":
    res = calculate_spin_cycle(temp_k=300.0, b_max_tesla=2.0, grad_b=15.0, volume_m3=0.001)
    print("=== МСФ-01: 1D-симуляция спинового цикла ===")
    print(f"Плотность молекул: {res['n_density_m3']:.2e} м^-3")
    print(f"Намагниченность среды: {res['magnetization_A_m']:.4f} А/м")
    print(f"Сила захвата (вход): {res['force_capture_N']:.6f} Н")
    print(f"Сила выброса (выход): {res['force_eject_N']:.6f} Н")
    print(f"Суммарная сила сепарации: {res['total_cycle_force_N']:.6f} Н")
