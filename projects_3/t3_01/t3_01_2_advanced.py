sample1 = input()
sample2 = input()

sample1 = sample1[0].lower() + str(int(sample1[1:]))
sample2 = sample2[0].lower() + str(int(sample2[1:]))
print(sample1 == sample2)