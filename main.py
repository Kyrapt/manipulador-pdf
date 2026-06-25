# -*- coding: utf-8 -*-
"""
Script de execução e testes do Manipulador de PDFs.
Autor: Nelson Botão
"""

import os
from manipulador_pdf import ManipuladorPDF

def executar_demonstracao():
    # Caminho genérico relativo para a pasta do projeto no GitHub
    pasta_pdfs = os.path.join(".", "documentos")
    
    # Criar a pasta automaticamente se não existir (evita erros ao testar)
    if not os.path.exists(pasta_pdfs):
        os.makedirs(pasta_pdfs)
        print(f"Pasta '{pasta_pdfs}' criada. Coloque lá os seus ficheiros PDF para testar.")

        # Estrutura de dados para o teste (Corrigido)
    estrutura_entrada = {
        "pdf_exemplo.pdf":, 
        "pdf_exemplo2.pdf":, 
        "pdf_exemplo3.pdf": [2, 5]
    }

    # Índices do PDF final que vão receber a marca de água (1.ª, 3.ª e 5.ª páginas)
    paginas_com_watermark = [0, 2, 4]

    # Inicializar o objeto
    manipulador = ManipuladorPDF(pasta_pdfs, "pdf_watermark.pdf")

    # Executar a combinação
    print("A iniciar a combinação dos ficheiros PDF...")
    manipulador.combinar_pdfs(estrutura_entrada, "pdf_final.pdf", paginas_com_watermark)

if __name__ == "__main__":
    executar_demonstracao()
