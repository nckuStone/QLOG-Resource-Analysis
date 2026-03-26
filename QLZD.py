from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from numpy import pi
import time
import random
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_distribution
import math
basis_gates = ['z','x','cx', 'h', 's', 'sdg', 't', 'tdg'] #, 'p'
from qiskit import QuantumCircuit, ClassicalRegister

# Configuration Parameters True/False
SIM_QISKIT       = False # Simulate by Qiskit or not
QASM_SliQSim     = True # for case 13~16: Construct the QASM file required by SlimQSim or not (MEASURE_CASE should be True)
MEASURE_CASE     = True # Test&Measure or not
CIRCUIT_ANALYSIS = False # Circuit Analysis or not (SIM_QISKIT should be True)
DRAW_CIRCUIT     = False # Draw quantum circuits or not (CIRCUIT_ANALYSIS should be True)
TEST_CASE = 16 # Select the test case (1~17)
m         = 16 # number of input bits
TEST_LZOC = True # Simulate the LZC version (True)  or  LOC (False)

if TEST_CASE==1: # case 1: C1_cite_4LZC
    print(f"\033[92mTest case: C1_cite_4LZC \033[0m")
    m=4; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==2: # case 2: C2_cite_4LZC
    print(f"\033[92mTest case: C2_cite_4LZC \033[0m")
    m=4; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==3: # case 3: C3_cite_4LZC
    print(f"\033[92mTest case: C3_cite_4LZC \033[0m")
    m=4; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==4: # case 4: OP_4LZC
    print(f"\033[92mTest case: OP_4LZC \033[0m")
    m=4; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==5: # case 5: TA_P_OP_4LZC
    print(f"\033[92mTest case: TA_P_OP_4LZC \033[0m")
    m=4; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==6: # case 6: TA_OP_4LZC
    print(f"\033[92mTest case: TA_OP_4LZC \033[0m")
    m=4; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==7: # case 7: C1_cite_8LZC
    print(f"\033[92mTest case: C1_cite_8LZC \033[0m")
    m=8; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==8: # case 8: C2_cite_8LZC
    print(f"\033[92mTest case: C2_cite_8LZC \033[0m")
    m=8; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==9: # case 9: C3_cite_8LZC
    print(f"\033[92mTest case: C3_cite_8LZC \033[0m")
    m=8; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==10: # case 10: TA_P_OP_8LZC
    print(f"\033[92mTest case: TA_P_OP_8LZC \033[0m")
    m=8; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==11: # case 11: TA_OP_8LZC
    print(f"\033[92mTest case: TA_OP_8LZC \033[0m")
    m=8; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==12: # case 12: FO_TA_OP_8LZC
    print(f"\033[92mTest case: FO_TA_OP_8LZC \033[0m")
    m=8; SIM_QISKIT = True; QASM_SliQSim = False
elif TEST_CASE==13: # case 13: LZC_Basic_theory
    print(f"\033[92mTest case: {m}-LZC_Basic_theory \033[0m")
    basis_gates = ['z','x','cx', 'h', 's', 'sdg', 't', 'tdg', 'p'] #for sim basic theory
elif TEST_CASE==14: # case 14: TA_OP_mPQLZC
    if TEST_LZOC:
        print(f"\033[92mTest case: TA_P_OP_{m}PQLZC \033[0m")
    else:
        print(f"\033[92mTest case: TA_P_OP_{m}PQLOC \033[0m")
elif TEST_CASE==15: # case 15: TA_OP_mQLZC
    if TEST_LZOC:
        print(f"\033[92mTest case: TA_OP_{m}QLZC \033[0m")
    else:
        print(f"\033[92mTest case: TA_OP_{m}QLOC \033[0m")
elif TEST_CASE==16: # case 16: FO_TA_OP_mPQLZC
    if TEST_LZOC:
        print(f"\033[92mTest case: FO_TA_P_OP_{m}PQLZC \033[0m")
    else:
        print(f"\033[92mTest case: FO_TA_P_OP_{m}PQLOC \033[0m")
elif TEST_CASE==17: # case 17: FO_TA_OP_mPQLZOC
    TEST_CTRL = True # Simulate the controlled version (True)  or  non-controlled (False)
    print(f"\033[92mTest case: CTRL_FO_TA_P_OP_{m}PQLZOC \033[0m")

