import datetime
from abc import ABC, abstractmethod

# ==============================
# UTILIDADES DE FORMATO
# ==============================
def separador():
    print("=" * 60)

def sub_separador():
    print("-" * 60)

# ==============================
# EXCEPCIONES PERSONALIZADAS
# ==============================
class SoftwareFJError(Exception):
    pass

class ReservaInvalidaError(SoftwareFJError):
    pass

# ==============================
# REGISTRO DE LOGS
# ==============================
def registrar_log(mensaje):
    try:
        with open("registro_eventos.log", "a", encoding="utf-8") as archivo:
            fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            archivo.write(f"[{fecha}] {mensaje}\n")
    except Exception as e:
        print(f"Error al escribir log: {e}")

# ==============================
# CLASE ABSTRACTA BASE
# ==============================
class EntidadSistema(ABC):

    @abstractmethod
    def obtener_identificacion(self):
        pass

# ==============================
# CLASE CLIENTE
# ==============================
class Cliente(EntidadSistema):

    def __init__(self, nombre, cedula):

        if not nombre or not cedula:
            raise ReservaInvalidaError(
                "Nombre o cédula del cliente faltantes"
            )

        self.__nombre = nombre
        self.__cedula = cedula

    def obtener_identificacion(self):
        return f"{self.__nombre} (ID: {self.__cedula})"

    @property
    def nombre(self):
        return self.__nombre

# ==============================
# CLASE ABSTRACTA SERVICIO
# ==============================
class Servicio(ABC):

    def __init__(self, nombre_servicio, precio_base):

        if precio_base <= 0:
            raise ValueError(
                "El precio base debe ser positivo"
            )

        self.nombre_servicio = nombre_servicio
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, cantidad, **kwargs):
        pass

# ==============================
# SERVICIO RESERVA SALA
# ==============================
class ReservaSala(Servicio):

    def calcular_costo(self, horas, limpieza=False):

        if horas <= 0:
            raise ValueError(
                "Las horas deben ser positivas"
            )

        total = self.precio_base * horas

        if limpieza:
            total += 15

        return total

# ==============================
# SERVICIO ALQUILER EQUIPOS
# ==============================
class AlquilerEquipos(Servicio):

    def calcular_costo(self, dias, descuento=0):

        if dias <= 0:
            raise ValueError(
                "Los días deben ser positivos"
            )

        if dias > 5:
            descuento = 0.10

        total = self.precio_base * dias

        return total * (1 - descuento)

# ==============================
# SERVICIO ASESORÍA
# ==============================
class AsesoriaEspecializada(Servicio):

    def calcular_costo(self, sesiones, es_festivo=False):

        if sesiones <= 0:
            raise ValueError(
                "Las sesiones deben ser positivas"
            )

        impuesto = 1.19 if es_festivo else 1.0

        return (self.precio_base * sesiones) * impuesto

# ==============================
# CLASE RESERVA
# ==============================
class Reserva:

    def __init__(self, cliente, servicio, duracion):

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "INICIADA"

    def confirmar(self):
        self.estado = "CONFIRMADA"

    def cancelar(self):
        self.estado = "CANCELADA"

    def procesar(self, **opciones):

        separador()
        print("PROCESANDO RESERVA")
        sub_separador()

        try:

            print(f"Cliente   : {self.cliente.obtener_identificacion()}")
            print(f"Servicio  : {self.servicio.nombre_servicio}")
            print(f"Duración  : {self.duracion}")

            if not isinstance(self.duracion, (int, float)):
                raise TypeError(
                    "La duración debe ser numérica"
                )

            if self.duracion <= 0:
                raise ValueError(
                    "La duración debe ser positiva"
                )

            costo = self.servicio.calcular_costo(
                self.duracion,
                **opciones
            )

        except (ValueError, TypeError) as e:

            self.estado = "FALLIDA"

            print("\n[ERROR CONTROLADO]")
            print(f"Motivo: {e}")

            registrar_log(
                f"ERROR CONTROLADO: {e}"
            )

        except Exception as e:

            self.estado = "ERROR CRÍTICO"

            print("\n[ERROR CRÍTICO]")
            print(f"Detalle: {e}")

            registrar_log(
                f"ERROR CRÍTICO: {e}"
            )

        else:

            self.confirmar()

            print("\n[RESERVA EXITOSA]")
            print(f"Costo total: ${costo:.2f}")

            registrar_log(
                f"RESERVA EXITOSA: "
                f"{self.cliente.nombre} - ${costo:.2f}"
            )

        finally:

            print(f"\nEstado final: {self.estado}")

            separador()

