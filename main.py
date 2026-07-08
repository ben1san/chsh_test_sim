from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit_aer.primitives import Sampler
import numpy as np

theta = Parameter('θ')
configs = [
    ('Z', -1),
    ('Z', 1),
    ('X', -1),
    ('X', 1)
]

def make_chsh_circuit(alice_basis, bob_sign):
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    
    if alice_basis == 'X':
        qc.h(0)
    
    qc.ry(bob_sign * theta, 1)
    qc.measure_all()
    return qc

circuits = [make_chsh_circuit(basis, sign) for basis, sign in configs]

sampler = Sampler()

job = sampler.run(circuits, parameter_values=[[{theta: np.pi / 4}]] * 4, shots=2048)

dists = job.result().quasi_dists

def calc_expectation(dist):
    p00 = dist.get(0, 0)
    p01 = dist.get(1, 0)
    p10 = dist.get(2, 0)
    p11 = dist.get(3, 0)
    return p00 + p11 - p01 - p10

expectations = [calc_expectation(d) for d in dists]
signs = [1, 1, 1, -1]
s_value = sum(sign * exp for sign, exp in zip(signs, expectations))

print(f"CHSH Value: {s_value}")