if MEASURE_CASE: # randomly generate input values for testing and print them
    a_val = random.randrange(1 << (m//2)) # random input value for case 13~17, only the lower m//2 bits are used to test, which is equivalent to testing all the cases for m//2 bits.
    # a_val = random.randrange(1 << m-1) # random input value 
    # a_val = random.randint(2**(m-1)+2**(m-2), 2**m - 1) # random input value with the leading two bits as 1
    ctrl_val = random.randint(0, 1) # Set control to |1> for testing
    print(f"random input_val = {a_val} (bin={a_val:0{m}b})")
    if TEST_CASE==17:
        if TEST_CTRL:
            if ctrl_val == 1:
                print(f"random ctrl_val = {ctrl_val} (|1>:QLZOC_LZC)")
            else:
                print(f"random ctrl_val = {ctrl_val} (|0>:QLZOC_LOC)")


def TOF_gate():
    # A meet-in-the-middle algorithm for fast synthesis of depth-optimal quantum circuits
    q = QuantumRegister(3, 'q')
    qc = QuantumCircuit(q, name='TOF')
    qc.h(q[2])
    qc.t(q[0])
    qc.t(q[1])
    qc.t(q[2])
    qc.cx(q[1], q[0])
    qc.cx(q[2], q[1])
    qc.cx(q[0], q[2])
    qc.tdg(q[1])
    qc.cx(q[0], q[1])
    qc.tdg(q[0])
    qc.tdg(q[1])
    qc.t(q[2])
    qc.cx(q[2], q[1])
    qc.cx(q[0], q[2])
    qc.cx(q[1], q[0])
    qc.h(q[2])
    return qc.to_gate(label='TOF')

def TAND(circuit, qubit1, qubit2, target):
    # Low-overhead constructions for the fault-tolerant Toffoli gate
    # Cody Jones
    circuit.h(target)
    circuit.tdg(target)
    circuit.cx(qubit2, target)
    circuit.t(target)
    circuit.cx(qubit1, target)
    circuit.tdg(target)
    circuit.cx(qubit2, target)
    circuit.t(target)
    circuit.cx(qubit1, target)
    circuit.h(target)
    circuit.sdg(target)    
    return circuit

def TAND_gate():
    q = QuantumRegister(3, 'q')
    qc = QuantumCircuit(q, name='TAND')
    # Low-overhead constructions for the fault-tolerant Toffoli gate
    # Cody Jones
    # qc.h(q[2])
    # qc.tdg(q[2])
    # qc.cx(q[1], q[2])
    # qc.t(q[2])
    # qc.cx(q[0], q[2])
    # qc.tdg(q[2])
    # qc.cx(q[1], q[2])
    # qc.t(q[2])
    # qc.cx(q[0], q[2])
    # qc.h(q[2])
    # qc.sdg(q[2])
    
    # Halving the cost of quantum addition
    # Craig Gidney version
    qc.h(q[2]); qc.t(q[2]) # for |T>
    
    qc.cx(q[0], q[2])
    qc.cx(q[1], q[2])
    qc.cx(q[2], q[1])
    qc.cx(q[2], q[0])
    qc.tdg(q[0])
    qc.tdg(q[1])
    qc.t(q[2])
    qc.cx(q[2], q[0])
    qc.cx(q[2], q[1])
    qc.h(q[2])
    qc.s(q[2])
    
    return qc.to_gate(label='TAND')

def TAND_gate2():
    q = QuantumRegister(3, 'q')
    qc = QuantumCircuit(q, name='TAND')

    qc.h(q[2]); qc.t(q[2]) # for |T>
    
    qc.cx(q[1], q[2])
    qc.cx(q[0], q[2])
    qc.cx(q[2], q[1])
    qc.cx(q[2], q[0])
    qc.tdg(q[0])
    qc.tdg(q[1])
    qc.t(q[2])
    qc.cx(q[2], q[0])
    qc.cx(q[2], q[1])
    qc.h(q[2])
    qc.s(q[2])
    
    return qc.to_gate(label='TAND')

def TAND_R(circuit, qubit1, qubit2, target, creg):
    circuit.h(target)
    circuit.measure(target, creg)
    circuit.cz(qubit1, qubit2).c_if(creg, 0)
    return circuit

def C1_cite(circuit, X, Q, A, creg):
    circuit.x(X[3])
    circuit.x(X[1])
    # circuit = TAND(circuit, X[2], X[3], A[0])
    # circuit = TAND(circuit, X[1], X[3], A[1])
    # circuit = TAND(circuit, A[1], A[0], Q[0])
    circuit.append(TAND_gate(), [X[2], X[3], A[0]])
    circuit.append(TAND_gate(), [X[1], X[3], A[1]])
    circuit.append(TAND_gate(), [A[1], A[0], Q[0]])
    
    circuit.cx(A[0], Q[0])
    circuit.cx(A[1], Q[0])
    circuit = TAND_R(circuit, X[1], X[3], A[1], creg[0])
    circuit = TAND_R(circuit, X[2], X[3], A[0], creg[1])
    circuit.x(X[3])
    circuit.x(X[1])
    # circuit = TAND(circuit, X[2], X[3], Q[1])
    circuit.append(TAND_gate(), [X[2], X[3], Q[1]])

    circuit.cx(X[3], Q[1])
    circuit.cx(X[2], Q[1])
    # circuit = TAND(circuit, X[0], X[1], A[2])
    circuit.append(TAND_gate(), [X[0], X[1], A[2]])

    circuit.cx(X[1], A[2])
    circuit.cx(X[0], A[2])
    # circuit = TAND(circuit, A[2], Q[1], Q[2])
    circuit.append(TAND_gate(), [A[2], Q[1], Q[2]])

    circuit.cx(Q[1], Q[2])
    circuit.cx(A[2], Q[2])
    circuit.cx(X[0], A[2])
    circuit.cx(X[1], A[2])
    circuit = TAND_R(circuit, X[0], X[1], A[2], creg[2])
    
    circuit.x(Q[1])
    circuit.x(Q[2])
    circuit.cx(Q[2], Q[1])
    circuit.cx(Q[2], Q[0])
    return circuit

def C2_cite(circuit, X, Q, A, creg):
    circuit.x(X[3])
    circuit.x(X[1])
    circuit.append(TAND_gate(), [X[2], X[3], Q[1]])
    circuit.append(TAND_gate(), [X[1], X[3], A[0]])
    circuit.append(TAND_gate(), [A[0], Q[1], Q[0]])
    circuit.cx(Q[1], Q[0])
    circuit.cx(A[0], Q[0])
    circuit = TAND_R(circuit, X[1], X[3], A[0], creg[0])
    circuit.x(X[3])
    circuit.x(X[1])
    circuit.cx(X[3], Q[1])

    circuit.append(TAND_gate(), [X[0], X[1], A[1]])
    circuit.cx(X[1], A[1])
    circuit.cx(X[0], A[1])
    
    circuit.append(TAND_gate(), [A[1], Q[1], Q[2]])
    circuit.cx(Q[1], Q[2])
    circuit.cx(A[1], Q[2])
    
    circuit.cx(X[0], A[1])
    circuit.cx(X[1], A[1])
    circuit = TAND_R(circuit, X[0], X[1], A[1], creg[1])
    
    circuit.x(Q[1])
    circuit.x(Q[2])
    circuit.cx(Q[2], Q[1])
    circuit.cx(Q[2], Q[0])
    return circuit

def C3_cite(circuit, X, Q, A, creg):
    circuit.x(X[3])
    circuit.x(X[1])
    circuit.append(TAND_gate(), [X[2], X[3], Q[1]])
    # circuit.append(TAND_gate(), [X[1], X[3], Q[2]])
    circuit.append(TOF_gate(), [X[1], X[3], Q[2]])
    circuit.append(TAND_gate(), [Q[2], Q[1], Q[0]])
    circuit.cx(Q[1], Q[0])
    circuit.cx(Q[2], Q[0])
    circuit.append(TOF_gate(), [X[1], X[3], Q[2]])
    # circuit.ccx(X[1], X[3], Q[2])
    circuit.x(X[3])
    circuit.x(X[1])
    circuit.cx(X[3], Q[1])

    circuit.append(TAND_gate(), [X[0], X[1], A[0]])
    circuit.cx(X[1], A[0])
    circuit.cx(X[0], A[0])
    
    circuit.append(TOF_gate(), [A[0], Q[1], Q[2]])
    circuit.cx(Q[1], Q[2])
    circuit.cx(A[0], Q[2])
    
    circuit.cx(X[0], A[0])
    circuit.cx(X[1], A[0])
    circuit = TAND_R(circuit, X[0], X[1], A[0], creg[0])
    
    circuit.x(Q[1])
    circuit.x(Q[2])
    circuit.cx(Q[2], Q[1])
    circuit.cx(Q[2], Q[0])
    return circuit

def OP_4LZC(circuit, a, b, AN):
    if len(a) == 4:
        circuit.x(a)
        circuit.cx(a[3], b[0])
        # circuit.ccx(a[3],a[2], b[1])
        circuit.append(TOF_gate(), [a[3], a[2], b[1]])
        circuit.cx(b[1], b[0])
        # circuit.ccx(a[1], b[1], AN)
        circuit.append(TOF_gate(), [a[1], b[1], AN])
        circuit.cx(AN, b[0])
        # circuit.ccx(a[0], AN, b[2])
        circuit.append(TOF_gate(), [a[0], AN, b[2]])
        # circuit.ccx(a[1], b[1], AN)
        circuit.append(TOF_gate(), [a[1], b[1], AN])
        circuit.cx(b[2], b[1])
        circuit.cx(b[2], b[0])
        circuit.x(a)
    else:
        raise ValueError(f"error in LZC_4 len(a) != 4\n"
                         f"a ({len(a)} qubits): {a}")
    return circuit

def TA_P_OP_4LZC(circuit, a, b, AN, creg):
    if len(a) == 4:
        circuit.x(a)
        circuit.cx(a[3], b[0])
        circuit.append(TAND_gate2(), [a[2], a[3], b[1]])
        circuit.cx(b[1], b[0])
        circuit.append(TAND_gate2(), [b[1], a[1], AN])
        circuit.cx(AN, b[0])
        circuit.append(TAND_gate2(), [AN, a[0], b[2]])
        circuit = TAND_R(circuit, b[1], a[1], AN, creg)
        circuit.cx(b[2], b[1])
        circuit.cx(b[2], b[0])
        circuit.x(a)
    else:
        raise ValueError(f"error in LZC_4 len(a) != 4\n"
                         f"a ({len(a)} qubits): {a}")
    return circuit

def TA_P_OP_4LZOC(circuit, CTRL, a, b, AN, creg, UseCtrl=False, LZOC=True): # UseCtrl for using ctrl or not, LZOC for using LZC(True) or LOC(False)
    if len(a) == 4:
        if UseCtrl:
            for qubit in a:
                circuit.cx(CTRL, qubit)
        elif LZOC:
            circuit.x(a)
            
        circuit.cx(a[3], b[0])
        circuit.append(TAND_gate2(), [a[2], a[3], b[1]])
        circuit.cx(b[1], b[0])
        circuit.append(TAND_gate2(), [b[1], a[1], AN])
        circuit.cx(AN, b[0])
        circuit.append(TAND_gate2(), [AN, a[0], b[2]])
        circuit = TAND_R(circuit, b[1], a[1], AN, creg)
        circuit.cx(b[2], b[1])
        circuit.cx(b[2], b[0])
        
        if UseCtrl:
            for qubit in a:
                circuit.cx(CTRL, qubit)
        elif LZOC:
            circuit.x(a)
    else:
        raise ValueError(f"error in LZC_4 len(a) != 4\n"
                         f"a ({len(a)} qubits): {a}")
    return circuit

def TA_P_OP_4LZOC_NR(circuit, CTRL, a, b, AN, UseCtrl=False, LZOC=True): # UseCtrl for using ctrl or not, LZOC for using LZC(True) or LOC(False)
    if len(a) == 4:
        if UseCtrl:
            for qubit in a:
                circuit.cx(CTRL, qubit)
        elif LZOC:
            circuit.x(a)
        circuit.cx(a[3], b[0])
        circuit.append(TAND_gate2(), [a[2], a[3], b[1]])
        circuit.cx(b[1], b[0])
        circuit.append(TAND_gate2(), [b[1], a[1], AN])
        circuit.cx(AN, b[0])
        circuit.append(TAND_gate2(), [AN, a[0], b[2]])
        circuit.cx(b[2], b[1])
        circuit.cx(b[2], b[0])
        if UseCtrl:
            for qubit in a:
                circuit.cx(CTRL, qubit)
        elif LZOC:
            circuit.x(a)
    else:
        raise ValueError(f"error in LZC_4 len(a) != 4\n"
                         f"a ({len(a)} qubits): {a}")
    return circuit

def TA_OP_4LZC(circuit, a, b, AN, creg):
    if len(a) == 4:
        circuit.x(a)
        
        circuit.cx(a[3], AN[0])
        circuit.cx(AN[0], b[0])
        
        circuit.append(TAND_gate2(), [AN[0], a[2], AN[1]])
        circuit.cx(AN[1], b[0])
        circuit.cx(AN[1], b[1])
        
        circuit.append(TAND_gate2(), [AN[1], a[1], AN[2]])
        circuit.cx(AN[2], b[0])
        
        circuit.append(TAND_gate2(), [AN[2], a[0], AN[3]])
        circuit.cx(AN[3], b[0])
        circuit.cx(AN[3], b[1])
        circuit.cx(AN[3], b[2])
        
        circuit = TAND_R(circuit, AN[2], a[0], AN[3], creg[0])
        circuit = TAND_R(circuit, AN[1], a[1], AN[2], creg[1])
        circuit = TAND_R(circuit, AN[0], a[2], AN[1], creg[2])
        circuit.cx(a[3], AN[0])
        
        circuit.x(a)
    else:
        raise ValueError(f"error in LZC_4 len(a) != 4\n"
                         f"a ({len(a)} qubits): {a}")
    return circuit

def TA_OP_8LZC(circuit, a, b, AN, creg):
    if len(a) == 8:
        circuit.x(a)
        
        circuit.cx(a[7], AN[0])
        circuit.cx(AN[0], b[0])
        
        circuit.append(TAND_gate2(), [AN[0], a[6], AN[1]])
        circuit.cx(AN[1], b[0])
        circuit.cx(AN[1], b[1])
        
        circuit.append(TAND_gate2(), [AN[1], a[5], AN[2]])
        circuit.cx(AN[2], b[0])
        
        circuit.append(TAND_gate2(), [AN[2], a[4], AN[3]])
        circuit.cx(AN[3], b[0])
        circuit.cx(AN[3], b[1])
        circuit.cx(AN[3], b[2])
        
        circuit.append(TAND_gate2(), [AN[3], a[3], AN[4]])
        circuit.cx(AN[4], b[0])
        
        circuit.append(TAND_gate2(), [AN[4], a[2], AN[5]])
        circuit.cx(AN[5], b[0])
        circuit.cx(AN[5], b[1])
        
        circuit.append(TAND_gate2(), [AN[5], a[1], AN[6]])
        circuit.cx(AN[6], b[0])
        
        circuit.append(TAND_gate2(), [AN[6], a[0], AN[7]])
        circuit.cx(AN[7], b[0])
        circuit.cx(AN[7], b[1])
        circuit.cx(AN[7], b[2])
        circuit.cx(AN[7], b[3])
        
        circuit = TAND_R(circuit, AN[6], a[0], AN[7], creg[0])
        circuit = TAND_R(circuit, AN[5], a[1], AN[6], creg[1])
        circuit = TAND_R(circuit, AN[4], a[2], AN[5], creg[2])
        circuit = TAND_R(circuit, AN[3], a[3], AN[4], creg[3])
        circuit = TAND_R(circuit, AN[2], a[4], AN[3], creg[4])
        circuit = TAND_R(circuit, AN[1], a[5], AN[2], creg[5])
        circuit = TAND_R(circuit, AN[0], a[6], AN[1], creg[6])
        circuit.cx(a[3], AN[0])
        
        circuit.x(a)
    else:
        raise ValueError(f"error in LZC_8 len(a) != 8\n"
                         f"a ({len(a)} qubits): {a}")
    return circuit

def LZC_Basic_theory(circuit, a, b, AN):
    DETAIL = False
    # flip a 
    circuit.x(a)

    # computiing
    for i in range(1,len(a)+1):
        k = 0
        print("i = ",i,"--------") if DETAIL else None
        while i >= pow(2, k):
            if k == 0:
                if i%pow(2, k+1) == pow(2, k):
                    if i==pow(2, k):
                        circuit.cx(a[len(a)-1], b[0])
                    else:
                        circuit.mcx(a[-(i):], b[0])
                    print("i = ",i,"k == 0") if DETAIL else None
            elif k == 1:
                if i%pow(2, k+1) == pow(2, k):
                    if i==pow(2, k):
                        circuit.mcx(a[-(i):], b[1])
                        for j in range(1):
                            circuit.cx(b[1], b[j])
                    else:
                        for j in range(2):
                            circuit.mcx(a[-(i):], b[j])
                    print("i = ",i,"k == 1") if DETAIL else None
            else:
                if i%pow(2, k+1) == pow(2, k):
                    if i==pow(2, k):
                        circuit.mcx(a[-(i):], b[k])
                        for j in range(k):
                            circuit.cx(b[k], b[j])
                    else:
                        circuit.mcx(a[-(i):], AN[0])
                        for j in range(k+1):
                            circuit.cx(AN[0], b[j])
                        circuit.mcx(a[-(i):], AN[0])
                    print("i = ",i,"k == ",k) if DETAIL else None
            k += 1
            
    # a reverse
    circuit.x(a)
    return circuit

def TA_OP_mQLZC(circuit, a, b, AN, LZOC=True): # LZOC for using LZC(True) or LOC(False)
    # flip a 
    circuit.x(a) if LZOC else None
    # computiing
    for i in range(1,len(a)+1):
        k = 0
        # print("i = ",i,"--------")
        while i >= pow(2, k):
            if i%pow(2, k+1) == pow(2, k):
                if i==1:
                    circuit.cx(a[len(a)-1], AN[0])
                    circuit.cx(AN[0], b[0])
                else:
                    circuit.append(TAND_gate2(), [AN[i-2], a[len(a)-i], AN[i-1]])
                    for j in range(k+1):
                        circuit.cx(AN[i-1], b[j])
                # print("i = ",i,"k == ",k)
            k += 1
    return circuit

def TA_OP_mQLZC_R(circuit, a, b, AN, creg, LZOC=True): # LZOC for using LZC(True) or LOC(False)
    # computiing reverse
    n = len(a)
    for i in range(1, n + 1):
        if i < n:
            circuit = TAND_R(circuit, AN[n - 1 - i], a[i - 1], AN[n - i], creg[i - 1])
        if i == n:
            circuit.cx(a[i - 1], AN[0])
    # a reverse
    circuit.x(a) if LZOC else None
    return circuit

def TA_OP_mPQLZC(circuit, X, Y, GAN, AN, Creg, REVERSE=False, LZOC=True):
    m = len(X)
    n_blocks = m // 4
    layers = int(math.log2(n_blocks))
    
    if REVERSE:
        circuit = TA_P_OP_4LZOC(circuit,CTRL=None , a=X[m-4:m], b=[Y[0], Y[1], Y[2]], AN=AN[0], Creg=Creg[0], UseCtrl=False, LZOC=LZOC)
    else:
        circuit = TA_P_OP_4LZOC_NR(circuit,CTRL=None , a=X[m-4:m], b=[Y[0], Y[1], Y[2]], AN=AN[0], UseCtrl=False, LZOC=LZOC)

    nodes = []
    nodes.append({'val': [Y[0], Y[1]], 'zero': Y[2]})
    for i in range(1, n_blocks):
        start = (i - 1) * 3
        block_q = [GAN[start], GAN[start+1], GAN[start+2]] # X from HIGH to LOW：X[12:16], X[8:12], X[4:8]...
        x_start = m - 4 * (i + 1)
        x_end = m - 4 * i
        if REVERSE:
            circuit = TA_P_OP_4LZOC(circuit,CTRL=None , a=X[x_start:x_end], b=block_q, AN=AN[i], Creg=Creg[i], UseCtrl=False, LZOC=LZOC)
        else:
            circuit = TA_P_OP_4LZOC_NR(circuit,CTRL=None , a=X[x_start:x_end], b=block_q, AN=AN[i], UseCtrl=False, LZOC=LZOC)
        nodes.append({'val': [GAN[start], GAN[start+1]], 'zero': GAN[start+2]})

    # --- Step 2: Merge Circuit ---
    gan_ptr = (n_blocks - 1) * 3 
    y_ptr = 3                    
    current_layer_nodes = nodes
    for L in range(layers):
        next_layer_nodes = []
        for i in range(0, len(current_layer_nodes), 2):
            node_H = current_layer_nodes[i]
            node_L = current_layer_nodes[i+1]
            # new Zero flag index: Y[y_ptr] for the leftmost node, GAN[gan_ptr] for the others
            if i == 0:
                target_zero = Y[y_ptr]
                y_ptr += 1
            else:
                target_zero = GAN[gan_ptr]
                gan_ptr += 1
            # 1. Merge value bits: If the high bit is all zero (H_zero=1), take the low bit value
            # Note: Here we need to run TOF according to the length of values inside node
            for j in range(len(node_H['val'])):
                circuit.append(TOF_gate(), [node_H['zero'], node_L['val'][j], node_H['val'][j]])
            # 2. Generate new zero flag: New_Zero = H_zero AND L_zero
            circuit.append(TAND_gate2(), [node_H['zero'], node_L['zero'], target_zero])
            # 3. Correct the original high bit flag (according to your example: cx(new_flag, old_flag))
            circuit.cx(target_zero, node_H['zero'])
            # 4. Package into the next layer's node: The old H_zero is promoted to the new value's highest bit
            next_layer_nodes.append({
                'val': node_H['val'] + [node_H['zero']],
                'zero': target_zero
            })
        current_layer_nodes = next_layer_nodes
    return circuit

def FANOUT(circuit, ctrl_bit, AN, n_FanOut):
    ctrls = [ctrl_bit] + AN
    for i in range(int(math.ceil(math.log2(n_FanOut + 1)))):
        for j in range(pow(2, i)):
            if j + pow(2, i) <= n_FanOut:
                circuit.cx(ctrls[j], ctrls[j + pow(2, i)])
    return circuit

def FANOUT_R(circuit, ctrl_bit, AN, n_FanOut):
    ctrls = [ctrl_bit] + AN
    max_i = int(math.ceil(math.log2(n_FanOut + 1)))
    for i in range(max_i - 1, -1, -1):
        for j in range(pow(2, i) - 1, -1, -1):
            if j + pow(2, i) <= n_FanOut:
                circuit.cx(ctrls[j], ctrls[j + pow(2, i)])
    return circuit

def FO_TA_OP_mPQLZC(circuit, X, Y, GAN, AN, FO_AN, Creg, REVERSE=False, LZOC=True):
    m = len(X)
    n_blocks = m // 4
    layers = int(math.log2(n_blocks))
    
    if REVERSE:
        circuit = TA_P_OP_4LZOC(circuit,CTRL=None , a=X[m-4:m], b=[Y[0], Y[1], Y[2]], AN=AN[0], Creg=Creg[0], UseCtrl=False, LZOC=LZOC)
    else:
        circuit = TA_P_OP_4LZOC_NR(circuit,CTRL=None , a=X[m-4:m], b=[Y[0], Y[1], Y[2]], AN=AN[0], UseCtrl=False, LZOC=LZOC)

    nodes = []
    nodes.append({'val': [Y[0], Y[1]], 'zero': Y[2]})
    for i in range(1, n_blocks):
        start = (i - 1) * 3
        block_q = [GAN[start], GAN[start+1], GAN[start+2]] # X from HIGH to LOW：X[12:16], X[8:12], X[4:8]...
        x_start = m - 4 * (i + 1)
        x_end = m - 4 * i
        if REVERSE:
            circuit = TA_P_OP_4LZOC(circuit,CTRL=None , a=X[m-4:m], b=[Y[0], Y[1], Y[2]], AN=AN[0], Creg=Creg[0], UseCtrl=False, LZOC=LZOC)
        else:
            circuit = TA_P_OP_4LZOC_NR(circuit,CTRL=None , a=X[x_start:x_end], b=block_q, AN=AN[i], UseCtrl=False, LZOC=LZOC)
        nodes.append({'val': [GAN[start], GAN[start+1]], 'zero': GAN[start+2]})

    # --- Step 2: Merge Circuit ---
    gan_ptr = (n_blocks - 1) * 3 
    y_ptr = 3                    
    current_layer_nodes = nodes
    for L in range(layers):
        fanoutIndex = 0
        next_layer_nodes = []
        for i in range(0, len(current_layer_nodes), 2):
            node_H = current_layer_nodes[i]
            node_L = current_layer_nodes[i+1]
            # new Zero flag index: Y[y_ptr] for the leftmost node, GAN[gan_ptr] for the others
            if i == 0:
                target_zero = Y[y_ptr]
                y_ptr += 1
            else:
                target_zero = GAN[gan_ptr]
                gan_ptr += 1
            ### Fan-out the high bit zero flag to FO_AN ancilla qubits
            layer_FO_AN = FO_AN[fanoutIndex: fanoutIndex + len(node_H['val'])]
            fanoutIndex += len(node_H['val'])
            circuit = FANOUT(circuit, node_H['zero'], layer_FO_AN, len(node_H['val']))
            # 1. Merge value bits: If the high bit is all zero (H_zero=1), take the low bit value
            for j in range(len(node_H['val'])):
                circuit.append(TOF_gate(), [layer_FO_AN[j], node_L['val'][j], node_H['val'][j]])
            # 2. Generate new zero flag: New_Zero = H_zero AND L_zero
            circuit.append(TAND_gate2(), [node_H['zero'], node_L['zero'], target_zero])
            ### Unfan-out the high bit zero flag            
            circuit = FANOUT_R(circuit, node_H['zero'], layer_FO_AN, len(node_H['val']))
            # 3. Correct the original high bit flag (according to your example: cx(new_flag, old_flag))
            circuit.cx(target_zero, node_H['zero'])
            # 4. Package into the next layer's node: The old H_zero is promoted to the new value's highest bit
            next_layer_nodes.append({
                'val': node_H['val'] + [node_H['zero']],
                'zero': target_zero
            })
        current_layer_nodes = next_layer_nodes
    return circuit

def FO_TA_OP_mPQLZOC(circuit, CTRL, X, Y, GAN, AN, FO_AN, Creg, REVERSE=False):
    m = len(X)
    n_blocks = m // 4
    layers = int(math.log2(n_blocks))
    if REVERSE:
        circuit = TA_P_OP_4LZOC(circuit, CTRL, X[m-4:m], [Y[0], Y[1], Y[2]], AN[0], Creg[0], UseCtrl=True, LZOC=False)
    else:
        circuit = TA_P_OP_4LZOC_NR(circuit, CTRL, X[m-4:m], [Y[0], Y[1], Y[2]], AN[0], UseCtrl=True, LZOC=False)
    nodes = []
    nodes.append({'val': [Y[0], Y[1]], 'zero': Y[2]})
    for i in range(1, n_blocks):
        start = (i - 1) * 3
        block_q = [GAN[start], GAN[start+1], GAN[start+2]] # X from HIGH to LOW：X[12:16], X[8:12], X[4:8]...
        x_start = m - 4 * (i + 1)
        x_end = m - 4 * i
        if REVERSE:
            circuit = TA_P_OP_4LZOC(circuit, CTRL, X[x_start:x_end], block_q, AN[i], Creg[i], UseCtrl=True, LZOC=False)
        else:
            circuit = TA_P_OP_4LZOC_NR(circuit, CTRL, X[x_start:x_end], block_q, AN[i], UseCtrl=True, LZOC=False)
        nodes.append({'val': [GAN[start], GAN[start+1]], 'zero': GAN[start+2]})
    # --- Merge Circuit ---
    gan_ptr = (n_blocks - 1) * 3 
    y_ptr = 3                    
    current_layer_nodes = nodes
    for L in range(layers):
        fanoutIndex = 0
        next_layer_nodes = []
        for i in range(0, len(current_layer_nodes), 2):
            node_H = current_layer_nodes[i]
            node_L = current_layer_nodes[i+1]
            if i == 0:
                target_zero = Y[y_ptr]
                y_ptr += 1
            else:
                target_zero = GAN[gan_ptr]
                gan_ptr += 1
            layer_FO_AN = FO_AN[fanoutIndex: fanoutIndex + len(node_H['val'])]
            fanoutIndex += len(node_H['val'])
            circuit = FANOUT(circuit, node_H['zero'], layer_FO_AN, len(node_H['val']))
            for j in range(len(node_H['val'])):
                circuit.append(TOF_gate(), [layer_FO_AN[j], node_L['val'][j], node_H['val'][j]])
            circuit.append(TAND_gate2(), [node_H['zero'], node_L['zero'], target_zero])
            circuit = FANOUT_R(circuit, node_H['zero'], layer_FO_AN, len(node_H['val']))
            circuit.cx(target_zero, node_H['zero'])
            next_layer_nodes.append({'val': node_H['val'] + [node_H['zero']],'zero': target_zero})
        current_layer_nodes = next_layer_nodes
    return circuit


if TEST_CASE==1:
    # C1_cite #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(3, 'A')
    Tcreg = ClassicalRegister(3, 'Tc')
    creg = ClassicalRegister(3, 'c')
    circuit = QuantumCircuit(Xreg, Qreg, Areg, Tcreg, creg)

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])
    circuit = C1_cite(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit.measure(Qreg, creg) if MEASURE_CASE else None

elif TEST_CASE==2:
    # C2_cite #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(2, 'A')
    Tcreg = ClassicalRegister(2, 'Tc')
    creg = ClassicalRegister(3, 'c')
    circuit = QuantumCircuit(Xreg, Qreg, Areg, Tcreg, creg)

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])
    circuit = C2_cite(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit.measure(Qreg, creg) if MEASURE_CASE else None

elif TEST_CASE==3:
    # C3_cite #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(1, 'A')
    Tcreg = ClassicalRegister(1, 'Tc')
    creg = ClassicalRegister(3, 'c')
    circuit = QuantumCircuit(Xreg, Qreg, Areg, Tcreg, creg)

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])
    circuit = C3_cite(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit.measure(Qreg, creg) if MEASURE_CASE else None
    
elif TEST_CASE==4:
    # OP_4LZC #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(1, 'A')
    Tcreg = ClassicalRegister(0, 'Tc')
    creg = ClassicalRegister(3, 'c')
    circuit = QuantumCircuit(Xreg, Qreg, Areg, Tcreg, creg)

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])
    circuit = OP_4LZC(circuit, Xreg, Qreg, Areg)
    circuit.measure(Qreg, creg) if MEASURE_CASE else None
    
