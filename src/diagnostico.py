# identificar problemas na base.
import pandas as pd  #le os arquivos e transforma em DataFrame


def verificar_dimensoes(df):
    """
    Função responsável por identificar a quantidade
    de linhas e colunas do DataFrame.
    """

    linhas, colunas = df.shape
    #serve para identificar a quantidade de linhas e colunas do DataFrame
    #desempacotamento de tupla, onde a primeira posição é o número de linhas e a segunda posição é o número de colunas

    print(f"Quantidade de linhas: {linhas}")
    print(f"Quantidade de colunas: {colunas}")
    

def verificar_colunas(df):
    """
    Função responsável por identificar os nomes das colunas do DataFrame.
    """
    colunas = df.columns
    #serve para identificar os nomes das colunas do DataFrame
    
    for coluna in colunas:
        print(f"Coluna: {coluna} - Tipo de dado: {df[coluna].dtype}")
        
        

def verificar_valores_ausentes(df):
    """
    Função responsável por identificar a quantidade
    de valores ausentes em cada coluna do DataFrame.
    """
    
    ausentes = df.isnull().sum()
    #df.isnull() retorna um DataFrame booleano indicando onde os valores são nulos
    #df.isnull().sum() retorna a soma dos valores nulos por coluna
    
    
    #esse for percorre o dicionário ausentes, 
    #onde a chave é o nome da coluna e o valor é a quantidade de valores ausentes
    for coluna, quantidade in ausentes.items():
        print(f"Coluna: {coluna} - Valores ausentes: {quantidade}")
        
#df.isnull(): verifica cada célula do DataFrame e identifica se existe um valor ausente (True) ou preenchido (False).
#.sum(): soma os valores True de cada coluna, identificando a quantidade de ausências.
#ausentes: armazena o resultado dessa contagem.
#.items(): permite percorrer os nomes das colunas e suas respectivas quantidades.
#for: percorre cada coluna.
#print(): apresenta o resultado.


def verificar_duplicatas(df): 
    """ 
    Função responsável por identificar a quantidade de linhas duplicadas no DataFrame.
    """
    
    duplicatas = df.duplicated().sum()
    #df.duplicated(): verifica cada linha do DataFrame e identifica se é duplicada
    
    
    print(f"Quantidade de registros duplicados: {duplicatas}")
    

def verificar_estatisticas(df):
    """ 
    Função responsável por apresentar estafistícas descritivas do DataFrame.
    """
    
    estatisticas = (df.describe(include="all").T)
    #df.describe(): gera estatísticas descritivas do DataFrame, como média, desvio padrão, valores mínimo e máximo, entre outros.
    
    print(estatisticas)
    
    

def verificar_quantidades_invalidas(df):
    """
    Função responsável por identificar quantidades
    iguais a zero ou negativas no DataFrame.
    """

    quantidades = pd.to_numeric(df["Quantidade"], errors="coerce")

    quantidades_invalidas = df[quantidades <= 0]

    print(quantidades_invalidas)