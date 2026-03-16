import os
import re

input_file = 'palavras.txt'
output_dir = 'letras'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

current_file = None
# Regex para identificar uma letra maiúscula isolada em uma linha (Seção)
re_section = re.compile(r'^[A-Z]$')

print("Iniciando a separação do arquivo...")

with open(input_file, 'r', encoding='utf-8') as f:
    for line in f:
        stripped = line.strip()
        # Se a linha for apenas uma letra (ex: A, B, C...)
        if re_section.match(stripped):
            if current_file:
                current_file.close()
            
            # Algumas seções podem ter o mesmo nome (se o arquivo for bagunçado)
            # Mas geralmente é sequencial.
            filename = os.path.join(output_dir, f"{stripped}.txt")
            current_file = open(filename, 'a', encoding='utf-8')
            print(f"Processando letra {stripped}...")
        
        if current_file:
            current_file.write(line)

if current_file:
    current_file.close()

print("\nConcluído! Os arquivos estão na pasta 'letras/'.")