elif TEST_CASE==5:
    # TA_P_OP_4LZC #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(1, 'A')
    Tcreg = ClassicalRegister(1, 'Tc')
    creg = ClassicalRegister(3, 'c')
    circuit = QuantumCircuit(Xreg, Qreg, Areg, Tcreg, creg)

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])
    circuit = TA_P_OP_4LZC(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit.measure(Qreg, creg) if MEASURE_CASE else None
    
elif TEST_CASE==6:
    # TA_OP_4LZC #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(4, 'A')
    Tcreg = ClassicalRegister(3, 'Tc')
    creg = ClassicalRegister(3, 'c')
    circuit = QuantumCircuit(Xreg, Qreg, Areg, Tcreg, creg)

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])
    circuit = TA_OP_4LZC(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit.measure(Qreg, creg) if MEASURE_CASE else None
    
elif TEST_CASE==7:
    # C1_cite_8LZC #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(3, 'A')
    Tcreg = ClassicalRegister(3, 'Tc')
    XXreg = QuantumRegister(4, 'XX')
    QQreg = QuantumRegister(3, 'QQ')
    AAreg = QuantumRegister(3, 'AA')
    TTcreg = ClassicalRegister(3, 'TTc')
    Hreg = QuantumRegister(1, 'H')
    creg = ClassicalRegister(4, 'c')
    circuit = QuantumCircuit(Hreg, Xreg, Qreg, Areg, Tcreg, XXreg, QQreg, AAreg, TTcreg, creg)
    
    if MEASURE_CASE:
        InputArray = [XXreg[i] for i in range(4)] + [Xreg[i] for i in range(4)] # [0,1,2,3,4,5,6,7] -> [XX0,XX1,XX2,XX3,X0,X1,X2,X3]
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(InputArray[i])
    circuit = C1_cite(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit = C1_cite(circuit, XXreg, QQreg, AAreg, TTcreg)
    # circuit.barrier()
    circuit.append(TOF_gate(), [Qreg[2], QQreg[1], Qreg[1]])
    circuit.append(TOF_gate(), [Qreg[2], QQreg[0], Qreg[0]])
    circuit.append(TAND_gate2(), [Qreg[2], QQreg[2], Hreg[0]])
    # circuit.ccx(Qreg[2], QQreg[2], Hreg[0])
    circuit.cx(Hreg[0], Qreg[2])
    circuit.measure(Hreg, creg[3]) if MEASURE_CASE else None
    circuit.measure(Qreg, creg[:3]) if MEASURE_CASE else None
    
elif TEST_CASE==8:
    # C2_cite_8LZC #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(2, 'A')
    Tcreg = ClassicalRegister(2, 'Tc')
    XXreg = QuantumRegister(4, 'XX')
    QQreg = QuantumRegister(3, 'QQ')
    AAreg = QuantumRegister(2, 'AA')
    TTcreg = ClassicalRegister(2, 'TTc')
    Hreg = QuantumRegister(1, 'H')
    creg = ClassicalRegister(4, 'c')
    circuit = QuantumCircuit(Hreg, Xreg, Qreg, Areg, Tcreg, XXreg, QQreg, AAreg, TTcreg, creg)
    
    if MEASURE_CASE:
        InputArray = [XXreg[i] for i in range(4)] + [Xreg[i] for i in range(4)] # [0,1,2,3,4,5,6,7] -> [XX0,XX1,XX2,XX3,X0,X1,X2,X3]
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(InputArray[i])
    circuit = C2_cite(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit = C2_cite(circuit, XXreg, QQreg, AAreg, TTcreg)
    # circuit.barrier()
    circuit.append(TOF_gate(), [Qreg[2], QQreg[1], Qreg[1]])
    circuit.append(TOF_gate(), [Qreg[2], QQreg[0], Qreg[0]])
    circuit.append(TAND_gate2(), [Qreg[2], QQreg[2], Hreg[0]])
    # circuit.ccx(Qreg[2], QQreg[2], Hreg[0])
    circuit.cx(Hreg[0], Qreg[2])
    circuit.measure(Hreg, creg[3]) if MEASURE_CASE else None
    circuit.measure(Qreg, creg[:3]) if MEASURE_CASE else None
    
elif TEST_CASE==9:
    # C2_cite_8LZC #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(1, 'A')
    Tcreg = ClassicalRegister(1, 'Tc')
    XXreg = QuantumRegister(4, 'XX')
    QQreg = QuantumRegister(3, 'QQ')
    AAreg = QuantumRegister(1, 'AA')
    TTcreg = ClassicalRegister(1, 'TTc')
    Hreg = QuantumRegister(1, 'H')
    creg = ClassicalRegister(4, 'c')
    circuit = QuantumCircuit(Hreg, Xreg, Qreg, Areg, Tcreg, XXreg, QQreg, AAreg, TTcreg, creg)
    
    if MEASURE_CASE:
        InputArray = [XXreg[i] for i in range(4)] + [Xreg[i] for i in range(4)] # [0,1,2,3,4,5,6,7] -> [XX0,XX1,XX2,XX3,X0,X1,X2,X3]
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(InputArray[i])
    circuit = C3_cite(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit = C3_cite(circuit, XXreg, QQreg, AAreg, TTcreg)
    # circuit.barrier()
    circuit.append(TOF_gate(), [Qreg[2], QQreg[1], Qreg[1]])
    circuit.append(TOF_gate(), [Qreg[2], QQreg[0], Qreg[0]])
    circuit.append(TAND_gate2(), [Qreg[2], QQreg[2], Hreg[0]])
    # circuit.ccx(Qreg[2], QQreg[2], Hreg[0])
    circuit.cx(Hreg[0], Qreg[2])
    circuit.measure(Hreg, creg[3]) if MEASURE_CASE else None
    circuit.measure(Qreg, creg[:3]) if MEASURE_CASE else None
    
elif TEST_CASE==10:
    # TA_OP_PQLZC #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(1, 'A')
    Tcreg = ClassicalRegister(1, 'Tc')
    XXreg = QuantumRegister(4, 'XX')
    QQreg = QuantumRegister(3, 'QQ')
    AAreg = QuantumRegister(1, 'AA')
    TTcreg = ClassicalRegister(1, 'TTc')
    Hreg = QuantumRegister(1, 'H')
    creg = ClassicalRegister(4, 'c')
    circuit = QuantumCircuit(Hreg, Xreg, Qreg, Areg, Tcreg, XXreg, QQreg, AAreg, TTcreg, creg)
    
    if MEASURE_CASE:
        InputArray = [XXreg[i] for i in range(4)] + [Xreg[i] for i in range(4)] # [0,1,2,3,4,5,6,7] -> [XX0,XX1,XX2,XX3,X0,X1,X2,X3]
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(InputArray[i])
    circuit = TA_P_OP_4LZC(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit = TA_P_OP_4LZC(circuit, XXreg, QQreg, AAreg, TTcreg)
    # merge citcuits
    circuit.append(TOF_gate(), [Qreg[2], QQreg[1], Qreg[1]])
    circuit.append(TOF_gate(), [Qreg[2], QQreg[0], Qreg[0]])
    circuit.append(TAND_gate2(), [Qreg[2], QQreg[2], Hreg[0]])
    circuit.cx(Hreg[0], Qreg[2])
    circuit.measure(Hreg, creg[3]) if MEASURE_CASE else None
    circuit.measure(Qreg, creg[:3]) if MEASURE_CASE else None
    
elif TEST_CASE==11:
    # TA_OP_8LZC #
    Xreg = QuantumRegister(8, 'X')
    Qreg = QuantumRegister(4, 'Q')
    Areg = QuantumRegister(8, 'A')
    Tcreg = ClassicalRegister(7, 'Tc')
    creg = ClassicalRegister(4, 'c')
    circuit = QuantumCircuit(Xreg, Qreg, Areg, Tcreg, creg)

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])
    circuit = TA_OP_8LZC(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit.measure(Qreg, creg) if MEASURE_CASE else None

elif TEST_CASE==12:
    # FO_TA_OP_PQLZC #
    Xreg = QuantumRegister(4, 'X')
    Qreg = QuantumRegister(3, 'Q')
    Areg = QuantumRegister(1, 'A')
    Tcreg = ClassicalRegister(1, 'Tc')
    XXreg = QuantumRegister(4, 'XX')
    QQreg = QuantumRegister(3, 'QQ')
    AAreg = QuantumRegister(1, 'AA')
    TTcreg = ClassicalRegister(1, 'TTc')
    Hreg = QuantumRegister(1, 'H')
    ANreg = QuantumRegister(2, 'AN')
    creg = ClassicalRegister(4, 'c')
    circuit = QuantumCircuit(Hreg, Xreg, Qreg, Areg, Tcreg, XXreg, QQreg, AAreg, ANreg, TTcreg, creg)

    if MEASURE_CASE:
        InputArray = [XXreg[i] for i in range(4)] + [Xreg[i] for i in range(4)] # [0,1,2,3,4,5,6,7] -> [XX0,XX1,XX2,XX3,X0,X1,X2,X3]
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(InputArray[i])
    circuit = TA_P_OP_4LZC(circuit, Xreg, Qreg, Areg, Tcreg)
    circuit = TA_P_OP_4LZC(circuit, XXreg, QQreg, AAreg, TTcreg)
    # merge citcuits
    circuit.cx(Qreg[2], ANreg[0])
    circuit.cx(Qreg[2], ANreg[1])
    circuit.append(TOF_gate(), [ANreg[0], QQreg[1], Qreg[1]])
    circuit.append(TOF_gate(), [ANreg[1], QQreg[0], Qreg[0]])
    circuit.append(TAND_gate2(), [Qreg[2], QQreg[2], Hreg[0]])
    circuit.cx(Qreg[2], ANreg[1])
    circuit.cx(Qreg[2], ANreg[0])
    circuit.cx(Hreg[0], Qreg[2])
    circuit.measure(Hreg, creg[3]) if MEASURE_CASE else None
    circuit.measure(Qreg, creg[:3]) if MEASURE_CASE else None

elif TEST_CASE==13: 
    # LZC_Basic theory
    # b has (floor(log2(m)) + 1) qubits
    b_bits = int(math.floor(math.log2(m))) + 1

    if SIM_QISKIT and (not QASM_SliQSim):
        Xreg = QuantumRegister(m, 'X')          # a
        Qreg = QuantumRegister(b_bits, 'Q')     # b
        Areg = QuantumRegister(1, 'A')          # AN (1 ancilla qubit)
        creg = ClassicalRegister(b_bits, 'c')   # measure b
        circuit = QuantumCircuit(Xreg, Qreg, Areg, creg)
    elif QASM_SliQSim and (not SIM_QISKIT):
        # SliQSim-friendly naming: use only 'q' and 'c'
        num_qubits = m + b_bits + 1
        q = QuantumRegister(num_qubits, 'q')
        creg = ClassicalRegister(b_bits, 'c')
        circuit = QuantumCircuit(q, creg)
        # Allocate by indices (like your SliQSim example)
        current_index = 0
        a = q[current_index:current_index + m]
        current_index += m
        b = q[current_index:current_index + b_bits]
        current_index += b_bits
        AN = q[current_index:current_index + 1]  # 1 ancilla qubit
    else:
        raise ValueError("Please set exactly one of SIM_QISKIT or QASM_SliQSim to True for TEST_CASE==13.")
    
    if (SIM_QISKIT and (not QASM_SliQSim)) or (QASM_SliQSim and (not SIM_QISKIT)) and MEASURE_CASE:
        # Randomly prepare input |a> using a random integer (0..2^m-1)
        if SIM_QISKIT:
            for i in range(m):
                if (a_val >> i) & 1:
                    circuit.x(Xreg[i])
            circuit = LZC_Basic_theory(circuit, Xreg, Qreg, Areg)
            circuit.measure(Qreg, creg) if MEASURE_CASE else None

        if QASM_SliQSim:
            for i in range(m):
                if (a_val >> i) & 1:
                    circuit.x(a[i])
            circuit = LZC_Basic_theory(circuit, a, b, AN)
            circuit.measure(b, creg) if MEASURE_CASE else None
    
elif TEST_CASE==14:
    # TA_OP_mPQLZC
    # --- Parameters ---
    # m must be multiple of 4 (because n_blocks = m // 4)
    # REVERSE controls whether you call the reversible 4LZC (needs Tc classical bits)
    REVERSE = False if QASM_SliQSim else True # or False
    if (m % 4) != 0:
        raise ValueError(f"m must be multiple of 4, got m={m}")
    
    n_blocks = m // 4
    layers = int(math.log2(n_blocks))

    if (1 << layers) != n_blocks:
        raise ValueError(f"n_blocks must be power of 2 for this tree merge, got n_blocks={n_blocks}")

    # Y holds final output bits: (layers+3) bits
    # - initial: Y[0], Y[1], Y[2]
    # - plus one "leftmost" zero flag per layer stored into Y[3], Y[4], ...
    y_bits = 3 + layers

    # GAN usage in your code:
    # - Step 1: (n_blocks-1) blocks * 3 bits each => 3*(n_blocks-1)
    # - Step 2: extra zero flags stored into GAN for non-leftmost merges:
    #   total extra = (n_blocks - 1 - layers)
    gan_bits = 3 * (n_blocks - 1) + (n_blocks - 1 - layers)

    # AN has one ancilla per 4LZC block
    an_bits = n_blocks

    # --- Build circuit (Qiskit vs SliQSim) ---
    if SIM_QISKIT and (not QASM_SliQSim):
        Xreg = QuantumRegister(m, 'X')              # input
        Yreg = QuantumRegister(y_bits, 'Y')         # output + flags
        GANreg = QuantumRegister(gan_bits, 'G')     # garbage/intermediate
        ANreg = QuantumRegister(an_bits, 'A')       # ancilla per block

        Tc = ClassicalRegister(n_blocks, 'Tc')      # used only if REVERSE=True
        creg = ClassicalRegister(y_bits, 'c')       # measurement of Y
        circuit = QuantumCircuit(Xreg, Yreg, GANreg, ANreg, Tc, creg)

    elif QASM_SliQSim and (not SIM_QISKIT):
        # SliQSim-friendly naming: use only 'q' and 'c'
        num_qubits = m + y_bits + gan_bits + an_bits
        q = QuantumRegister(num_qubits, 'q')

        # Use a single classical register 'c'
        # Layout: [0:n_blocks) for Tc, [n_blocks:n_blocks+y_bits) for measurement
        c_all = ClassicalRegister(n_blocks + y_bits, 'c') if REVERSE else ClassicalRegister(y_bits, 'c')
        circuit = QuantumCircuit(q, c_all)
        current_index = 0
        Xreg = q[current_index:current_index + m]
        current_index += m
        Yreg = q[current_index:current_index + y_bits]
        current_index += y_bits
        GANreg = q[current_index:current_index + gan_bits]
        current_index += gan_bits
        ANreg = q[current_index:current_index + an_bits]
        current_index += an_bits
        Tc = c_all[0:n_blocks] if REVERSE else None
        creg = c_all[n_blocks:n_blocks + y_bits] if REVERSE else c_all[0:y_bits]

    else:
        raise ValueError("Please set exactly one of SIM_QISKIT or QASM_SliQSim to True for TEST_CASE==14.")

    # --- Random input preparation + run circuit ---
    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])

    circuit = TA_OP_mPQLZC(
        circuit, Xreg, Yreg, GANreg, ANreg, Tc, # Creg (classical bits), only meaningful if REVERSE=True
        REVERSE=REVERSE, LZOC=TEST_LZOC
    )
    # --- Measure output (Y) ---
    circuit.measure(Yreg, creg)
    
elif TEST_CASE==15:
    # TA_OP_mQLZC/LOC
    # b has (floor(log2(m)) + 1) qubits
    b_bits = int(math.floor(math.log2(m))) + 1

    # Decide whether to use reverse/uncompute circuit
    # SliQSim usually doesn't like extra classical regs / naming, so default to False there
    REVERSE = False if QASM_SliQSim else True  # or False

    if SIM_QISKIT and (not QASM_SliQSim):
        # Qiskit style: multiple registers are ok
        areg = QuantumRegister(m, 'X')            # a
        breg = QuantumRegister(b_bits, 'Q')       # b
        anreg = QuantumRegister(m, 'A')           # AN: n bits (as your function comment)

        # Tc is only needed when REVERSE=True (TAND_R uses classical bits)
        if REVERSE:
            Tc = ClassicalRegister(m - 1, 'Tc')   # reverse uses creg[i-1] for i < n
            creg = ClassicalRegister(b_bits, 'c')
            circuit = QuantumCircuit(areg, breg, anreg, Tc, creg)
        else:
            creg = ClassicalRegister(b_bits, 'c')
            circuit = QuantumCircuit(areg, breg, anreg, creg)

    elif QASM_SliQSim and (not SIM_QISKIT):
        # SliQSim style: single 'q' register and slice allocations
        # classical also prefer a single 'c'
        tc_bits = (m - 1) if REVERSE else 0
        num_qubits = m + b_bits + m  # a + b + AN
        q = QuantumRegister(num_qubits, 'q')
        c_all = ClassicalRegister(b_bits, 'c')
        circuit = QuantumCircuit(q, c_all)
        current_index = 0
        areg = q[current_index:current_index + m]
        current_index += m
        breg = q[current_index:current_index + b_bits]
        current_index += b_bits
        anreg = q[current_index:current_index + m]
        current_index += m
        creg = c_all[0:b_bits]

    else:
        raise ValueError("Please set exactly one of SIM_QISKIT or QASM_SliQSim to True for TEST_CASE==15.")

    if MEASURE_CASE:
        if TEST_LZOC:
            print(f"[TA_OP_mQLZC] REVERSE={REVERSE}")
        else:
            print(f"[TA_OP_mQLOC] REVERSE={REVERSE}")
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(areg[i])

    circuit = TA_OP_mQLZC(circuit, areg, breg, anreg, TEST_LZOC)

    if REVERSE:
        # Run reverse/uncompute + a reverse inside
        # Note: TA_OP_mQLZC_R expects creg length >= (m-1)
        circuit = TA_OP_mQLZC_R(circuit, areg, breg, anreg, Tc, TEST_LZOC) 

    # -------------------------------------------------------------------------
    # Measure output
    # -------------------------------------------------------------------------
    if MEASURE_CASE:
        circuit.measure(breg, creg)

elif TEST_CASE==16:
    # FO_TA_OP_mPQLZC
    # --- Parameters ---
    # m must be multiple of 4 (because n_blocks = m // 4)
    # REVERSE controls whether you call the reversible 4LZC (needs Tc classical bits)
    REVERSE = False if QASM_SliQSim else True # or False
    if (m % 4) != 0:
        raise ValueError(f"m must be multiple of 4, got m={m}")
    n_blocks = m // 4
    layers = int(math.log2(n_blocks))
    if (1 << layers) != n_blocks:
        raise ValueError(f"n_blocks must be power of 2 for this tree merge, got n_blocks={n_blocks}")
    # Y holds final output bits: (layers+3) bits
    # - initial: Y[0], Y[1], Y[2]
    # - plus one "leftmost" zero flag per layer stored into Y[3], Y[4], ...
    y_bits = 3 + layers
    # GAN usage in your code:
    # - Step 1: (n_blocks-1) blocks * 3 bits each => 3*(n_blocks-1)
    # - Step 2: extra zero flags stored into GAN for non-leftmost merges:
    #   total extra = (n_blocks - 1 - layers)
    gan_bits = 3 * (n_blocks - 1) + (n_blocks - 1 - layers)
    # AN has one ancilla per 4LZC block, 2FanOut anciila/per merge(first layer:2*(n/8)=n_blocks) 
    an_bits = n_blocks
    FO_an_bits = n_blocks
    # --- Build circuit (Qiskit vs SliQSim) ---
    if SIM_QISKIT and (not QASM_SliQSim):
        Xreg = QuantumRegister(m, 'X')              # input
        Yreg = QuantumRegister(y_bits, 'Y')         # output + flags
        GANreg = QuantumRegister(gan_bits, 'G')     # garbage/intermediate
        ANreg = QuantumRegister(an_bits, 'A')       # ancilla per block
        FO_ANreg = QuantumRegister(FO_an_bits, 'FO_A')  # FanOut ancilla per merge
        Tc = ClassicalRegister(n_blocks, 'Tc')      # used only if REVERSE=True
        creg = ClassicalRegister(y_bits, 'c')       # measurement of Y
        circuit = QuantumCircuit(Xreg, Yreg, GANreg, ANreg, FO_ANreg, Tc, creg)
    elif QASM_SliQSim and (not SIM_QISKIT):
        # SliQSim-friendly naming: use only 'q' and 'c'
        num_qubits = m + y_bits + gan_bits + an_bits + FO_an_bits
        q = QuantumRegister(num_qubits, 'q')
        c_all = ClassicalRegister(n_blocks + y_bits, 'c') if REVERSE else ClassicalRegister(y_bits, 'c')
        circuit = QuantumCircuit(q, c_all)
        current_index = 0
        Xreg = q[current_index:current_index + m]
        current_index += m
        Yreg = q[current_index:current_index + y_bits]
        current_index += y_bits
        GANreg = q[current_index:current_index + gan_bits]
        current_index += gan_bits
        ANreg = q[current_index:current_index + an_bits]
        current_index += an_bits
        FO_ANreg = q[current_index:current_index + FO_an_bits]
        current_index += FO_an_bits
        Tc = c_all[0:n_blocks] if REVERSE else None
        creg = c_all[n_blocks:n_blocks + y_bits] if REVERSE else c_all[0:y_bits]
    else:
        raise ValueError("Please set exactly one of SIM_QISKIT or QASM_SliQSim to True for TEST_CASE==16.")

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])

    circuit = FO_TA_OP_mPQLZC(
        circuit, Xreg, Yreg, GANreg, ANreg, FO_ANreg, Tc, # Creg (classical bits), only meaningful if REVERSE=True
        REVERSE=REVERSE, LZOC=TEST_LZOC
    )
    circuit.measure(Yreg, creg)

