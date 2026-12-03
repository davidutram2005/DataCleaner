#importa o Path do pathlib para manipular os caminhos dos arquivos
from pathlib import Path 


#================   IMPORTACAO DE ARQUIVOS   =====================
#no arquivo main.py ; voce vai no arquivo importacao.py e importa a funcao criada (importar_arquivo)
from src.importacao import importar_arquivo

#faz a importacao do arquivo, verificando a extensao do arquivo e chamando a funcao importar_arquivo
caminho_arquivo = Path("data/Entrada/base_grande.csv")
#caminho_arquivo = Path("data/Entrada/base_grande.xlsx") 

df = importar_arquivo(caminho_arquivo)


#================   VIZUALIZAÇÃO DOS DADOS   =====================
print(df.head(10)) #exibe as primeiras 10 linhas do DataFrame importado 
print(df.tail(10)) #exibe as ultimas 10 linhas do DataFrame importado
print(df.shape) #exibe o numero de linhas e colunas do DataFrame importado


#================   DIAGNÓSTICO DOS DADOS   =====================
#importa a função verificar_dimensoes do arquivo diagnostico.py
from src.diagnostico import verificar_dimensoes
#importa a função verificar_colunas do arquivo diagnostico.py
from src.diagnostico import verificar_colunas
#importa a função verificar_valores_ausentes do arquivo diagnostico.py
from src.diagnostico import verificar_valores_ausentes 
#importa a função verificar_duplicatas do arquivo diagnostico.py
from src.diagnostico import verificar_duplicatas
#importa a função verificar_estatisticas do arquivo diagnostico.py
from src.diagnostico import verificar_estatisticas
from src.diagnostico import verificar_quantidades_invalidas

print("Dimensões do DataFrame: \n")
verificar_dimensoes(df) #chama a função para verificar as dimensões do DataFrame

print("=" * 40 + "\n") #imprime uma linha de separação
print("Colunas do DataFrame: \n")
verificar_colunas(df) #chama a função para verificar os nomes das colunas do DataFrame

print("=" * 40 + "\n") #imprime uma linha de separação
print("Valores ausentes do DataFrame: \n")
verificar_valores_ausentes(df) #chama a função para verificar os valores ausentes do DataFrame

print("=" * 40 + "\n") #imprime uma linha de separação
print("Registros duplicados do DataFrame: \n")
verificar_duplicatas(df) #chama a função para verificar os registros duplicados do DataFrame

print("=" * 40 + "\n") #imprime uma linha de separação
print("Estatísticas descritivas do DataFrame: \n")
verificar_estatisticas(df) #chama a função para verificar as estatísticas descritivas do DataFrame

print("=" * 40 + "\n") #imprime uma linha de separação
print("Quantidades inválidas do DataFrame: \n")
verificar_quantidades_invalidas(df)

