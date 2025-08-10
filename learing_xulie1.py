
# # #列表推导和列表生成器

# # symbols = '$&*^&*()'
# # codes = [ord(symbol) for symbol in symbols]

# # print(codes)


# # import timeit

# # TIMES = 10000

# # SETUP = """
# # symbols = '$¢£¥€¤'
# # def non_ascii(c):
# #     return c > 127
# # """

# # def clock(label, cmd):
# #     res = timeit.repeat(cmd, setup=SETUP, number=TIMES)
# #     print(label, *('{:.3f}'.format(x) for x in res))

# # clock('listcomp        :', '[ord(s) for s in symbols if ord(s) > 127]')
# # clock('listcomp + func :', '[ord(s) for s in symbols if non_ascii(ord(s))]')
# # clock('filter + lambda :', 'list(filter(lambda c: c > 127, map(ord, symbols)))')
# # clock('filter + func   :', 'list(filter(non_ascii, map(ord, symbols)))')




# colors = ['black', 'white']
# sizes = ['S', 'M', 'L']


# for tshirt in (f"{c} {s}" for c in colors for s in sizes):
#     print(tshirt)
# # tshirts = [(color, size) for color in colors for size in sizes]

# # print(tshirts)



# #生成器表达式

# #生成器表达式是列表推导的生成器版本，它使用圆括号而不是方括号

# #生成器表达式不会一次性生成所有的元素，而是使用惰性计算，每次只生成一个元素

# #生成器表达式可以与生成器函数结合使用，生成器函数可以生成一个生成器对象

# #生成器表达式可以与生成器函数结合使用，生成器函数可以生成一个生成器对象


# symbols = '$¢£¥€¤'

# import array

# # array('I', (ord(symbol) for symbol in symbols))

# print(array.array('I', (ord(symbol) for symbol in symbols)))






metro_areas = [
    ('Tokyo', 'JP', 36.933, (35.689722, 139.691667)),
    ('Delhi NCR', 'IN', 21.935, (28.613889, 77.208889)),
    ('Mexico City', 'MX', 20.142, (19.432607, -99.133209)),
    ('New York-Newark', 'US', 20.104, (40.808611, -74.020386)),
    ('Sao Paulo', 'BR', 19.649, (-23.547778, -46.635833)),
]

print('{:15} | {:^9} | {:^9}'.format('', 'lat.', 'long.'))
fmt = '{:15} | {:^9.4f} | {:^9.4f}'
for name, cc, pop, (latitude, longitude) in metro_areas:
    if longitude <= 0:
        print(fmt.format(name, latitude, longitude))        



#具名元组

from collections import namedtuple

# 创建一个名为 'Point' 的新类型，有两个字段：x 和 y
Point = namedtuple('Point', ['x', 'y'])

# 创建 Point 实例
p = Point(1, 2)
print(p.x, p.y)  # 输出: 1 2
print(p)         # 输出: Point(x=1, y=2)

p = Point(3, 4)
print(p._fields)         # ('x', 'y')
print(Point._make([5, 6]))  # Point(x=5, y=6)
print(p._asdict())       # OrderedDict([('x', 3), ('y', 4)])

#输入分割线
print('-'*100)



#我自己练习一下，不要看答案

#创建一个名为 'City' 的新类型，有三个字段：name, country, population

from collections import namedtuple

City = namedtuple('City', "name country population coordinates")


tokei = City('toke','australia',1032,(23,232323))

print(tokei.name )

print(tokei[2])





print(tokei._fields)





LatLong = namedtuple('LatLong', 'lat long')


information = ('beijing','china',1223231,LatLong(1231321,321313))
beijing = City._make(information)

print(f"{beijing.name}------------{beijing.country}------------{beijing.coordinates.lat}------------{beijing.coordinates.long}------------")


print(beijing._asdict(),beijing.coordinates._asdict())



line_items = invoice.split('\n')[2:]
for item in line_items:
    print(item[UNIT_PRICE],item[DESCRIPTION])


board = [['_' * 3 for i in range(3)]]