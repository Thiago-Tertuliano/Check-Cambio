import requests
import json
from datetime import datetime

class ConversorMoedas:
    def __init__(self):
        self.base_url = "https://api.exchangerate-api.com/v4/latest"
        self.moedas_suportadas = {
            '1': 'BRL',  # Real Brasileiro
            '2': 'USD',  # Dólar Americano
            '3': 'EUR',  # Euro
            '4': 'GBP',  # Libra Esterlina
            '5': 'JPY',  # Iene Japonês
            '6': 'CAD',  # Dólar Canadense
            '7': 'AUD',  # Dólar Australiano
            '8': 'CHF',  # Franco Suíço
            '9': 'CNY',  # Yuan Chinês
            '10': 'ARS',  # Peso Argentino
            '11': 'CLP',  # Peso Chileno
            '12': 'COP',  # Peso Colombiano
            '13': 'MXN',  # Peso Mexicano
            '14': 'PEN',  # Sol Peruano
            '15': 'BDT',  # Taka Bangladesh
            '16': 'INR',  # Rupia India
            '17': 'PKR',  # Rupia Paquistão
            '18': 'NGN',  # Naira Nigeriana
            '19': 'ZAR',  # Rand Sul-Africano
            '20': 'TRY',  # Lira Turca
            '21': 'SEK',  # Coroa Sueca
            '22': 'NOK',  # Coroa Norueguesa
            '23': 'DKK',  # Coroa Dinamarquesa
            '24': 'RUB',  # Rublo Russo
            '25': 'ZMW',  # Kwacha Zambiano
            '26': 'GHS',  # Cedi Gana
            '27': 'KES',  # Shilling Quênia
            '28': 'TZS',  # Shilling Tanzão
            '29': 'UGX',  # Shilling Uganda
            '30': 'BHD',  # Dinar Bahrein
            '31': 'OMR',  # Riyal Omã
            '32': 'QAR',  # Riyal Catar
            '33': 'SAR',  # Riyal Arábia Saudita
            '34': 'AED',  # Dirham Emirados Árabes Unidos
            '35': 'KWD',  # Dinar Kuwait
        }
        
    def obter_taxas_cambio(self, moeda_base='BRL'):
        """Obtém as taxas de câmbio da API"""
        try:
            url = f"{self.base_url}/{moeda_base}"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"❌ Erro ao conectar com a API: {e}")
            return None
        except json.JSONDecodeError as e:
            print(f"❌ Erro ao processar resposta da API: {e}")
            return None
    
    def listar_moedas(self):
        """Lista as moedas disponíveis"""
        print("\n💱 MOEDAS DISPONÍVEIS:")
        print("=" * 40)
        for codigo, nome in self.moedas_suportadas.items():
            print(f"{codigo:2}. {nome}")
        print("=" * 40)
    
    def converter_moeda(self, valor, moeda_origem, moeda_destino):
        """Converte um valor de uma moeda para outra"""
        dados = self.obter_taxas_cambio(moeda_origem)
        if not dados:
            return None
            
        if moeda_destino not in dados['rates']:
            print(f"❌ Moeda de destino '{moeda_destino}' não encontrada!")
            return None
            
        taxa = dados['rates'][moeda_destino]
        valor_convertido = valor * taxa
        
        return {
            'valor_original': valor,
            'moeda_origem': moeda_origem,
            'moeda_destino': moeda_destino,
            'taxa': taxa,
            'valor_convertido': valor_convertido,
            'data_atualizacao': dados['date']
        }
    
    def exibir_resultado(self, resultado):
        """Exibe o resultado da conversão de forma formatada"""
        if not resultado:
            return
            
        print("\n" + "="*50)
        print("🔄 RESULTADO DA CONVERSÃO")
        print("="*50)
        print(f"💰 Valor original: {resultado['valor_original']:.2f} {resultado['moeda_origem']}")
        print(f"💱 Taxa de câmbio: 1 {resultado['moeda_origem']} = {resultado['taxa']:.4f} {resultado['moeda_destino']}")
        print(f"✅ Valor convertido: {resultado['valor_convertido']:.2f} {resultado['moeda_destino']}")
        print(f"📅 Taxa atualizada em: {resultado['data_atualizacao']}")
        print("="*50)
    
    def executar(self):
        """Executa o programa principal"""
        print("🌍 CONVERSOR DE MOEDAS")
        print("=" * 30)
        print("Bem-vindo ao conversor de moedas!")
        print("Usando dados em tempo real da exchangerate-api.com")
        
        while True:
            try:
                print("\n" + "="*40)
                print("📋 MENU PRINCIPAL")
                print("="*40)
                print("1. 🔄 Converter moeda")
                print("2. 📊 Ver moedas disponíveis")
                print("3. ❌ Sair")
                
                opcao = input("\nEscolha uma opção (1-3): ").strip()
                
                if opcao == '1':
                    self.converter_moeda_menu()
                elif opcao == '2':
                    self.listar_moedas()
                elif opcao == '3':
                    print("\n👋 Obrigado por usar o Conversor de Moedas!")
                    break
                else:
                    print("❌ Opção inválida! Tente novamente.")
                    
            except KeyboardInterrupt:
                print("\n\n👋 Programa interrompido pelo usuário. Até logo!")
                break
            except Exception as e:
                print(f"❌ Erro inesperado: {e}")
    
    def converter_moeda_menu(self):
        """Menu para conversão de moedas"""
        print("\n🔄 CONVERSÃO DE MOEDAS")
        print("=" * 30)
        
        # Listar moedas disponíveis
        self.listar_moedas()
        
        # Selecionar moeda de origem
        while True:
            try:
                origem = input("\nDigite o número da moeda de origem: ").strip()
                if origem in self.moedas_suportadas:
                    moeda_origem = self.moedas_suportadas[origem]
                    break
                else:
                    print("❌ Número inválido! Tente novamente.")
            except ValueError:
                print("❌ Entrada inválida! Digite apenas números.")
        
        # Selecionar moeda de destino
        while True:
            try:
                destino = input("Digite o número da moeda de destino: ").strip()
                if destino in self.moedas_suportadas:
                    moeda_destino = self.moedas_suportadas[destino]
                    break
                else:
                    print("❌ Número inválido! Tente novamente.")
            except ValueError:
                print("❌ Entrada inválida! Digite apenas números.")
        
        # Verificar se as moedas são diferentes
        if moeda_origem == moeda_destino:
            print("❌ As moedas de origem e destino são iguais!")
            return
        
        # Inserir valor
        while True:
            try:
                valor = float(input(f"\nDigite o valor em {moeda_origem} para converter: "))
                if valor <= 0:
                    print("❌ O valor deve ser maior que zero!")
                else:
                    break
            except ValueError:
                print("❌ Valor inválido! Digite apenas números.")
        
        # Realizar conversão
        print(f"\n🔄 Convertendo {valor} {moeda_origem} para {moeda_destino}...")
        resultado = self.converter_moeda(valor, moeda_origem, moeda_destino)
        
        if resultado:
            self.exibir_resultado(resultado)
        else:
            print("❌ Erro na conversão. Tente novamente mais tarde.")

def main():
    """Função principal"""
    conversor = ConversorMoedas()
    conversor.executar()

if __name__ == "__main__":
    main()