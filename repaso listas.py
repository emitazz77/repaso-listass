#las listas son colleciones de elemtos 'texto'
#en comillas numeros y bool sin ''

#[:1] ultimo valor

#se ordenan de adelante hacia atras por INDICE
# [a, b, c]  
# [0, 1, 2] 3 indices
#  3 elementos (ojo)

b= ['blah']*3
print(b)
#['blah', 'blah', 'blah']

#importante las " "

b= [1,2,3]*3
print(b)
#[1, 3, 5, 1, 3, 5, 1, 3, 5]

print(b[-5]) #/3 la posicion 5 adelante p atras

#mejor opc para recorrrerlo es un for


for items in b:
    print(items)
    
for (index,item) in enumerate(b):
    print(f'El item de la posicion {index} es {item}')
    
    
    
        



