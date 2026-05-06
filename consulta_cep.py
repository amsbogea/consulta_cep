import requests

# 1. CONSTANTES
# Usamos a URL completa como base para evitar erros de concatenação
URL_BASE = "https://viacep.com.br/ws"

# 2. FUNÇÕES DE SUPORTE (Helpers)
def obter_cep_limpo(texto_usuario):
    """Limpa e valida o formato do CEP."""
    # Encadeamento de métodos para limpeza
    cep = texto_usuario.strip().replace("-", "").replace(".", "").replace(" ", "")
    
    if len(cep) == 8 and cep.isdigit():
        return cep
    return None

def buscar_dados_na_api(cep_validado):
    """Faz a comunicação externa com o serviço ViaCEP."""
    url = f"{URL_BASE}/{cep_validado}/json/"
    
    try:
        resposta = requests.get(url, timeout=5) # timeout evita que o programa trave infinito
        dados = resposta.json()

        if "erro" in dados:
            return "Aviso: Este CEP não existe na base de dados."
        
        return dados
        
    except requests.exceptions.RequestException as e:
        return f"Erro de rede: Verifique sua conexão. ({e})"
    except Exception as e:
        return f"Erro inesperado: {e}"

# 3. LÓGICA PRINCIPAL (Orquestração)
def executar_programa():
    print("=== SISTEMA DE CONSULTA DE CEP ===")
    entrada = input("Digite o CEP: ")

    # Processamento
    cep_pronto = obter_cep_limpo(entrada)

    if not cep_pronto:
        print("❌ ERRO: O formato do CEP é inválido. Digite 8 números.")
        return # Para a execução aqui

    print(f"🔍 Consultando: {cep_pronto}...")
    resultado = buscar_dados_na_api(cep_pronto)

    # Saída de Dados
    if isinstance(resultado, dict):
        print("\n✅ RESULTADO ENCONTRADO:")
        print(f"📍 Rua: {resultado.get('logradouro', 'N/A')}")
        print(f"🏙️ Bairro: {resultado.get('bairro', 'N/A')}")
        print(f"🌆 Cidade: {resultado.get('localidade')} - {resultado.get('uf')}")
        print(f"📞 DDD: {resultado.get('ddd')}")
    else:
        print(f"\n⚠️ {resultado}")

# 4. PONTO DE ENTRADA
if __name__ == "__main__":
    executar_programa()