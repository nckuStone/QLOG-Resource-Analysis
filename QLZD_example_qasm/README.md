## How to Customize Input Values

The QLZOC example circuits default to an initial input of **0** (32-bit). All qubits ($q[0] \dots q[31]$) start in the $|0\rangle$ state.

To change the input value, apply an `x` gate (X-gate) to the corresponding qubit index at the start of the QASM file.

### Example
To initialize the circuit with the value **3** (Decimal), which is **11** (Binary), insert the following lines at the beginning of the code:

```qasm
OPENQASM 2.0;
include "qelib1.inc";

qreg q[32];
creg c[32];

// --- Custom Input Initialization Start ---
x q[0];
x q[1];
// --- Custom Input Initialization End ---

// ... Proceed with QLZOC algorithm ...
