for i in range(1, 101):
	modulo = False
	str = ''
	if i % 3 == 0:
		str += 'foo'
		modulo = True
	if i % 5 == 0:
		str += 'bar'
		modulo = True

	if not modulo:
		str += f'{i}'

	print(str)
