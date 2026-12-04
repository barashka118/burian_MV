nucleotide1 = input().upper()
nucleotide2 = input().upper()

purine = 'AG'
pyrimidine = 'CT'

ispurine = (nucleotide1 in purine) and (nucleotide2 in purine)
ispyrimidine = (nucleotide1 in pyrimidine) and (nucleotide2 in pyrimidine)

print((ispurine or ispyrimidine) and (nucleotide1 != nucleotide2))