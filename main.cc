#include <iostream>
#include <fstream>
#include "reader.h"
using namespace std;

int main(int argc, char *argv[]) {
	if (argc != 3) {
		printf("%s <matrix market format file path> <output csr file path>\n", argv[0]);
		exit(1);
	}

	uint32_t A_size, IA_size, JA_size;
	uint32_t *A;
	uint16_t *IA, *JA;

	reader_buffer(argv[1], &A, &IA, &JA, &A_size, &IA_size, &JA_size);

	ofstream outFile(argv[2]);
	if (!outFile.is_open()) {
        cerr << "Error opening file!" << std::endl;
        return 1;
    }

	outFile << IA_size-1 << endl;
	outFile << A[0];
	for (size_t i = 1; i < A_size; i++) {
		outFile << "," << A[i];
	}
	outFile << endl;
	outFile << IA[0];
	for (size_t i = 1; i < IA_size; i++) {
		outFile << "," << IA[i];
	}
	outFile << endl;
	outFile << JA[0];
	for (size_t i = 1; i < JA_size; i++) {
		outFile << "," << JA[i];
	}
	outFile << endl;

	delete[] A;
    delete[] IA;
    delete[] JA;	
	return 0;
}
