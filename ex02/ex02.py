import numpy as np

# Import Qiskit
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import qiskit.quantum_info as qi
import matplotlib.pyplot as plt

circ = QuantumCircuit(1)
circ.h(0)
circ.measure_all()
print(circ.draw(output='text'))
circ.draw(output='mpl')
simulator = AerSimulator()
circ = transpile(circ, simulator)

result = simulator.run(circ, shots=500).result()
counts = result.get_counts(circ)
total_shots = sum(counts.values())
frequencies = {key: value / total_shots for key, value in counts.items()}

plot_histogram(frequencies, title='Superposition-State Frequencies')

plt.show()