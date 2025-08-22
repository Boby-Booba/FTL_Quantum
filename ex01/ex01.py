from qiskit_ibm_runtime import QiskitRuntimeService

service = QiskitRuntimeService()

backends = service.backends()

for backend in backends:
    print(f"Nom du backend : {backend.name}")
    print(f"Nb qubits : {backend.configuration().num_qubits}")
    print(f"Simulation ? : {backend.configuration().simulator}")
    status = backend.status()
    print(f"Pending jobs : {status.pending_jobs}")
    print("-" * 40)