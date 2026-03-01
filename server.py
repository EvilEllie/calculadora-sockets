import socket
import threading


def manejar_cliente(cliente,direccion):
    
    print(f"Conectado a: {direccion}")

    while True:
        mensaje = cliente.recv(1024)

        if not mensaje or mensaje.decode().strip() == "salir":
            print(f"Se cerro la conexion con: ", direccion)
            break

        mensajecliente = mensaje.decode().strip()
        
        print(f"[{direccion}] dice: {mensajecliente}")

        try:
            partes = mensajecliente.split()

            operacion = partes[0]
            num1 = float(partes[1])
            num2 = float(partes[3])

            if operacion == "suma":
                resultado = num1 + num2

            elif operacion == "resta":
                resultado = num1 - num2

            elif operacion == "multiplicacion":
                resultado = num1 * num2

            elif operacion == "division":
                if num2 == 0:
                    cliente.send("ERROR: Division entre cero no permitida".encode())
                    continue
                resultado = num1 / num2

            else:
                cliente.send("ERROR: Operacion no valida".encode())
                continue

            cliente.send(str(resultado).encode())

        except:
            cliente.send("ERROR: Formato incorrecto. Use: operacion num1 y num2".encode())

    cliente.close()


servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(("127.0.0.1", 5000))
servidor.listen()

print("Servidor escuchando...")

while True:
    cliente, direccion = servidor.accept()
    hilo = threading.Thread(target=manejar_cliente, args=(cliente,direccion))
    hilo.start()