elif TEST_CASE==17:
    # FO_TA_OP_mPQLZOC
    # --- Parameters ---
    # m must be multiple of 4 (because n_blocks = m // 4)
    # REVERSE controls whether you call the reversible 4LZC (needs Tc classical bits)
    REVERSE = False if QASM_SliQSim else True # or False
    if (m % 4) != 0:
        raise ValueError(f"m must be multiple of 4, got m={m}")
    n_blocks = m // 4
    layers = int(math.log2(n_blocks))
    if (1 << layers) != n_blocks:
        raise ValueError(f"n_blocks must be power of 2 for this tree merge, got n_blocks={n_blocks}")
    # Y holds final output bits: (layers+3) bits
    # - initial: Y[0], Y[1], Y[2]
    # - plus one "leftmost" zero flag per layer stored into Y[3], Y[4], ...
    y_bits = 3 + layers
    # GAN usage in your code:
    # - Step 1: (n_blocks-1) blocks * 3 bits each => 3*(n_blocks-1)
    # - Step 2: extra zero flags stored into GAN for non-leftmost merges:
    #   total extra = (n_blocks - 1 - layers)
    gan_bits = 3 * (n_blocks - 1) + (n_blocks - 1 - layers)
    # AN has one ancilla per 4LZC block, 2FanOut anciila/per merge(first layer:2*(n/8)=n_blocks) 
    an_bits = n_blocks
    FO_an_bits = n_blocks
    # --- Build circuit (Qiskit vs SliQSim) ---
    if SIM_QISKIT and (not QASM_SliQSim):
        CLreg = QuantumRegister(1, 'CTRL')              # Controlinput
        Xreg = QuantumRegister(m, 'X')              # input
        Yreg = QuantumRegister(y_bits, 'Y')         # output + flags
        GANreg = QuantumRegister(gan_bits, 'G')     # garbage/intermediate
        ANreg = QuantumRegister(an_bits, 'A')       # ancilla per block
        FO_ANreg = QuantumRegister(FO_an_bits, 'FO_A')  # FanOut ancilla per merge
        Tc = ClassicalRegister(n_blocks, 'Tc')      # used only if REVERSE=True
        creg = ClassicalRegister(y_bits, 'c')       # measurement of Y
        circuit = QuantumCircuit(CLreg, Xreg, Yreg, GANreg, ANreg, FO_ANreg, Tc, creg)
    elif QASM_SliQSim and (not SIM_QISKIT):
        # SliQSim-friendly naming: use only 'q' and 'c'
        num_qubits = m + y_bits + gan_bits + an_bits + FO_an_bits + 1 # +1 for control qubit
        q = QuantumRegister(num_qubits, 'q')
        c_all = ClassicalRegister(n_blocks + y_bits, 'c') if REVERSE else ClassicalRegister(y_bits, 'c')
        circuit = QuantumCircuit(q, c_all)
        current_index = 0
        CLreg = q[current_index:current_index + 1]  # Controlinput
        current_index += 1
        Xreg = q[current_index:current_index + m]
        current_index += m
        Yreg = q[current_index:current_index + y_bits]
        current_index += y_bits
        GANreg = q[current_index:current_index + gan_bits]
        current_index += gan_bits
        ANreg = q[current_index:current_index + an_bits]
        current_index += an_bits
        FO_ANreg = q[current_index:current_index + FO_an_bits]
        current_index += FO_an_bits
        Tc = c_all[0:n_blocks] if REVERSE else None
        creg = c_all[n_blocks:n_blocks + y_bits] if REVERSE else c_all[0:y_bits]
    else:
        raise ValueError("Please set exactly one of SIM_QISKIT or QASM_SliQSim to True for TEST_CASE==16.")

    if MEASURE_CASE:
        for i in range(m):
            if (a_val >> i) & 1:
                circuit.x(Xreg[i])
        circuit.x(CLreg[0]) if TEST_CTRL and ctrl_val == 1 else None  # Set control to |1> for testing

    circuit = FO_TA_OP_mPQLZOC(
        circuit, CLreg, Xreg, Yreg, GANreg, ANreg, FO_ANreg, Tc, # Creg (classical bits), only meaningful if REVERSE=True
        REVERSE=REVERSE
    )
    circuit.measure(Yreg, creg)
    
