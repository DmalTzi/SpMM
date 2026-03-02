#!./.venv/bin/python3
import graphblas as gb
import subprocess
import scipy.sparse as sp
import sys
import os

if len(sys.argv) != 3:
    print(f"Usage: python3 {sys.argv[1]} <mmio file> <.npz>")
    sys.exit(1)

src = sys.argv[1]
dest = sys.argv[2]

if not os.path.exists(src):
    print(f"{src} file not found")
    sys.exit(1)

if not os.path.exists("./SpMM"):
    print(f"./SpMM not found")
    print("Run: make")
    sys.exit(1)

subprocess.run(["./SpMM", src, "temp.csr"])

delmeter = ","

A = ""
IA = ""
JA = ""
src = "temp.csr"

file = open(src, 'r')
size = int(file.readline());


A = [int(i) for i in file.readline().split(delmeter) if i]
IA = [int(i) for i in file.readline().split(delmeter) if i]
JA = [int(i) for i in file.readline().split(delmeter) if i]
file.close();

m_scipy = sp.csr_matrix((A, JA, IA), shape=(size, size))

output_file = dest if dest.endswith('.npz') else dest + ".npz"
sp.save_npz(output_file, m_scipy)
os.remove("temp.csr")
print(f"Successfully saved to {output_file}")
