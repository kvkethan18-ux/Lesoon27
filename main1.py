input('XOR swap. exchange 2 values withput the third variable. press enter')
print('  before: a=5  b=9')
a, b = 5, 9
a ^=b; b^=a; a ^=b
print('  after: a =a and b= b')

n = int(input(' enter a number try(3 or 7)'))
guess = input(' XOR swap of' + str(n) + 'and 8 what does n become')
a, b = n, 8
a ^=b; b^=a; a ^=b
print('     n became:', a, '    your guess', guess)