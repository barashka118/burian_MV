seq = input()
subseq = input()

beginning = seq.find(subseq) + len(subseq)
last = seq.rfind(subseq)

print(seq[beginning:last])