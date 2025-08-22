from qiskit.visualization import plot_histogram
from qiskit import QuantumCircuit
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, ClassicalRegister, QuantumRegister
from qiskit_ibm_runtime import QiskitRuntimeService, SamplerV2 as Sampler
from qiskit.transpiler import generate_preset_pass_manager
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

    pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
    isa_circuit = pm.run(circuit)

    sampler = Sampler(backend)
    job = sampler.run([isa_circuit])
    result = job.result()
    print(result)
    plot_histogram(result[0].data.c0.get_counts())
    plt.show()

service = QiskitRuntimeService()

backend = service.least_busy(simulator=False, operational=True)

marked_states = ['101']
grover(marked_states)
