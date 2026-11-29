v_num = 0
print('   1  2  3  4  5  6  7  8  9  10 ')
print('--------------------------------')
for y in range(10):
    v_num += 1
    print (f'{v_num:2}', end=" ")
    for x in range(10):
        print(' . ',end="")
    print()
print('=================================')
