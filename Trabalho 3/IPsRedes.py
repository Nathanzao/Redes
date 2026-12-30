def ip_to_int(ip_str):
    """Converte um IP para inteiro formatando cada parte como texto binário."""
    octets = ip_str.split('.')
    # Formata cada octeto para ter sempre 8 dígitos binários (ex: '00001010')
    bin_str = f"{int(octets[0]):08b}{int(octets[1]):08b}{int(octets[2]):08b}{int(octets[3]):08b}"
    # Converte para número (int(octets[x])) e depois para binário (:08b).

    #11000000 10101000 00000001 00001010
    #11000000101010000000000100001010

    return int(bin_str, 2)
    #volta tudo para 1 inteiro.

def int_to_ip(ip_int):
    """Converte um inteiro para IP fatiando a string binária de 8 em 8 caracteres."""
    # Transforma em STRING de exatamente 32 caracteres contendo os binários.
    bin_str = f"{ip_int:032b}"
    
    # Fatiamento da string (slicing)
    o1 = int(bin_str[0:8], 2)
    o2 = int(bin_str[8:16], 2)
    o3 = int(bin_str[16:24], 2)
    o4 = int(bin_str[24:32], 2)
    
    return f"{o1}.{o2}.{o3}.{o4}"

def calcular_subredes(ip_base, redes):
    # Converte o IP inicial para sua representação numérica inteira
    ip_atual_int = ip_to_int(ip_base)
    
    print(f"Análise de Sub-redes a partir do bloco {ip_base}/23\n")
    print("=" * 50)
    
    for nome, hosts_requisitados in redes: #Cada loop altera para os diferentes tipos de usuários (redes).
        
        # Calcular bits de host (h) necessários
        h = 0
        # A fórmula 2^h - 2 deve ser maior ou igual à demanda de hosts, que é para calcular quantos eu preciso. O "-2" é a rede e o broadcast.
        while (1 << h) - 2 < hosts_requisitados:
            h += 1

        #h=0 → 2^0 - 2 = -1   (insuficiente)
        #h=1 → 2^1 - 2 = 0    (insuficiente)
        #...
        #h=7 → 2^7 - 2 = 126  (suficiente para 120). Exemplo da Engenharia
            
        cidr = 32 - h #Bits de rede.

        #11111111 11111111 11111111 10000000
        #|--------- XX bits de rede --------|--- X bits de host ---|
        #                                    ↑
        #                                cidr=25

        total_ips = 1 << h #Total de endereços, adquiridos via 2^h.
        
        # Calcular a Máscara de Sub-rede
        
        # Cria 32 bits de '1' (0xFFFFFFFF), desloca h vezes para a direita e devolve para a esquerda.
        mask_int = (0xFFFFFFFF >> h) << h
        
        # 3. Calcular Endereços
        network_ip = ip_atual_int
        broadcast_ip = network_ip + total_ips - 1
        primeiro_ip = network_ip + 1
        ultimo_ip = broadcast_ip - 1

        #Exemplo Engenharia:
        #network_ip   = 172.20.10.0   → primeiro endereço do bloco + 128 IPs no total
        #broadcast_ip = 172.20.10.127 → último endereço (network + 128 - 1)
        #primeiro_ip  = 172.20.10.1   → primeiro utilizável (network + 1)
        #ultimo_ip    = 172.20.10.126 → último utilizável  (broadcast - 1)
        
        # 4. Exibir Resultados
        print(f"Rede: {nome} ({hosts_requisitados} hosts necessários)")
        print(f"Endereço de Rede:     {int_to_ip(network_ip)}")
        print(f"Máscara de Sub-rede:  {int_to_ip(mask_int)}")
        print(f"Prefixo CIDR:         /{cidr}")
        print(f"Endereço de Broadcast:{int_to_ip(broadcast_ip)}")
        print(f"Intervalo Utilizável: {int_to_ip(primeiro_ip)} - {int_to_ip(ultimo_ip)}")
        print("-" * 50)
        
        # 5. Atualizar o ponteiro para a próxima sub-rede (sequencial)
        ip_atual_int = broadcast_ip + 1

if __name__ == "__main__":
    # O bloco base fornecido é 172.20.10.0/23
    bloco_inicial = "172.20.10.0"
    
    demandas = [
        ("Engenharia", 120),
        ("Financeiro", 50),
        ("Marketing", 28),
        ("Visitantes", 10)
    ]
    
    calcular_subredes(bloco_inicial, demandas)