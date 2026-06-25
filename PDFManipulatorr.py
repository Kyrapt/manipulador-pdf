# -*- coding: utf-8 -*-
"""
Módulo de Manipulação de Ficheiros PDF.
Autor: Nelson Botão
"""

import os
from PyPDF2 import PdfReader, PdfWriter


class ManipuladorPDF:
    def __init__(self, pasta_base, file_watermark):
        """
        Inicializa o manipulador com a pasta de trabalho e o PDF da marca de água.
        """
        self.pasta_base = pasta_base
        self.file_watermark = file_watermark

    def ler_pdf(self, nome_ficheiro):
        """
        Lê um PDF e devolve o objeto PdfReader.
        Se o ficheiro não existir, devolve None.
        """
        caminho_completo = os.path.join(self.pasta_base, nome_ficheiro)

        if os.path.exists(caminho_completo):
            return PdfReader(caminho_completo)
        
        print(f"Ficheiro não encontrado: {caminho_completo}")
        return None

    def validar_indices(self, lista_indices, total_paginas, nome_ficheiro):
        """
        Verifica se os índices são inteiros e se estão dentro do intervalo do PDF.
        Devolve uma lista apenas com os índices válidos.
        """
        indices_validos = []

        for indice in lista_indices:
            if isinstance(indice, int):
                if 0 <= indice < total_paginas:
                    indices_validos.append(indice)
                else:
                    print(f"Índice fora do intervalo no ficheiro {nome_ficheiro}: {indice}")
            else:
                print(f"Índice inválido no ficheiro {nome_ficheiro}: {indice} (não é inteiro)")

        return indices_validos

    def obter_pagina_watermark(self):
        """
        Lê o PDF da marca de água e devolve a primeira página.
        Se não existir ou estiver vazio, devolve None.
        """
        caminho_watermark = os.path.join(self.pasta_base, self.file_watermark)

        if os.path.exists(caminho_watermark):
            leitor_watermark = PdfReader(caminho_watermark)

            if len(leitor_watermark.pages) > 0:
                return leitor_watermark.pages[0]
            
            print("O ficheiro da marca de água não tem páginas.")
            return None
            
        print(f"Ficheiro de marca de água não encontrado: {caminho_watermark}")
        return None

    def combinar_pdfs(self, estrutura_dados, ficheiro_saida, paginas_watermark):
        """
        Combina páginas de vários PDFs num novo PDF e aplica marca de água
        nas páginas finais especificadas.
        """
        escritor = PdfWriter()
        pagina_watermark = self.obter_pagina_watermark()
        contador_paginas_finais = 0

        for nome_ficheiro, lista_indices in estrutura_dados.items():
            leitor = self.ler_pdf(nome_ficheiro)

            if leitor is not None:
                total_paginas = len(leitor.pages)
                indices_validos = self.validar_indices(lista_indices, total_paginas, nome_ficheiro)

                for indice in indices_validos:
                    pagina = leitor.pages[indice]
                    
                    # 1. Adiciona primeiro a página limpa ao escritor
                    escritor.add_page(pagina)

                    # 2. Modifica apenas a cópia que já está no escritor
                    if contador_paginas_finais in paginas_watermark:
                        if pagina_watermark is not None:
                            escritor.pages[contador_paginas_finais].merge_page(pagina_watermark)

                    contador_paginas_finais += 1

        # Guardar o PDF final de forma segura usando 'with'
        caminho_saida = os.path.join(self.pasta_base, ficheiro_saida)
        
        with open(caminho_saida, "wb") as ficheiro_final:
            escritor.write(ficheiro_final)

        print(f"PDF final criado com sucesso: {caminho_saida}")
