def converter_para_cinza(arquivo_entrada: str, arquivo_saida: str):
    with open(arquivo_entrada, 'rb') as f:
        magic = b''
        while len(magic) < 3:
            byte = f.read(1)
            if not byte:
                raise ValueError("Arquivo PPM inválido ou vazio")
            magic += byte
            if byte == b'\n':
                break
        
        magic_str = magic.decode('ascii').strip()
        
        if magic_str not in ('P5', 'P6'):
            raise ValueError(f"Formato não suportado: '{magic_str}'. Esperado P6 (RGB)")

        while True:
            linha = b''
            while True:
                byte = f.read(1)
                if not byte or byte == b'\n':
                    break
                linha += byte
            
            linha_str = linha.decode('ascii').strip()
            if not linha_str or linha_str.startswith('#'):
                continue  
            else:
                try:
                    largura, altura = map(int, linha_str.split())
                    break
                except ValueError:
                    raise ValueError(f"Linha inválida para dimensões: {linha_str}")

        while True:
            linha = b''
            while True:
                byte = f.read(1)
                if not byte or byte == b'\n':
                    break
                linha += byte
            
            linha_str = linha.decode('ascii').strip()
            if not linha_str or linha_str.startswith('#'):
                continue
            try:
                max_val = int(linha_str)
                break
            except ValueError:
                pass

        print(f"Imagem carregada: {largura} x {altura} pixels (max={max_val})")

        dados = f.read()

    if len(dados) != largura * altura * 3:
        raise ValueError(f"Tamanho incorreto! Esperado {largura*altura*3} bytes, mas tem {len(dados)} bytes.")

    pixels_cinza = bytearray()
    for i in range(0, len(dados), 3):
        r = dados[i]
        g = dados[i+1]
        b = dados[i+2]
        
        cinza = int(0.299 * r + 0.587 * g + 0.114 * b)
        
        pixels_cinza.extend([cinza, cinza, cinza])

    with open(arquivo_saida, 'wb') as f:
        f.write(b'P6\n')
        f.write(f'{largura} {altura}\n'.encode('ascii'))
        f.write(f'{max_val}\n'.encode('ascii'))
        f.write(pixels_cinza)

    print(f"Imagem em tons de cinza salva como: {arquivo_saida}")


if __name__ == "__main__":
    converter_para_cinza('img/sua_imagem.ppm', 'imagem_cinza.ppm')