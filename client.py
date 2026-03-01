import socket
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

cliente.connect(("127.0.0.1", 5000))

while True:
    mensaje = input("Escribe la operacion (ej: suma 2 y 3): ")

    cliente.send(mensaje.encode())

    if mensaje.strip() == "salir":
        break

    respuesta = cliente.recv(1024) 
    print("Servidor responde: ",respuesta.decode())

cliente.close()