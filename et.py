equipos={'ME001':['Ecografo Digital','imagenologia','Siemens','avanzado',True,'Medtech'], 
         'ME002':['Momitor ecg','cardiologia','philips','intermedio',False,'cardiosup'],
         'ME003':['ventilador uci','neumologia','drager','avanzado',True,'clinicpro'],
         'ME004':['tensiometro digital','medicina_general','omron','basico',False,'medbasic'],
         'MEE005':['lampara quirurgica','cirugia','trumpf','avanzado',True,'surgequip'],
         'ME006':['oximetro portatil','medicina_general','masimo','basico',False,'medbasic']}


mantenimiento={'ME001':[250000,3],
               'ME002':[120000,0],
               'ME003':[380000,2],
               'ME004':[45000,8],
               'ME005':[290000,1],
               'ME006':[35000,10]}


def buscar_nombre(equipos):
    nombre=input("ingrese el nombre del equipo medico")
    if nombre > 0 and equipos > 0:
        print("error no debe contener solo espacios en blanco ni estar vacio")
    else:
        print("el nombre ha sido ingresado")
    
def buscar_area(equipos):
    area=input("ingrese el area medica a la que pertence el equipo")
    if area > 0 and equipos > 0:
        print("error no debe contener solo espacios en blanco ni estar vacio")
    else:
        print("area encontrada ")


def marca(mantenimiento):
    marca=input("ingrese la marca del fabricante")
    if marca > 0 and mantenimiento >0:
        print("error no debe contener solo espacios en blanco ni estar vacio")
    else:
        print("marca encontrada ")

def clasificacion(equipos ):
    clasificacion=input("ingrese el nivel de complejidad( avanzado o intermedio o basico )")
    if clasificacion > 0 and equipos > 0 :
        print("debe ser exactamente basico , intermedio o avanzado ")
    else:
        print("ingresado con exito")

    
def requiere_calibracion(equipos ):
    requiere_calibracion=input("indique si el equipo requiere calibracion periodica ")
    if requiere_calibracion > 0 and equipos > 0 :
        print("respondan con s/n ")
    else:
        print("respuesta ingresada")

    
def proveedor(equipos):
    proveedor=input(" ingrese el nombre de la empresa")
    if proveedor > 0 and equipos >0 :
        print("error no debe contener solo espacios en blanco ni estar vacio")
    else:
        print("ingresada exitosa")

def costo_revision(mantenimiento):
    costo_revision=int(input("ingrese un valor "))
    if costo_revision >  0 :
        print("ingrese un entero mayor que cero")
    else:
        print("respuesta exitosa")

def unidades_disponibles(equipos):
    unidades_disponibles=int(input("ingrese unidades disponibles"))
    if unidades_disponibles >=0 and equipos >=0:
        print("debe ser un numero entero o igua a cero ")
    else:
        print("mensaje recibido")


def leer_opcion():
    while True:
        try:
             print("============menu principal==========")
             print("1.unidades por area")
             print("2.busuqeda de equipos por rango de precio")
             print("3.actualizar precio de equipos ")
             print("4.agregar equipo")
             print("5.eliminar equipo")
             print("6.salir" )
        
             opcion=int(input("selecione una opcion"))
             if opcion != 6:
                 print("opcion invalida")
        except ValueError:
            print("opcion invalida ")


        if opcion ==1:
            unidades_area=input("ingrese el nombre de un area medica ")
            unidades_area = equipos()
            manteni=mantenimiento()
        if unidades_area > 0 and manteni > 0:
            contador=+1
            if contador > 1 :
                print(" el total del precio de mantenimiento es:",manteni , contador)
            else:
                print("error dato invalido ")
                    
            
def busqueda_precio(equipos,mantenimiento,p_min,p_max):
                 
       try:
          p_min=int(input("ingrese un precio minimo"))
          p_max=int(input("ingrese el precio maximo"))
    
          if p_min < p_max:
            print("el precio minimo es mayor que el maximo")
          if p_max >- p_min:
            print("el precio minimo debe ser mayor o igual al cero y menor o igual al precio maximo")
       except ValueError:
            print("debe ingresar valores enteros ")


        
def buscar_codigo(diccionario,codigo):
    codigo=input("ingrese el codigo de equipo ")
    print("desea actualizar otro precio (s/n)")
    if codigo > 0 :
        print("codigo invalido")
    else:
        print("codigo correcto")

def actualizar_precio(mantenimiento,codigo,nuevo_precio):
    nuevo_precio=buscar_codigo()
    if nuevo_precio:
        actualizar_precio 
        return True
    return False


def tabla(codigo,area,nombre,clasificacion,requiere_calibracion,proveeedor,costo_revision,unidades_disponibles):
    print("codigo es:" ,
    "area es:", 
    "nombre es:",
    "clasificacion es:",
    "requiere_calibracion es:",
    "costo_revision es:",
    "unidades_disponibles es:")

    return True
    


def eliminar_equipo():
    codigo=buscar_codigo()
    if codigo > 0:
     print("equipo eliminada")
    else:

     return True
    return False



 
 

if leer_opcion==6:
    print("programa finalizado ")
































































    




           


        
        

        





print(leer_opcion())