# ==============================
# SIMULACIÓN PRINCIPAL
# ==============================

# En esta sección se realizan múltiples operaciones
# válidas e inválidas para demostrar el manejo
# profesional de excepciones y continuidad del sistema.

if __name__ == "__main__":

    print("\n")

    separador()
    print(" SISTEMA SOFTWARE FJ - GESTIÓN DE RESERVAS ")
    separador()

    print("Iniciando simulación del sistema...\n")

    # ==========================
    # CREACIÓN DE DATOS VÁLIDOS
    # ==========================
    c1 = Cliente("Jefferson Paramo", "12345")

    s1 = ReservaSala(
        "Sala de Juntas",
        50
    )

    s2 = AlquilerEquipos(
        "Laptops",
        30
    )

    s3 = AsesoriaEspecializada(
        "Consultoría IT",
        100
    )

    # ==========================
    # OPERACIÓN 1
    # ==========================
    print("[OPERACIÓN 1 - RESERVA EXITOSA]")
    Reserva(c1, s1, 3).procesar(
        limpieza=True
    )

    # ==========================
    # OPERACIÓN 2
    # ==========================
    print("[OPERACIÓN 2 - DURACIÓN NEGATIVA]")
    Reserva(c1, s1, -2).procesar()

    # ==========================
    # OPERACIÓN 3
    # ==========================
    print("[OPERACIÓN 3 - ALQUILER CON DESCUENTO]")
    Reserva(c1, s2, 6).procesar()

    # ==========================
    # OPERACIÓN 4
    # ==========================
    print("[OPERACIÓN 4 - ASESORÍA FESTIVA]")
    Reserva(c1, s3, 2).procesar(
        es_festivo=True
    )

    # ==========================
    # OPERACIÓN 5
    # ==========================
    print("[OPERACIÓN 5 - CLIENTE INVÁLIDO]")

    try:

        Cliente("", "")

    except ReservaInvalidaError as e:

        print(f"[ERROR CLIENTE] {e}")

        registrar_log(
            f"ERROR CLIENTE: {e}"
        )

    finally:

        print(
            "Continuando ejecución del sistema..."
        )

    separador()

    # ==========================
    # OPERACIÓN 6
    # ==========================
    print("[OPERACIÓN 6 - RESERVA CORTA]")
    Reserva(c1, s1, 1).procesar()

    # ==========================
    # OPERACIÓN 7
    # ==========================
    print("[OPERACIÓN 7 - TIPO DE DATO INVÁLIDO]")
    Reserva(c1, s2, "cinco").procesar()

    # ==========================
    # OPERACIÓN 8
    # ==========================
    print("[OPERACIÓN 8 - ALQUILER SIMPLE]")
    Reserva(c1, s2, 1).procesar()

    # ==========================
    # OPERACIÓN 9
    # ==========================
    print("[OPERACIÓN 9 - ASESORÍA NORMAL]")
    Reserva(c1, s3, 3).procesar()

    # ==========================
    # OPERACIÓN 10
    # ==========================
    print("[OPERACIÓN 10 - CANCELACIÓN MANUAL]")

    r_final = Reserva(c1, s1, 4)

    r_final.procesar()

    r_final.cancelar()

    print(
        f"Reserva cancelada manualmente. "
        f"Estado: {r_final.estado}"
    )

    separador()

    # ==========================
    # OPERACIÓN 11
    # ==========================
    print("[OPERACIÓN 11 - SERVICIO INVÁLIDO]")

    try:

        servicio_error = ReservaSala(
            "Sala VIP",
            -100
        )

    except ValueError as e:

        print(f"[ERROR SERVICIO] {e}")

        registrar_log(
            f"ERROR SERVICIO: {e}"
        )

    separador()

    # ==========================
    # OPERACIÓN 12
    # ==========================
    print("[OPERACIÓN 12 - ERROR CRÍTICO CONTROLADO]")

    try:

        reserva_error = Reserva(
            c1,
            None,
            2
        )

        reserva_error.procesar()

    except AttributeError as e:

        print(
            f"[ERROR CRÍTICO GENERAL] {e}"
        )

        registrar_log(
            f"ERROR CRÍTICO GENERAL: {e}"
        )

    separador()

    # ==========================
    # MENÚ INTERACTIVO
    # ==========================
    while True:

        print("\n")

        separador()
        print(" MENÚ PRINCIPAL ")
        separador()

        print("1. Reservar Sala")
        print("2. Alquilar Equipos")
        print("3. Solicitar Asesoría")
        print("4. Salir")

        opcion = input(
            "Seleccione una opción: "
        )

        if opcion not in ["1", "2", "3", "4"]:

            print(
                "Opción inválida. "
                "Seleccione una opción válida."
            )

            continue

        try:

            # ======================
            # OPCIÓN 1
            # ======================
            if opcion == "1":

                horas = input(
                    "Ingrese duración de reserva "
                    "(ejemplo: 2 o 10:30): "
                )

                # ======================
                # VALIDACIÓN FORMATO HORA
                # ======================
                if ":" in horas:

                    partes = horas.split(":")

                    if len(partes) != 2:
                        raise ValueError(
                            "Formato de hora inválido"
                        )

                    hora = int(partes[0])
                    minutos = int(partes[1])

                    if hora < 0 or hora > 24:
                        raise ValueError(
                            "La hora debe estar entre 0 y 24"
                        )

                    if minutos < 0 or minutos > 59:
                        raise ValueError(
                            "Los minutos deben estar entre 0 y 59"
                        )

                    horas = hora + (minutos / 60)

                else:

                    horas = float(horas)

                if horas <= 0:
                    raise ValueError(
                        "Las horas deben ser positivas"
                    )

                reserva = Reserva(
                    c1,
                    s1,
                    horas
                )

                reserva.procesar(
                    limpieza=True
                )

            # ======================
            # OPCIÓN 2
            # ======================
            elif opcion == "2":

                print("\nEquipos disponibles:")
                print("1. Laptop")
                print("2. Video Beam")
                print("3. Cámara")

                equipo = input(
                    "Seleccione un equipo: "
                )

                if equipo == "1":
                    nombre_equipo = "Laptop"
                    precio = 30

                elif equipo == "2":
                    nombre_equipo = "Video Beam"
                    precio = 40

                elif equipo == "3":
                    nombre_equipo = "Cámara"
                    precio = 35

                else:
                    raise ValueError(
                        "Equipo no válido"
                    )

                dias = int(
                    input(
                        "Ingrese días de alquiler: "
                    )
                )

                if dias <= 0:
                    raise ValueError(
                        "Los días deben ser positivos"
                    )

                servicio_temporal = AlquilerEquipos(
                    nombre_equipo,
                    precio
                )

                reserva = Reserva(
                    c1,
                    servicio_temporal,
                    dias
                )

                reserva.procesar()

            # ======================
            # OPCIÓN 3
            # ======================
            elif opcion == "3":

                sesiones = int(
                    input(
                        "Ingrese número de sesiones: "
                    )
                )

                if sesiones <= 0:
                    raise ValueError(
                        "Las sesiones deben ser positivas"
                    )

                reserva = Reserva(
                    c1,
                    s3,
                    sesiones
                )

                reserva.procesar()

            # ======================
            # OPCIÓN 4
            # ======================
            elif opcion == "4":

                print(
                    "\nSaliendo del sistema..."
                )

                break

        except ValueError as e:

            print(f"\n[ERROR CONTROLADO] {e}")

            registrar_log(
                f"ERROR CONTROLADO: {e}"
            )

        except Exception as e:

            print(f"\n[ERROR CRÍTICO] {e}")

            registrar_log(
                f"ERROR CRÍTICO: {e}"
            )

    # ==========================
    # FINALIZACIÓN
    # ==========================
    print("\n")

    separador()
    print(" SIMULACIÓN FINALIZADA ")
    print(
        " Todas las operaciones fueron ejecutadas "
        "correctamente."
    )
    separador()

    input("\nPresiona Enter para finalizar...")