elif TEST_CASE==0:
    # Test TAND gate #
    qreg = QuantumRegister(3, 'q')
    creg = ClassicalRegister(1, 'c')
    circuit = QuantumCircuit(qreg, creg)

    circuit.append(TOF_gate(), [qreg[0], qreg[1], qreg[2]])
    # circuit.ccx(qreg[0], qreg[1], qreg[2])
    circuit.measure(qreg[2], creg[0])
    

if SIM_QISKIT:
    print("\nRunning simulation...")
    aersim = AerSimulator()
    transpiled_circuit = transpile(circuit, aersim, basis_gates=basis_gates)

if MEASURE_CASE and SIM_QISKIT:
    result = aersim.run(transpiled_circuit, shots=1024).result()
    counts = result.get_counts()
    print('Measurement Counts:', counts)

    C_counts = {}
    for bitstring, count in counts.items():
        if (TEST_CASE<7):
            creg_bits = bitstring[:3]   
        elif (TEST_CASE<=12): 
            creg_bits = bitstring[:4]
        else:
            ans_bits = int(math.floor(math.log2(m))) + 1
            creg_bits = bitstring[:ans_bits]
        C_counts[creg_bits] = C_counts.get(creg_bits, 0) + count
    print(f"\033[91mResult Measurement C_Counts: {C_counts}\033[0m")


    plot_distribution(counts, title='LZC 4 Circuit Simulation Result')

