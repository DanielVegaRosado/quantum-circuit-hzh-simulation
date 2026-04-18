"""
Trabajo Práctico Bloque II
Desarrollo de Aplicaciones al Aprendizaje Automático
Universidad Europea Miguel de Cervantes (UEMC)
Profesor: Carmelo González
Fecha: Marzo 2026

Implementación del circuito cuántico H -> Z -> H sobre |0>
"""

import numpy as np
import matplotlib.pyplot as plt

from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector, plot_histogram

#Construcción del circuito en Qiskit
qc = QuantumCircuit(1)
qc.h(0)   # Puerta Hadamard
qc.z(0)   # Puerta Z
qc.h(0)   # Puerta Hadamard

print("Circuito cuántico")
print(qc.draw(output="text"))

# Guardar imagen del circuito
fig_circuit = qc.draw(output="mpl")
fig_circuit.savefig("circuito.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nImagen del circuito guardada")

#Vector de estado final con Statevector
sv = Statevector.from_instruction(qc)

print("\n")
print("Vector de estado final (Statevector)")
print(f"  |ψ⟩ = {sv.data}")
print(f"  Amplitud |0⟩ : {sv.data[0]:.6f}")
print(f"  Amplitud |1⟩ : {sv.data[1]:.6f}")

#Probabilidades de medida
probs = sv.probabilities_dict()

print("\n")
print("Probabilidades de medida")
print(f"  P(|0⟩) = {probs.get('0', 0):.6f}")
print(f"  P(|1⟩) = {probs.get('1', 0):.6f}")

# Guardar histograma de probabilidades
fig_hist = plot_histogram(probs)
fig_hist.savefig("probabilidades.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nHistograma de probabilidades guardado")

#Esfera de Bloch
fig_bloch = plot_bloch_multivector(sv)
fig_bloch.savefig("esfera_bloch.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nEsfera de Bloch guardada")


# Multiplicación matricial en NumPy
H = (1 / np.sqrt(2)) * np.array([[1,  1],
                                   [1, -1]], dtype=complex)
Z = np.array([[1,  0],
              [0, -1]], dtype=complex)
state0 = np.array([[1], [0]], dtype=complex)

estado_tras_H1 = H @ state0
estado_tras_Z  = Z @ estado_tras_H1
estado_final   = H @ estado_tras_Z

print("\n")
print(f"  H|0⟩           = {estado_tras_H1.flatten()}")
print(f"  Z(H|0⟩)        = {estado_tras_Z.flatten()}")
print(f"  H(Z(H|0⟩))     = {estado_final.flatten()}")
alpha = estado_final[0, 0]
beta  = estado_final[1, 0]
print(f"\n  Amplitud α (|0⟩) = {alpha:.6f}  →  P(|0⟩) = {abs(alpha)**2:.6f}")
print(f"  Amplitud β (|1⟩) = {beta:.6f}  →  P(|1⟩) = {abs(beta)**2:.6f}")
print(f"\n  La amplitud que se anula es α = {alpha:.6f} (estado |0⟩)")
print("  Fenómeno: interferencia cuántica destructiva sobre |0⟩")
print("  e interferencia constructiva sobre |1⟩.")
print("  El circuito H-Z-H es equivalente a la puerta X (NOT cuántico).")
