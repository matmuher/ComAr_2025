import numpy as np
import matplotlib.pyplot as plt

f1, U1 = 1.0, 1.2
f2, U2 = 1.8, 2.0
k = (U2 - U1) / (f2 - f1)
b = U1 - k * f1

def voltage(f):
    U_lin = k * f + b
    return np.maximum(1.0, U_lin)

Perf_eff_range = np.linspace(0.1, 3.6, 1000)

IPC_eff, C_eff = 1.0, 1.0
IPC_perf, C_perf = 2.0, 4.0

def power_eff(x):
    f = x / IPC_eff
    U = voltage(f)
    return C_eff * (U ** 2) * f

def power_perf(x):
    f = x / IPC_perf
    U = voltage(f)
    return C_perf * (U ** 2) * f

P_eff = power_eff(Perf_eff_range)
P_perf = power_perf(Perf_eff_range)
P_opt = np.minimum(P_eff, P_perf)

plt.figure(figsize=(8, 6))
plt.plot(Perf_eff_range, P_eff, 'r-', linewidth=2, label='Efficient core')
plt.plot(Perf_eff_range, P_perf, 'b-', linewidth=2, label='Performance core')
plt.plot(Perf_eff_range, P_opt, 'g--', linewidth=3, label='Optimal (min power)')

plt.xlabel('Performance (relative)')
plt.ylabel('Power (relative)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.title('Power(Performance) with voltage clamping at Umin=1')
plt.tight_layout()
plt.savefig('power_performance_plot.png', dpi=150)
