from datetime import datetime, timedelta

# Avisamos si hay 3 fallos o más en 1 minuto.
LIMITE = 3
TIEMPO = timedelta(minutes=1)


def buscar_ataques(lineas):
    """Devuelve las direcciones que llegan al límite de fallos."""

    # Las horas de los últimos fallos de cada dirección.
    fallos = {}
    sospechosas = []

    # PASO 1: mirar las líneas una a una.
    for linea in lineas:

        # split() corta la línea en trozos por los espacios:
        # 0 = fecha, 1 = hora, 2 = resultado, 3 = usuario, 4 = dirección
        trozos = linea.split()

        # Las líneas vacías se saltan sin decir nada.
        if len(trozos) == 0:
            continue

        # Si la línea está mal escrita, avisamos y pasamos a la siguiente.
        try:
            momento = datetime.fromisoformat(trozos[0] + " " + trozos[1])
            resultado = trozos[2]
            direccion = trozos[4]
        except (IndexError, ValueError):
            print("Línea que no entiendo:", linea.strip())
            continue

        # PASO 2: quedarnos solo con los fallos.
        if resultado != "FAIL":
            continue

        # PASO 3: quedarnos con los fallos del último minuto y apuntar este.
        recientes = []
        for hora in fallos.get(direccion, []):
            if momento - hora <= TIEMPO:
                recientes.append(hora)
        recientes.append(momento)
        fallos[direccion] = recientes

        # PASO 4: si llega al límite, apuntarla una sola vez.
        if len(recientes) >= LIMITE and direccion not in sospechosas:
            sospechosas.append(direccion)

    return sospechosas


def main():
    try:
        with open("accesos.txt", encoding="utf-8") as archivo:
            sospechosas = buscar_ataques(archivo)
    except FileNotFoundError:
        print("No encuentro accesos.txt en esta carpeta.")
        return

    for direccion in sospechosas:
        print("AVISO:", direccion, "ha llegado a", LIMITE, "fallos en 1 minuto")

    if len(sospechosas) == 0:
        print("No he visto nada sospechoso.")


if __name__ == "__main__":
    main()
