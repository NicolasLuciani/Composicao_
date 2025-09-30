from classes import *
import time

processador = Processador("Intel CORE i9", 5.0)
memoria_ram = MemoriaRAM(12, "DDR4")
armazenamento = Armazenamento("SSD", 128)

computador = Computador("DELL", "XPS", processador, memoria_ram, armazenamento)