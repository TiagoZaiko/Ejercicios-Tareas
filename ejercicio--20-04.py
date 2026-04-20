print("----LABORATORIO DE COMPUTACIÓN----")
nombre=input("Ingrese su nombre\n")
nombre.upper()
curso=int(input("Indique el año que esta cursando\n"))
if curso>=2:
    arancel=input("indique si tiene el arancel pagado (si/no)\n")
    arancel.lower()
   
    if arancel=="si":
        suspension=input("¿Usted se encuentra suspendido?(si/no)\n")
        suspension.lower()
        
        if suspension=="si":
             print(f"---Acceso permitido, bienvenido {nombre}---")
        
        else:
            print(f"---Acceso denegado por suspensión activa, lo sentimos {nombre}---")    
    
    else:
        print(f"---Acceso denegado por arancel no pago, lo sentimos {nombre}---")    

else:
     print(f"---Acceso denegado por su año cursado, lo sentimos {nombre}---")
