import datetime
from abc import ABC, abstractmethod

# ==============================
# UTILIDADES DE FORMATO
# ==============================
def separador():
    print("=" * 50)

def sub_separador():
    print("-" * 50)

# ==============================
# EXCEPCIONES Y LOGS
# ==============================
class SoftwareFJError(Exception):
    pass

class ReservaInvalidaError(SoftwareFJError):
    pass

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

class Cliente(EntidadSistema):
    def __init__(self, nombre, cedula):
        if not nombre or not cedula:
            raise ReservaInvalidaError("Nombre o cédula del cliente faltantes")
        
        self.__nombre = nombre
        self.__cedula = cedula

    def obtener_identificacion(self):
        return f"{self.__nombre} (ID: {self.__cedula})"

    @property
    def nombre(self):
        return self.__nombre

# ==============================
# SERVICIOS
# ==============================
class Servicio(ABC):
    def __init__(self, nombre_servicio, precio_base):
        if precio_base <= 0:
            raise ValueError("El precio base debe ser positivo")
        
        self.nombre_servicio = nombre_servicio
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, cantidad, **kwargs):
        pass

class ReservaSala(Servicio):
    def calcular_costo(self, horas, limpieza=False):
        if horas <= 0:
            raise ValueError("Las horas deben ser positivas")
        
        total = self.precio_base * horas
        if limpieza:
            total += 15
        return total

class AlquilerEquipos(Servicio):
    def calcular_costo(self, dias, descuento=0):
        if dias <= 0:
            raise ValueError("Los días deben ser positivos")
        
        if dias > 5:
            descuento = 0.10
        
        total = self.precio_base * dias
        return total * (1 - descuento)

class AsesoriaEspecializada(Servicio):
    def calcular_costo(self, sesiones, es_festivo=False):
        if sesiones <= 0:
            raise ValueError("Las sesiones deben ser positivas")
        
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
        print(f"Cliente   : {self.cliente.obtener_identificacion()}")
        print(f"Servicio  : {self.servicio.nombre_servicio}")
        print(f"Duración  : {self.duracion}")

        try:
            if not isinstance(self.duracion, (int, float)):
                raise TypeError("La duración debe ser numérica")

            if self.duracion <= 0:
                raise ValueError("La duración debe ser positiva")

            costo = self.servicio.calcular_costo(self.duracion, **opciones)

        except (ValueError, TypeError) as e:
            self.estado = "FALLIDA"
            print("\n[ERROR CONTROLADO]")
            print(f"Motivo: {e}")
            registrar_log(f"ERROR CONTROLADO: {e}")

        except Exception as e:
            self.estado = "ERROR CRÍTICO"
            print("\n[ERROR CRÍTICO]")
            print(f"Detalle: {e}")
            registrar_log(f"ERROR CRÍTICO: {e}")

        else:
            self.confirmar()
            print("\n[RESERVA EXITOSA]")
            print(f"Costo total: ${costo:.2f}")
            registrar_log(f"RESERVA EXITOSA: {self.cliente.nombre} - ${costo:.2f}")

        finally:
            print(f"\nEstado final: {self.estado}")
            separador()

# ==============================
# SIMULACIÓN
# ==============================
if __name__ == "__main__":

    print("\n")
    separador()
    print(" SISTEMA SOFTWARE FJ - GESTIÓN DE RESERVAS ")
    separador()
    print("Iniciando simulación...\n")

    c1 = Cliente("Jefferson Paramo", "12345")
    s1 = ReservaSala("Sala de Juntas", 50)
    s2 = AlquilerEquipos("Laptops", 30)
    s3 = AsesoriaEspecializada("Consultoría IT", 100)

    print("[OPERACIÓN 1]")
    Reserva(c1, s1, 3).procesar(limpieza=True)

    print("[OPERACIÓN 2]")
    Reserva(c1, s1, -2).procesar()

    print("[OPERACIÓN 3]")
    Reserva(c1, s2, 6).procesar()

    print("[OPERACIÓN 4]")
    Reserva(c1, s3, 2).procesar(es_festivo=True)

    print("[OPERACIÓN 5]")
    try:
        Cliente("", "")
    except ReservaInvalidaError as e:
        print(f"[ERROR CLIENTE] {e}")
        registrar_log(f"ERROR CLIENTE: {e}")

    print("[OPERACIÓN 6]")
    Reserva(c1, s1, 1).procesar()

    print("[OPERACIÓN 7]")
    Reserva(c1, s2, "cinco").procesar()

    print("[OPERACIÓN 8]")
    Reserva(c1, s2, 1).procesar()

    print("[OPERACIÓN 9]")
    Reserva(c1, s3, 3).procesar()

    print("[OPERACIÓN 10]")
    r_final = Reserva(c1, s1, 4)
    r_final.procesar()
    r_final.cancelar()
    print(f"Reserva cancelada manualmente. Estado: {r_final.estado}")

    print("\n")
    separador()
    print(" SIMULACIÓN FINALIZADA ")
    print(" Todas las operaciones fueron ejecutadas correctamente.")
    separador()

    input("\nPresiona Enter para finalizar...")
