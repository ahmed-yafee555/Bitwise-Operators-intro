a = 15
b = 25


print(f"AND(&) returns 1 only if all the operands are 1 else 0")
and_operation = a & b
print(and_operation)


print(f"OR(|) returns 1 only anypne of the operands is 1 else 0")
or_operation = a | b
print(or_operation)


print(f"NOT(~) flips the bit; 1->0 and 0->1")
not_operation = ~b
print(not_operation)

print(f"XOR(^) returns 1 if operands are different else 0 ")
xor_operation = a ^ b
print(xor_operation)


print(f"Left Shift(<<): It doubles the integer. And it adds a bit with binary")
left_shift_operation = b << 1
print(left_shift_operation)


print(f"Right Shift(>>): It halves the integer. And it removes the last bit from binary")
right_shift_operation = b >> 1
print(right_shift_operation)