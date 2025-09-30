import time

class Processador:
    def __init__(self, modelo, velocidade_ghz):
        self.__modelo = modelo
        self.__velocidade_ghz = velocidade_ghz

    def get_modelo(self):
        return self.__modelo
    
    def get_velocidade_ghz(self):
        return self.__velocidade_ghz

    def __str__(self):
        return (f"Processador: {self.__modelo}| Velocidade: {self.__velocidade_ghz} GHz")


class MemoriaRAM:
    def __init__(self, capacidade_gb, tipo):
        self.__capacidade_gb = capacidade_gb
        self.__tipo = tipo

    def get_capacidade_gb(self):
        return self.__capacidade_gb
    
    def get_tipo(self):
        return self.__tipo

    def __str__(self):
        return (f"Memória RAM: {self.__capacidade_gb}GB |Tipo: {self.__tipo}")


class Armazenamento:
    def __init__(self, tipo, capacidade_gb):
        self.__tipo = tipo  # SSD ou HDD
        self.__capacidade_gb = capacidade_gb

    def get_tipo(self):
        return self.__tipo
    
    def get_capacidade_gb(self):
        return self.__capacidade_gb

    def __str__(self):
        return (f" Tipo: {self.__tipo} |Armazenamento: {self.__capacidade_gb} GB")


class Computador:
    def __init__(self, marca, modelo, processador, memoria_ram, armazenamento):
        self.__marca = marca
        self.__modelo = modelo
        self.__processador = processador
        self.__memoriaRAM = memoria_ram
        self.__armazenamento = armazenamento

    def get_marca(self):
        return self.__marca

    def get_modelo(self):
        return self.__modelo

    def get_processador(self):
        return self.__processador

    def get_memoria_ram(self):
        return self.__memoriaRAM

    def get_armazenamento(self):
        return self.__armazenamento
    
    def ligar(self):
        print("")
        print(".")
        time.sleep(0.5)
        print(".")
        time.sleep(0.5)
        print(".")
        time.sleep(2)
        print(f"Ligando...")
        time.sleep(2)
        print(f"Marca: {self.__marca} |Modelo: {self.__modelo}")
        time.sleep(2.5)
        print(f" -> {self.__processador}")
        print(f" -> {self.__memoriaRAM}")
        time.sleep(1.5)
        print(f" -> {self.__armazenamento}")
        return self
    
    def __str__(self):
        return (f"Marca: {self.__marca}|Modelo: {self.__modelo}\n|Processador: {self.__processador}\n|MemoriaRAM: {self.__memoriaRAM} GB\n|Armazenamento: {self.__armazenamento} GB")