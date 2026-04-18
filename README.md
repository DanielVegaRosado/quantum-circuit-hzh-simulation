# Quantum Circuit Simulation — H·Z·H Gate

**Subject:** Development of Machine Learning Applications  
**Author:** Daniel Vega Rosado  
**University:** UEMC — Computer Engineering (3rd year)  
**Professor:** Carmelo González

## Description

Implementation and analysis of a quantum circuit applying the gate sequence **H → Z → H** over the initial state |0⟩, using **Qiskit** and **NumPy**. The circuit demonstrates quantum interference and proves its equivalence to the **X gate** (quantum NOT).

## Repository Structure

```
├── circuito_cuantico.py        # Main script
├── circuito.png                # Circuit diagram (generated)
├── esfera_bloch.png            # Bloch sphere visualization (generated)
├── probabilidades.png          # Measurement probability histogram (generated)
├── Trabajo_Practico_Bloque_II.pdf  # Project report
└── README.md
```

## Methodology

1. **Circuit construction** with Qiskit: applying Hadamard (H), Pauli-Z (Z) and Hadamard (H) gates on a single qubit initialized to |0⟩.
2. **State vector simulation** using `Statevector` from `qiskit.quantum_info`.
3. **Measurement probabilities** computed and visualized as a histogram.
4. **Bloch sphere** representation of the final quantum state.
5. **Manual matrix multiplication** with NumPy to verify the result step by step:
   - H|0⟩ → Z(H|0⟩) → H(Z(H|0⟩))
6. **Conclusion**: the H–Z–H sequence produces destructive interference on |0⟩ and constructive interference on |1⟩, making it equivalent to the X (NOT) gate.

## Requirements

```bash
pip install -r requirements.txt
```

## Usage

```bash
python circuito_cuantico.py
```

The script prints the state vector, amplitudes and measurement probabilities to the console, and saves three images: the circuit diagram, the Bloch sphere, and the probability histogram.

## Technologies

- Python 3.x
- Qiskit
- NumPy
- Matplotlib
