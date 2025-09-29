oper = input('Введите операцию из предложенных(+, -, *, /, //, %, **, ==, !=, >, <, >=, <=, and, or, not, in, not in, is, is not):')

if oper == '+':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 + num2)

elif oper == '-':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 - num2)

elif oper == '*':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 * num2)

elif oper == '/':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            if num2 == 0:
                print('Повторите попытку и введите число')
            else:
                print(num1 / num2)

elif oper == '//':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            if num2 == 0:
                print('Повторите попытку и введите число')
            else:
                print(num1 // num2)

elif oper == '%':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            if num2 == 0:
                print('Повторите попытку и введите число')
            else:
                print(num1 % num2)

elif oper == '**':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 ** num2)

elif oper == '==':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 == num2)

elif oper == '!=':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 != num2)

elif oper == '>':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 > num2)

elif oper == '<':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 < num2)

elif oper == '>=':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 >= num2)

elif oper == '<=':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 <= num2)

elif oper == 'and':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 and num2)

elif oper == 'or':
    num1 = input('Введите первое число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе число:')
        try:
            num2 = float(num2)
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 or num2)

elif oper == 'not':
    num1 = input('Введите число:')
    try:
        num1 = float(num1)
    except:
        print('Повторите попытку и введите число')
    else:
        print(not num1)

elif oper == 'in':
    find = input('Введите искомый элемент: ')
    where = input('Введите строку для поиска: ')
    print(find in where)

elif oper == 'not in':
    find = input('Введите искомый элемент: ')
    where = input('Введите строку для поиска: ')
    print(find not in where)

elif oper == 'is':
    num1 = input('Введите первое целое число: ')
    try:
        num1 = int(float(num1))
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе целое число: ')
        try:
            num2 = int(float(num2))
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 is num2)

elif oper == 'is not':
    num1 = input('Введите первое целое число: ')
    try:
        num1 = int(float(num1))
    except:
        print('Повторите попытку и введите число')
    else:
        num2 = input('Введите второе целое число: ')
        try:
            num2 = int(float(num2))
        except:
            print('Повторите попытку и введите число')
        else:
            print(num1 is not num2)

else:
    print('Оператора нет в предложенных')