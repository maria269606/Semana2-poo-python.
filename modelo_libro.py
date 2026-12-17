class Libro:
    """Representa un libro y permite registrar su lectura."""

    def __init__(self, titulo: str, autor: str, total_paginas: int):
        self.titulo = titulo
        self.autor = autor
        self.total_paginas = total_paginas
        self.paginas_leidas = 0

    def leer_paginas(self, cantidad: int) -> None:
        """Suma páginas leídas sin superar el total de páginas del libro."""
        if cantidad <= 0:
            print("Ingresa una cantidad de páginas mayor que cero.")
            return

        nueva_lectura = self.paginas_leidas + cantidad
        if nueva_lectura >= self.total_paginas:
            self.paginas_leidas = self.total_paginas
            print(f"¡Terminaste '{self.titulo}'!")
        else:
            self.paginas_leidas = nueva_lectura
            print(f"Leíste {cantidad} páginas de '{self.titulo}'.")

    def mostrar_resumen(self) -> None:
        """Muestra la información y el avance actual del libro."""
        print(
            f"Título: {self.titulo} | Autor: {self.autor} | "
            f"Progreso: {self.paginas_leidas}/{self.total_paginas} páginas"
        )


def main() -> None:
    # Creación de al menos dos objetos diferentes a partir de la clase Libro
    libro_1 = Libro("Cien años de soledad", "Gabriel García Márquez", 471)
    libro_2 = Libro("Clean Code", "Robert C. Martin", 464)

    # Uso de los métodos en ambos objetos
    libro_1.mostrar_resumen()
    libro_1.leer_paginas(120)
    libro_1.mostrar_resumen()

    print("-" * 50)

    libro_2.mostrar_resumen()
    libro_2.leer_paginas(500)
    libro_2.mostrar_resumen()


if __name__ == "__main__":
    main()
