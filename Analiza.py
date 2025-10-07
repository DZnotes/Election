import pandas as pd


data_I = pd.read_csv("I_tura.csv", sep=';')

data_I.drop(["Adr","Obszar","Karty_niewa","Wyb_lokal","Wyb_pak_wyb","Wyb_pełn","Wyb_zaśw","Kop_zwr","Kop_rak_ośw","Kop_brak_podp","Kop_brak_kop","Kop_niez","Kop_wrzuc","Karty_wyj_kop","Karty_niew"],inplace=True, axis=1)

print(data_I.T)

