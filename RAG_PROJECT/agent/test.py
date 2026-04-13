s1 = 'Hello\' World!'
print(s1)


def say_hello(s):
    """
    用于对字符串是否是hello进行判断
    :param string:
    :return: true of false
    """
    if s == 'hello':
        print('Hello')
        return True
    return False


def say_hello(s: str) -> bool:
    """
    用于对字符串是否是hello进行判断
    :param string:
    :return: true of false
    """
    if s == 'hello':
        print('Hello')
        return True
    return False


print(say_hello(6))


def calculate_num(i: int) -> int:
    if i == 1:
        return 1
    return i * calculate_num(i - 1)


print(calculate_num(3))


def test(a=1, lst1=[]):
    lst1.append(a)
    return lst1


print(test(10))
print(test())



fn1 = lambda a, list: list.append(a)
print(fn1(10, []))

user = [12,23,13]
print(user.sort())
print(user)
# print(user['age'])

user = [
    {'name':'zhangsan', 'age':23},
    {'name':'lisi', 'age':13},
    {'name':'wangwu', 'age':89}
]
user.sort(key = lambda item: item['name'])
print(user)

v = lambda z=100,*args:z+sum(args)

# map函数
print(list(map(lambda n: n ** 2, [1, 2, 3, 4, 5, 6])))

# reduce函数
from functools import reduce

print(reduce(lambda x,y: x ** y, [ 2, 3, 4, 5, 6]))