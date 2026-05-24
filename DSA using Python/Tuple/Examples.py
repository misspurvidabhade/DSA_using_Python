'''Content
Example on Tuple
What would be output of the given code?
'''

# init_tuple = ()
# print(init_tuple.__len__()) #length is zero
# #a.none, b.1, c.0, d.Exception

# init_tuple_a = 'a','b'
# init_tuple_b = ('a','b')
# print(init_tuple_a==init_tuple_b)
# #a.0, b.1 (correct), c.False, d.True

# init_tuple_a = '1','2'
# init_tuple_b = ('3','4')
# print(init_tuple_a + init_tuple_b)
# #a.(1,2,3,4), b.('1','2','3','4') (correct), c.['1','2','3','4'], d.None

# l = [1,2,3]
# init_tuple = ('Python',) * (l.__len__() - l[::-1][0])
# print(init_tuple)
# #a.() (correct), b.('Python'), c.('Python','Python'), d.Runtine exception

# init_tuple = ('Python',) * 3
# print(type(init_tuple))
# #a.<class 'tuple'> (correct), b.<class 'str'>, c.<class 'list'>, d.<class 'function'>

# init_tuple = ((1,2),)*7
# print(init_tuple)
# print(len(init_tuple[3:8]))
# #a. exception, b.5, c.4, d.None