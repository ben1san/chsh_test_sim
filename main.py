from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer.primitives import Sampler
import numpy as np

qc_zw = QuantumCircuit(2)
qc_zw.h(0)
qc_zw.cx(0, 1)
qc_zw.ry(-np.pi / 4, 1)
qc_zw.measure_all()

qc_zv = QuantumCircuit(2)
qc_zv.h(0)
qc_zv.cx(0, 1)
qc_zv.ry(np.pi / 4,1)
qc_zv.measure_all()

qc_xw = QuantumCircuit(2)
qc_xw.h(0)
qc_xw.cx(0,1)
qc_xw.h(0)
qc_xw.ry(-np.pi / 4, 1)
qc_xw.measure_all()

qc_xv = QuantumCircuit(2)
qc_xv.h(0)
qc_xv.cx(0,1)
qc_xv.h(0)
qc_xv.ry(np.pi / 4, 1)
qc_xv.measure_all()

sampler = Sampler()
job = sampler.run([qc_zw, qc_zv, qc_xw, qc_xv], shots=2048)
dists = job.result().quasi_dists

expectation = [0, 0, 0, 0]

for i, dist in enumerate(dists):
    p00 = dist.get(0, 0)
    p01 = dist.get(1, 0)
    p10 = dist.get(2, 0)
    p11 = dist.get(3, 0)
    
    expectation[i] = p00 + p11 - p01 - p10


s = expectation[0] + expectation[1] + expectation[2] - expectation[3]

print(s)
