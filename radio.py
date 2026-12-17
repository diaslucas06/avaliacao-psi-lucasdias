def localizar(faixas, codigo):
    """Recebe o código exato. Devolva o registro ou None."""
    for faixa in faixas:
        if faixa['codigo'] == codigo:
            return faixa
    return None


def minutos_restantes(faixas):
    """O número atual do painel está errado. Corrija o cálculo."""
    minutos = 0

    for faixa in faixas:
        if not faixa['tocada']:
            minutos += faixa['minutos']

    return minutos


def registrar(faixas, texto):
    """Recebe o texto digitado. Devolva vazio, inexistente, repetida ou ok."""
    texto_formatado = texto.strip()
    if texto_formatado == '':
        return 'vazio'

    try:
        faixa = localizar(faixas, texto_formatado.upper())
    except None:
        faixa = localizar(faixas, texto_formatado.lower())

    if faixa:
        if not faixa['tocada']:
            faixa['tocada'] = True
            return 'ok'
        else:
            return 'repetida'
    else:
        return 'inexistente'

    
    

    


    


# Explique sua decisão nos três espaços a seguir.
# 1. Trecho que distingue as duas gravações de “Maré”:
# As duas gravações de “Maré” se distinguem pois o código e os minutos de uma são diferentes dos da outra: linha 2 {"codigo": "A7", "titulo": "Maré", "minutos": 3, "tocada": False}, linha 5 {"codigo": "D8", "titulo": "Maré", "minutos": 2, "tocada": False} if faixa['codigo'] == codigo: return faixa
# 2. Total após o primeiro envio e motivo:
# O total após o primeiro envio é a soma dos minutos das músicas pendentes, após a remoção do registro de código 'd8', o total vai de 9 para 7, pois agora a música com esse código não está mais marcada como 'pendente', logo, não entra na soma dos minutos_restantes.
# 3. Se a rádio marcasse a primeira gravação de mesmo título (faixa e conta):
# A faixa marcada seria a 'A7', pois é a primeira ocorrência de uma faixa chamada 'Maré' na lista de dados fornecida, restariam 6 minutos (4 min + 2 min), pois a faixa 'A7' dura 1 minuto a mais que a faixa 'D8', ou seja, diminuiria 1 minuto do tempo restante em detrimento do caso de uso do código.
# minutos += 4, minutos += 2, no for realizado.