if CIRCUIT_ANALYSIS:
    from qiskit.converters import circuit_to_dag
    print("\nCircuit Information:")
    print("Number of qubits =", circuit.num_qubits)
    print("Circuit Depth =", circuit.depth())
    print("Total Gate Count =", circuit.count_ops())

    decomposed_circuit = circuit.decompose()
    print("Total Gate Count (decomposed) =", decomposed_circuit.count_ops())
    total_basic_gate_count = sum(decomposed_circuit.count_ops().values())
    print("Total Basic Gate Count =", total_basic_gate_count)
    print("decomposed Circuit Depth =", decomposed_circuit.depth())

    print('\ntranspiled_circuit Information')
    print("Total Gate Count (transpiled) =", transpiled_circuit.count_ops())
    total_basic_gate_count = sum(transpiled_circuit.count_ops().values())
    print("Total Basic Gate Count =", total_basic_gate_count)
    print("transpiled_circuit Circuit Depth =", transpiled_circuit.depth())
    dag_transpiled_circuit = circuit_to_dag(transpiled_circuit)
    print("Gate counts in the longest path = ", dag_transpiled_circuit.count_ops_longest_path())
    print()

    def analyze_T_structure(dag):
        T_count = 0
        T_depth = 0
        for i, layer in enumerate(dag.layers()):
            # t_qubits = [n.qargs for n in layer['graph'].op_nodes() if n.name in ['t']]
            # tp_qubits = [n.qargs for n in layer['graph'].op_nodes() if n.name in ['tdg']]
            # if t_qubits:
            #     print(f"T layer {i+1}:{len(t_qubits)} in qubits {t_qubits}")
            # if tp_qubits:
            #     print(f"T' layer {i+1}:{len(tp_qubits)} in qubits {tp_qubits}")

            layer_T = [n for n in layer['graph'].op_nodes() if n.name in ['t', 'tdg']]
            if layer_T:
                T_depth += 1
                T_count += len(layer_T)
        return T_count, T_depth

    T_count, T_depth = analyze_T_structure(dag_transpiled_circuit)
    print(f"T-count = {T_count}")
    # print(f"T-depth = {T_depth}") #The actual value will be smaller than this because this function cannot count gates that appear to be different layers but can actually be executed in parallel as a single layer.


    if DRAW_CIRCUIT:
        print("\nDrawing Quantum Circuit")
        m_bits = m
        circuit.draw('mpl', filename='lzC_{m_bits}_circuit.png')
        transpiled_circuit.draw('mpl', filename='lzC_{m_bits}_transpiled_circuit.png')
        print("\nFinished drawing quantum circuits.")
    
