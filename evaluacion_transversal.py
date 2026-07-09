#diccionarios
planes = {
    "F001": ["Plan Básico", "mensual", 1, False, False, "libre"],
    "F002": ["Plan Full", "mensual", 1, True, True, "Libre"],
    "F003": ["Plan estudiante", "trimestral", 3, False, True, "tarde"],
    "F004": ["Plan senior", "trimestral", 3, True, False, "mañana"],
    "F005": ["Plan pro", "anual", 12, True, True, "libre"],
    "F006": ["Plan nocturno", "mensual", 1, False, True, "noche"]
};
inscripciones= {
    "F001": [14990, 30],
    "F002" : [22990, 10],
    "F003" :[39990, 0],
    "F004": [35990, 6],
    "F005": [159990, 2],
    "F006": [18990, 15]
};

#crear funciones

def menu():
    print ("==========  MENÚ PRINCIPAL ==========");
    print ("1. Cupos por plan");
    print ("2. Búsqueda de planes por rango de precio");
    print ("3. Actualizar precio del plan");
    print ("4. Agregar plan");
    print ("5. Eliminar plan");
    print ("6. Salir");
    print ("======================================");

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una de las opciones del menú: "));
            if 1 <= opcion <= 6:
                return opcion;
            else:
                raise ValueError;
        except ValueError:
            print ("Ingrese solo el rango numero del menú (1 - 6)");

#funciones para la opcion 1

def cupos_tipo(tipo,planes,inscripciones):
    cantidad = 0
    for tipo in planes:
        if planes["tipo"][1].lower() == tipo.lower():
            if tipo in inscripciones:
                cantidad += inscripciones[tipo][1];
    print (f"La cantidad de cupos es de: {cantidad}");


#funciones para opcion 2 

def busqueda_precio(planes, inscripciones, p_min, p_max):
    lista = [];
    for tipo in inscripciones:
        precio = inscripciones[tipo][0];
        cantidad = inscripciones[tipo][1];
        if p_min <= precio <= p_max and cantidad > 0:
            NombrePlan = planes[tipo][0];
            lista.append(f"{NombrePlan} -- {tipo}");

    if len(lista) == 0:
        print ("No hay planes en ese rango de precio");
    else:
        lista.sort();

#funcion para la opcion 3
def buscar_codigo(codigo, inscripciones):
    for clave in inscripciones.keys():
        if clave.lower() == codigo.lower():
            return True;
        else:
            return False
def actualizar_precio(codigo, nuevo_precio, inscripciones):
    if buscar_codigo(codigo, inscripciones):
        inscripciones[0] = nuevo_precio;
        return True;
    else:
        return False;





# funcion para la opcion 4
def verificar_codigo(codigo):
    if codigo.strip() != "":
        if codigo in planes:
            return False;
        else:
            return True;
    else:
        return False

def verificar_nombre(nombre):
    if nombre.strip() != "":
        return True;
    else:
        return False;

def verificar_tipo(tipo):
    if tipo.lower() in ["mensual", "trimestral", "anual"]: #preguntarle al profe si se puede hacer de esa forma
        return True;
    else:
        return False;

def verificar_duracion(duracion):
    if duracion > 0:
        return True;
    else:
        return False;

def verificar_acceso(acceso_piscina):
    if acceso_piscina.lower() == "s":
        return True
    else:
        return False
    
def verificar_clases(incluye_clases):
    if incluye_clases.lower() == "s":
        return True
    else:
        return False

def verificar_horario(horario):
    if horario.strip() != "":
        return True;
    else:
        return False;

def verificar_precio(precio):
    if precio > 0:
        return True;
    else:
        return False;

def verificar_cupos(cupos):
    if cupos >= 0:
        return True;
    else:
        return False;

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
    if codigo in planes:
        return False
    else:
        planes[codigo] = [nombre, tipo, duracion, acceso_piscina, incluye_clases, horario];
        inscripciones[codigo] = [precio, cupos];
        return True

#funcion para la opcion 5

