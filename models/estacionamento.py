from .veiculo import Veiculo
from datetime import datetime
import math


class Estacionamento:
    def __init__(self):
        self.veiculos = []
        self.faturamento = 0

    def registrar_veiculo(self, veiculo: Veiculo):
        veiculo.hora_entrada = datetime.now()
        self.veiculos.append(veiculo)
        print('Veículo registrado com sucesso!')

    def calcular_valor(self, hora_entrada, hora_saida):
        diferenca = hora_saida - hora_entrada
        minutos = diferenca.total_seconds() / 60

        if minutos <= 15:
            valor = 0.0
        elif minutos <= 60:
            valor = 1.50
        else:
            horas_extras = math.ceil((minutos - 60) / 60)
            valor = 1.50 + (horas_extras * 1.00)

        return minutos, valor

    def registrar_saida(self, placa):
        veiculo_encontrado = None

        for veiculo in self.veiculos:
            if veiculo.placa == placa:
                veiculo_encontrado = veiculo
                break

        if veiculo_encontrado is None:
            print('Veículo não encontrado pela placa ' + placa)
            return

        veiculo_encontrado.hora_saida = datetime.now()

        minutos, valor = self.calcular_valor(
            veiculo_encontrado.hora_entrada,
            veiculo_encontrado.hora_saida
        )

        print(f"Tempo permanência: {int(minutos)} minutos")
        print(f"Valor cobrado: R$ {valor:.2f}")

        self.faturamento += valor

        # Remove veículo do estacionamento
        self.veiculos.remove(veiculo_encontrado)

        print("Saída registrada com sucesso!")

    def listar_veiculos(self):
        print(f"Total de veículos: {len(self.veiculos)}")
        for veiculo in self.veiculos:
            print('Placa: ' + veiculo.placa)
            print('Proprietário: ' + veiculo.proprietario)
            print('Cor: ' + veiculo.cor)
            print('Tipo veículo: ' + veiculo.tipo_veiculo)
            print('-------------------------------------')

    def mostrar_faturamento(self):
        print(f"Faturamento total: R$ {self.faturamento:.2f}")