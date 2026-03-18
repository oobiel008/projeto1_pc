import math
import random
import datetime
import statistics as st
import locale

locale.setlocale(locale.LC_ALL, "pt_BR.UTF-8")

#Entradas
capital = float(input("Capital inicial: "))
aporte = float(input("Aporte mensal: "))
meses = float(input("Prazo(meses): "))
cdi_anual = float(input("CDI anual %: "))/100
perc_cdb = float(input("Percentual do CDI - CDB(%): "))/100
perc_lci = float(input("Percentual do CDI - LCI(%): "))/100
taxa_fii = float(input("Rentabilidade do FII(%): "))/100
meta = float(input("Meta financeira(R$): "))

#Conversao CDI
cdi_mensal = math.pow((1+cdi_anual), 1/12) - 1

#Total investido
total_investido = capital + (aporte * meses)

#CDB
taxa_cdb = cdi_mensal * perc_cdb
montante_cdb = (capital * math.pow((1+taxa_cdb), meses))+(aporte * meses)
lucro_cdb = montante_cdb - total_investido
montante_cdb_liquido = total_investido + (lucro_cdb * 0.85)

#LCI/LCA
taxa_lci = cdi_mensal * perc_lci
montante_lci = (capital * math.pow((1+taxa_lci), meses))+(aporte * meses)

#Poupança
taxa_poupanca =  0.005
montante_poupanca = (capital * math.pow((1+taxa_poupanca),meses))+(aporte*meses)

# FII
montante_fii = (capital * math.pow((1 + taxa_fii), meses)) + (aporte * meses)

#5 calculos de variação
fii_1 = montante_fii * (1 + random.uniform(-0.03, 0.03))
fii_2 = montante_fii * (1 + random.uniform(-0.03, 0.03))
fii_3 = montante_fii * (1 + random.uniform(-0.03, 0.03))
fii_4 = montante_fii * (1 + random.uniform(-0.03, 0.03))
fii_5 = montante_fii * (1 + random.uniform(-0.03, 0.03))

# Juntar as variações para calculo de media, mediana e desvio padrao
juncao_fii = [fii_1, fii_2, fii_3, fii_4, fii_5]

media_fii = st.mean(juncao_fii)
mediana_fii = st.median(juncao_fii)
desvio_fii = st.stdev(juncao_fii)


# Datas de resgate
data_atual = datetime.datetime.now()
dias_para_resgate = int(meses * 30) 
data_resgate = data_atual + datetime.timedelta(days=dias_para_resgate)


# Meta financeira

maior_valor = max(montante_cdb_liquido, montante_lci, montante_poupanca, media_fii)
meta_atingida = maior_valor >= meta


# Saida
blocos_cdb = int(montante_cdb_liquido / 1000)
blocos_lci = int(montante_lci / 1000)
blocos_poupanca = int(montante_poupanca / 1000)
blocos_fii = int(media_fii / 1000)
bloco_ascii = chr(9608)

print("-" * 40)
print("PyInvest - Simulador de Investimentos")
print("-" * 40)
print(f"Data da simulação: {data_atual.strftime('%d/%m/%Y')}")
print(f"Data estimada de resgate: {data_resgate.strftime('%d/%m/%Y')}")
print("-" * 40)

print(f"Total investido: {locale.currency(total_investido, grouping=True)}")

print("   RESULTADOS FINANCEIROS   ")
print(f"CDB: {locale.currency(montante_cdb_liquido, grouping=True)}")
print(f"{bloco_ascii * blocos_cdb}") 

print(f"LCI/LCA: {locale.currency(montante_lci, grouping=True)}")
print(f"{bloco_ascii * blocos_lci}") 

print(f"Poupança: {locale.currency(montante_poupanca, grouping=True)}")
print(f"{bloco_ascii * blocos_poupanca}") 

print(f"FII (média): {locale.currency(media_fii, grouping=True)}")
print(f"{bloco_ascii * blocos_fii}") 

print("    ESTATÍSTICAS FII")
print(f"Mediana: {locale.currency(mediana_fii, grouping=True)}")
print(f"Desvio padrão: {locale.currency(desvio_fii, grouping=True)}")

print(f"Meta atingida? {meta_atingida}")
print("-" * 40)