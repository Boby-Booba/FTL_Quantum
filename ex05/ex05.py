import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt


def make_constant_oracle(n, output=0):
    oracle = QuantumCircuit(n + 1)
    if output == 1:
        oracle.x(n)
    return oracle

n = 3

const_oracle = make_constant_oracle(n, output=0)

balanced_oracle =  QuantumCircuit(n+1)
b_str = "101"

for qubits in range(len(b_str)):
    if b_str[qubits] == '1':
        balanced_oracle.x(qubits)

balanced_oracle.barrier()

for qubits in range(n):
    balanced_oracle.cx(qubits, n)

balanced_oracle.barrier()

for qubits in range(len(b_str)):
    if b_str[qubits] == '1':
        balanced_oracle.x(qubits)


dj_circuit = QuantumCircuit(n+1, n)

for qubit in range(n):
    dj_circuit.h(qubit)

dj_circuit.x(n)
dj_circuit.h(n)

dj_circuit = dj_circuit.compose(balanced_oracle)

for qubit in range(n):
    dj_circuit.h(qubit)

for i in range(n):
    dj_circuit.measure(i, i)

print(dj_circuit.draw(output='text'))
dj_circuit.draw('mpl')


simulator = AerSimulator()
compiled_circuit = transpile(dj_circuit, simulator)

result = simulator.run(compiled_circuit, shots=1024).result()
counts = result.get_counts()

plot_histogram(counts)

plt.show()