def eliminar_plan(codigo, inscripciones, planes):
    if buscar_codigo(codigo, inscripciones):
        planes.pop(codigo);
        return True;
    else:
        return False;


#crear ciclo principal
while True:
    menu()
    opcion = leer_opcion();

    if opcion == 1:
        print ("Bienvenido el portal de cupos");
        tipo = input("Ingrese el tipo de plan que desea buscar cupo: ");

        if verificar_tipo(tipo):
            cupos_tipo(tipo,planes,inscripciones);
        else:
            print ("Los tipos de planes son: Mensual / Trimestral / Anual");
    elif opcion == 2:
        print ("Bienvenido al portal de busqueda de planes segun el precio");
        while True:
            try:
                p_min = int(input("Ingrese el precio minimo: "));
                if p_min > 0:
                    break;
                else:
                    raise ValueError;
            except ValueError:
                print ("Debe ingresar valores enteros");
        while True:
            try:
                p_max = int(input("Ingrese el precio maximo: "));
                if p_max > 0:
                    if p_min <= p_max:
                        break
                    else:
                        raise ValueError;
                else:
                    raise ValueError;
            except ValueError:
                print ("Debe ingresar valores enteros");
        
        busqueda_precio(planes, inscripciones, p_min, p_max)
        
    elif opcion == 3:
        print ("Bienvenido al portal de actualizar precio");
        while True:
            codigo = input("Ingrese el codigo del plan: ");
            while True:
                try:
                    nuevo_precio = int(input("Ingrese el precio nuevo: "));
                    if nuevo_precio > 0:
                        break
                    else:
                        raise ValueError;
                except ValueError:
                    print ("Ingrese solamente numeros positivos");
            if actualizar_precio(codigo, nuevo_precio, inscripciones):
                print ("precio actualizado");
            else:
                print ("El codigo no existe");

    elif opcion == 4:
        print ("Bienvenido al portal de agregar plan");
        
        codigo = input("Ingrese el código del plan: ");
        if not verificar_codigo(codigo):
            print ("No puede ingresar un codigo que ya este en el diccionario, ni contener espacios en blanco");
            continue;
            
        
        nombre = input("Ingrese el nombre del plan: ");
        if not verificar_nombre(nombre):
            print ("No puede contener espacios en blanco");
            continue
            
        tipo = input("Ingrese el tipo de plan Mensual / Trimestral / Anual: ");
        if not verificar_tipo(tipo):
            print ("Escribir una de las tres opciones");
            continue
        

        try:
            duracion =int(input("Ingrese la duracion (meses): "));
            if not verificar_duracion(duracion):
                raise ValueError
        except ValueError:
            print ("Debe ingresar solo números mayores a 0");
            continue
    

        acceso_piscina = input("¿Incluye acceso a la piscina? s/n: ");
        if not verificar_acceso(acceso_piscina):
            print ("Debe ingresar solamente s/n");
            continue
    
        
        incluye_clases = input("¿Incluye acceso a las clases? s/n: ");
        if not verificar_clases(incluye_clases):
            print ("Debe ingresar solamente s/n");
            continue
    
        
        horario = input("Ingrese horario: ");
        if not verificar_horario(horario):
            print ("No puede incluir espacios vacios");
            continue

        
        try:
            precio = int(input("Ingrese el precio: "));
            if not verificar_precio(precio):
                raise ValueError;
        except:
            print ("Debe ingresar numeros enteros mayores a 0");
    
        
        try:
            cupos = int(input("Ingrese los cupos: "));
            if not verificar_cupos(cupos):
                raise ValueError;
        except:
            print ("Debe ingresar numeros enteros mayores a 0");
    
        if agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
            print("Plan agregado");
        else:
            print ("El codigo ya existe");
    elif opcion == 5:
        print ("Bienvenido el portal para eliminar plan");
        codigo = input("Ingrese el codigo que desee eliminar: ");
        if eliminar_plan(codigo, inscripciones, planes):
            print ("Plan eliminado");
        else:
            print ("El codigo no existe");

    elif opcion == 6:
        print ("Programa finalizado");
        break;
