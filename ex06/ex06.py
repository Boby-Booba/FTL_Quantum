from qiskit.visualization import plot_histogram
from qiskit_aer import AerSimulator
from qiskit import QuantumCircuit, transpile
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
import math

def oracle(circuit, register, marked_states):
    for marked_state in marked_states:
        for i in range(len(marked_state)):
            if marked_state[-i - 1] == '0':
                circuit.x(register[-i - 1])

        circuit.h(register[-1])
        if len(register) == 2:
            circuit.cz(register[0], register[1])
        else:
            circuit.mcx(register[:-1], register[-1])
        circuit.h(register[-1])

        for i in range(len(marked_state)):
            if marked_state[-i - 1] == '0':
                circuit.x(register[-i - 1])
    circuit.barrier()

def grover_diffusion(circuit, register):
    circuit.h(register)
    circuit.x(register)

    circuit.h(register[-1])
    if len(register) == 2:
        circuit.cz(register[0], register[1])
    else:
        circuit.mcx(register[:-1], register[-1])
    circuit.h(register[-1])

    circuit.x(register)
    circuit.h(register)
    circuit.barrier()

def grover(marked_states):
    n = len(marked_states[0])
    N = 2 ** n
    M = len(marked_states)

    qr = QuantumRegister(n)
    cr = ClassicalRegister(n)
    circuit = QuantumCircuit(qr, cr)

    circuit.h(qr)

    num_iterations = int(math.floor((math.pi / 4) * math.sqrt(N / M)))

    for _ in range(num_iterations):
        oracle(circuit, qr, marked_states)
        grover_diffusion(circuit, qr)

    circuit.measure(qr, cr)

    simulator = AerSimulator()
    compiled_circuit = transpile(circuit, simulator)
    result = simulator.run(compiled_circuit, shots=4096).result()
    counts = result.get_counts()

    corrected_counts = {bitstring[::-1]: count for bitstring, count in counts.items()}
    plot_histogram(corrected_counts)
    plt.show()

    return max(corrected_counts, key=corrected_counts.get)

marked_states = ['1111']
result = grover(marked_states)
