from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer.primitives import Sampler
import numpy as np

configs = [
    ('Z', -np.pi/4 ),
    ('Z', np.pi/4 ),
    ('X', -np.pi/4 ),
    ('X', np.pi/4 )
]

def make_chsh_circuit(alice_basis, bob_angle):
    qc = QuantumCircuit(2)
    qc.h(0)
    qc.cx(0, 1)
    
    if alice_basis == 'X':
        qc.h(0)
    
    qc.ry(bob_angle, 1)
    
    qc.measure_all()
    return qc

def calc_expectation(dist):
    p00 = dist.get(0, 0)
    p01 = dist.get(1, 0)
    p10 = dist.get(2, 0)
    p11 = dist.get(3, 0)
    return p00 + p11 - p01 - p10

circuits = [make_chsh_circuit(basis, angle) for basis, angle in configs]

sampler = Sampler()
job = sampler.run(circuits, shots=2048)
dists = job.result().quasi_dists

expectations = [calc_expectation(d) for d in job.result().quasi_dists]

signs = [1, 1, 1, -1]
s_value = sum(sign * exp for sign, exp in zip(signs, expectations))

print(s_value)
