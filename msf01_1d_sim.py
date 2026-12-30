import math

MU_B = 9.2740100783e-24
K_B = 1.380649e-23
N_A = 6.02214076e23
H_PLANCK = 6.62607015e-34

def calculate_spin_cycle(
    temp_k=300.0,
    pressure_pa=101325.0,
    b_max_tesla=0.0875,
    grad_b=1.5,
    volume_m3=0.001,
    inversion_efficiency=0.85
):
    n_density = pressure_pa / (K_B * temp_k)
    g_factor = 2.0023
    spin_s = 1.0
    
    gamma_e_ghz = (g_factor * MU_B) / H_PLANCK / 1e9
    resonance_freq_ghz = gamma_e_ghz * b_max_tesla
    
    chi_paramag = (n_density * (g_factor ** 2) * (MU_B ** 2) * spin_s * (spin_s + 1)) / (3 * K_B * temp_k)
    magnetization_in = chi_paramag * b_max_tesla
    
    force_capture = magnetization_in * grad_b * volume_m3
    force_eject = force_capture * inversion_efficiency
    total_separation_force = force_capture + force_eject
    
    return {
        "n_density_m3": n_density,
        "resonance_freq_ghz": resonance_freq_ghz,
        "magnetization_A_m": magnetization_in,
        "force_capture_N": force_capture,
        "force_eject_N": force_eject,
        "total_cycle_force_N": total_separation_force
    }

if __name__ == "__main__":
    res = calculate_spin_cycle(temp_k=300.0, b_max_tesla=0.0875, grad_b=1.5, volume_m3=0.001)
    print("=== МСФ-01: 1D-симуляция спинового цикла и ЭПР-резонанса ===")
    print(f"Плотность молекул: {res['n_density_m3']:.2e} м^-3")
    print(f"Резонансная частота СВЧ (π-импульс): {res['resonance_freq_ghz']:.4f} ГГц")
    print(f"Намагниченность среды: {res['magnetization_A_m']:.6f} А/м")
    print(f"Сила захвата (вход): {res['force_capture_N']:.8f} Н")
    print(f"Сила выброса (выход): {res['force_eject_N']:.8f} Н")
    print(f"Суммарная сила сепарации: {res['total_cycle_force_N']:.8f} Н")
