def cinza_para_colorida(arquivo_entrada: str, arquivo_saida: str):
    with open(arquivo_entrada, 'rb') as f:
        magic = f.readline().decode('ascii').strip()
        if magic not in ('P5', 'P6'):
            raise ValueError(f"Formato não suportado: {magic}. Use PPM (P5 ou P6)")

        while True:
            linha = f.readline().decode('ascii').strip()
            if not linha.startswith('#'):
                break
        largura, altura = map(int, linha.split())

        max_val = int(f.readline().decode('ascii').strip())

        print(f"Carregando imagem cinza: {largura}x{altura} pixels")

        dados = f.read()

    if magic == 'P5':
        if len(dados) != largura * altura:
            raise ValueError("Tamanho do arquivo inválido")
        pixels_cinza = dados
    else:
        if len(dados) != largura * altura * 3:
            raise ValueError("Tamanho do arquivo inválido")
        pixels_cinza = bytes(dados[i] for i in range(0, len(dados), 3))


    pixels_coloridos = bytearray()

    for valor_cinza in pixels_cinza:
        intensidade = valor_cinza  # 0 a 255

        if intensidade < 85:
          
            r = 0
            g = intensidade * 3
            b = 255
        elif intensidade < 170:
            r = (intensidade - 85) * 3
            g = 255
            b = 255 - (intensidade - 85) * 3
        else:
            r = 255
            g = 255 - (intensidade - 170) * 2
            b = 0

        pixels_coloridos.extend([r, g, b])

  
    with open(arquivo_saida, 'wb') as f:
        f.write(b'P6\n')
        f.write(f'{largura} {altura}\n'.encode('ascii'))
        f.write(f'{max_val}\n'.encode('ascii'))
        f.write(pixels_coloridos)

    print(f"Imagem colorida salva como: {arquivo_saida}")

if __name__ == "__main__":
    cinza_para_colorida("imagem_cinza.ppm", "imagem_colorida_artificial.ppm")