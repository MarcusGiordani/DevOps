CUPONS_PERCENTUAIS = {
    "DEVOPS10": 10,
    "BOASVINDAS5": 5,
}


def obter_desconto_do_cupom(cupom):
    if cupom is None:
        return 0

    codigo = cupom.strip().upper()

    if codigo not in CUPONS_PERCENTUAIS:
        raise ValueError("Cupom promocional invalido.")

    return CUPONS_PERCENTUAIS[codigo]
