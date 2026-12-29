# Calculator by Swaleheen Zohra
def calculate(a, b, op):
    if op == '+': return a + b
    if op == '-': return a - b
    if op == '*': return a * b
    if op == '/': return a / b if b != 0 else 'Cannot divide by zero'
    return 'Invalid operator'

if __name__ == '__main__':
    a = float(input('First number: '))
    op = input('Operator (+ - * /): ')
    b = float(input('Second number: '))
    print('Result:', calculate(a, b, op))
