import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime import SamplerV2 as Sampler
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
from collections import Counter



def make_constant_oracle(n, output=0):
    oracle = QuantumCircuit(n + 1)
    if output == 1:
        oracle.x(n)
    return oracle


service = QiskitRuntimeService()

backend = service.least_busy(simulator=False, operational=True)

n = 3
const_oracle = make_constant_oracle(n, output=0)

balanced_oracle = QuantumCircuit(n+1)
b_str = "011"

for i, bit in enumerate(b_str):
    if bit == '1':
        balanced_oracle.x(i)

balanced_oracle.barrier()

for i in range(n):
    balanced_oracle.cx(i, n)

balanced_oracle.barrier()

for i, bit in enumerate(b_str):
    if bit == '1':
        balanced_oracle.x(i)

dj_circuit = QuantumCircuit(n+1, n)

for qubit in range(n):
    dj_circuit.h(qubit)

dj_circuit.x(n)
dj_circuit.h(n)

dj_circuit = dj_circuit.compose(const_oracle)

for qubit in range(n):
    dj_circuit.h(qubit)

for i in range(n):
    dj_circuit.measure(i, i)

print(dj_circuit.draw(output='text'))


pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
isa_circuit = pm.run(dj_circuit)
sampler = Sampler(backend)
job = sampler.run([isa_circuit])
result = job.result()
print(result)
plot_histogram(result[0].data.c.get_counts())
plt.show()