if QASM_SliQSim:
    # print('\nCreate circuit.qasm file...')
    # import qiskit.qasm2
    # qiskit.qasm2.dump(circuit, "circuit.qasm")
    # print('------------------------------------------------------------')
    # print('SUCCESS: "circuit.qasm" generated.')
    # print('\nNOTE: This file contains Qiskit-generated gate definitions.')
    # print('SliQSim may require these to be manually rewritten into its native gate set.')
    # print('Refer to the SliQSim GitHub page for the required syntax.')
    # print('------------------------------------------------------------')
    # print('\nFinish')
    
    
    
    
    import sys
    sys.path.insert(0, "/home/Quantum/QuantumEnv")
    import SliQSim_Runer
    from SliQSim_Runer import export_qasm3_rewrite_and_run_sliqsim
    res = export_qasm3_rewrite_and_run_sliqsim(
        circuit,                                    # Input QuantumCircuit to export and simulate
        qasm_path="circuit.qasm",                   # Output QASM filename (written in current working directory)
        sliqsim_dir="/home/Quantum/SliQSim-master", # Directory where the SliQSim binary is executed (sets subprocess cwd)
        sim_binary="./SliQSim",                     # Executable name/path used inside sliqsim_dir
        sim_type=0,                                 # SliQSim --type argument (simulation mode/type selector)
        shots=1024,                                 # SliQSim --shots argument (number of shots)
        print_info=True,                            # If True, add --print_info to SliQSim command
        echo=True,                                  # If True, print SliQSim stdout/stderr automatically
        echo_cmd=False,                             # If True, print the actual CWD and command line used to run SliQSim
        echo_on_success_only=False,                 # If True, only echo outputs when returncode == 0
        remove_gate_definitions=True                # If True, remove 'gate ... { ... }' definitions from QASM after inlining
    )