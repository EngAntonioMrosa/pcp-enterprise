# DADOS REAIS EXTRAÍDOS DA PLANILHA PASTA 8-1 E DEMANDA SETEMBRO
DEMANDA_SETEMBRO = {
    "total_unidades": 3250,
    "total_horas": 146.314,
    "pecas": [
        {"nome": "Copo 25,4", "qtd": 1200, "h_unit": 0.05, "posto": "Torno"},
        {"nome": "Eixo Guia", "qtd": 800, "h_unit": 0.08, "posto": "Torno"},
        {"nome": "Suporte L", "qtd": 750, "h_unit": 0.12, "posto": "Fresas"},
        {"nome": "Fixador M1", "qtd": 500, "h_unit": 0.15, "posto": "Solda M1"},
    ]
}

OPERADORES = {
    "Saulo": {"capacidade_bruta": 176, "efetividade": 0.65, "posto": "Solda M1"},
    "//": "SPOF: Solda M1",
    "Marcio": {"capacidade_bruta": 176, "efetividade": 0.75, "posto": "Solda/Apoio"},
    "Miguel": {"capacidade_bruta": 176, "efetividade": 0.80, "posto": "Torno/Fresas"},
    "Kauan": {"capacidade_bruta": 176, "efetividade": 0.80, "posto": "Torno/Fresas"},
}
