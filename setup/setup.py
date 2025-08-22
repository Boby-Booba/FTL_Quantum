from qiskit_ibm_runtime import QiskitRuntimeService

with open("IBM_Token.txt", "r", encoding="utf-8") as fichier:
     token = fichier.read().strip()
     
QiskitRuntimeService.save_account(token=token,
                                  channel="ibm_quantum",
                                  overwrite=True)