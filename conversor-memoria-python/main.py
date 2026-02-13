def converter():
    print("--- CONVERSOR DE MEMÓRIA (GB para Bytes) ---")
    
    # Entrada de dados
    gb = float(input("Digite o valor em Gigabytes (GB): "))
    
    # Cálculos usando a base 1024
    mb = gb * 1024
    kb = mb * 1024
    bytes_total = kb * 1024
    
    # Saída formatada
    print(f"\nResultado para {gb} GB:")
    print(f"- Megabytes: {mb:,.2f} MB")
    print(f"- Kilobytes: {kb:,.2f} KB")
    print(f"- Bytes: {bytes_total:,.0f} bytes")

if __name__ == "__main__":
    converter()