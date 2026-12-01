"""Repositório de vendedores (cadastro da área de administração).

As cinco funções deste módulo fazem parte da atividade do caso. Siga o padrão
de repositorios/categorias.py: SQL em várias linhas, parâmetros nomeados
(%(nome)s) com os valores em um dicionário separado, e as funções de db.py
(consultar, consultar_um, consultar_valor, executar).
"""
import db


def cadastrar_vendedor(dados):
    
    sql = """
        INSERT INTO vendedores (nome, cidade)
        VALUES (%(nome)s, %(cidade)s)
        RETURNING cod_vendedor
 
    """
    return db.consultar_valor(sql, dados)


def listar_vendedores():
    sql = """
            SELECT 
                cod_vendedor, 
                nome, 
                cidade 
            FROM vendedores
    """
    return db.consultar(sql)



def buscar_vendedor(cod_vendedor):
    sql = """
            SELECT 
                cod_vendedor, 
                nome, 
                cidade 
            FROM vendedores
            WHERE cod_vendedor = %(cod_vendedor)s
    """
    return db.consultar_um(sql, {'cod_vendedor': cod_vendedor})


def atualizar_vendedor(dados):
    """Grava o nome e a cidade do vendedor indicado por 'cod_vendedor'.

    dados: dicionário com 'cod_vendedor' (inteiro), 'nome' e 'cidade' (textos).
    Somente esse vendedor é alterado; se o código não existir, nenhum vendedor
    é modificado. Retorna None.
    """
    sql = """
        UPDATE vendedores
        SET nome = %(nome)s, cidade = %(cidade)s
        WHERE cod_vendedor = %(cod_vendedor)s
        """
    db.executar(sql,dados)


def excluir_vendedor(cod_vendedor):

    sql = """
        DELETE FROM vendedores
        WHERE cod_vendedor = %(cod_vendedor)s
    """
    db.executar(sql, {'cod_vendedor': cod_vendedor})