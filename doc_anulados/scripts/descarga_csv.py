import csv, os

def guardar_como_csv(
    datos,
    prefijo_nombre,
    carpeta_destino="documentos",
    delimiter='\t',
    encoding='utf-8',
    quoting=csv.QUOTE_NONE,
    escapechar='\\'
):
    if not datos:
        print("No se encontraron datos para guardar.")
        return

    os.makedirs(carpeta_destino, exist_ok=True)

    filename = os.path.join(carpeta_destino, f"{prefijo_nombre}.csv")
    #timestamp = time.strftime('%Y%m%d_%H%M')
    # filename = f"{prefijo_nombre}.csv"

    with open(filename, 'w', newline='', encoding=encoding) as f:
        if not datos:  # doble chequeo por seguridad
            return
        fieldnames = datos[0].keys()
        writer = csv.DictWriter(
            f,
            fieldnames=fieldnames,
            delimiter=delimiter,
            quoting=quoting,
            escapechar=escapechar
        )
        writer.writeheader()
        writer.writerows(datos)
        print(f"✅ Archivo guardado: {filename} ({len(datos)} filas)")