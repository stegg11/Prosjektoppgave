#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prosjektoppgave i PY1010 - Support dashboard

Av Mina Skjennem  mina_skjennem@hotmail.com

Oppdatert 2026 03 22

"""

#%% Del a) - lese inn fil og lagre array

import pandas as pd #importere pandas
import numpy as np #importere numpy

supportfil = "support_uke_24.xlsx" #lagre filnavn til en variabel
supportdata = pd.read_excel(supportfil) #leser filen inn i en DataFrame

u_dag = supportdata["Ukedag"].values #lagre ukedag som array
kl_slett = supportdata["Klokkeslett"].values #lagre klokkeslett som array
varighet = supportdata["Varighet"].values #lagre varighet som array
score = supportdata["Tilfredshet"].values #lagre tilfredshet som array


#%% Del b) finne antall henvendelser for ukedagene og illustrere det i stolpediagram 

import matplotlib.pyplot as plt  #importerer matplotlib pyplot

def tell_henvendelser_per_dag(ukedager):  #funksjon for å telle antall henvendelser per dag
    ant_man = 0  #teller for hver ukedag
    ant_tir = 0
    ant_ons = 0
    ant_tor = 0
    ant_fre = 0
    
    for dag in ukedager:  #går gjennom hver ukedag
        
        if dag == "Mandag":  #øker teller per ukedag
           ant_man += 1

        elif dag == "Tirsdag": 
            ant_tir += 1
            
        elif dag == "Onsdag": 
            ant_ons += 1
            
        elif dag == "Torsdag": 
            ant_tor += 1
            
        elif dag == "Fredag": 
            ant_fre += 1

    return ant_man, ant_tir, ant_ons, ant_tor, ant_fre  #returnerer antall henvendelser per ukedag

ant_man, ant_tir, ant_ons, ant_tor, ant_fre = tell_henvendelser_per_dag(u_dag) #kjører funksjon

ukedag = np.array(["Mandag", "Tirsdag", "Onsdag", "Torsdag", "Fredag"])  #lager array med ukedager
henvendelser_per_ukedag = np.array([ant_man, ant_tir, ant_ons, ant_tor, ant_fre])  #lager array med antall henvendelser

plt.bar(ukedag,henvendelser_per_ukedag)  #lager stolpediagram som viser henvendelser per ukedag
plt.grid() #legge på rutenett
plt.xlabel('Ukedager') #navn på x-akse
plt.ylabel('Henvendelser') #navn på y-akse
plt.show()  #vis diagram


#%% Del c) finne korteste og lengste samtaletid i uke 24

korteste = np.min(varighet)  #finner korteste samtaletid
lengste = np.max(varighet)  #finner lengste samtaletid 

print('Korteste samtaletid i uke 24 var', korteste)  #skriver ut resultat til skjerm
print('Lengste samtaletid i uke 24 var', lengste)


#%% Del d) regn ut gjennomsnittlig samtaletid i uke 24

def varighet_til_sekunder(varighet):  #funksjon for å regne om varighet til sekunder
    sekunder_liste = []
    
    for tid in varighet:  #går gjennom alle samtaletider i varighet-array
        timer, minutter, sekunder = tid.split(":")  #splitter tid i timer, minutter og sekunder
        timer = int(timer)  #lagrer timer som int 
        minutter = int(minutter)  #lagrer minutter som int 
        sekunder = int(sekunder)  #lagrer sekunder som int
        total = timer*3600 + minutter*60 + sekunder  #regner om timer, minutter og sekunder til total antall sekunder
        sekunder_liste.append(total)
        
    return sekunder_liste  #returnerer liste med samtaletid i sekunder

sekunder_liste = varighet_til_sekunder(varighet)  #kjører funksjon

gjennomsnitt_sekunder = np.mean(sekunder_liste)  #regner ut gjennomsnittlig samtaletid i sekunder

minutter, sekunder = divmod(gjennomsnitt_sekunder, 60)  #regner tilbake til minutter og sekunder

print('Gjennomsnittlig samtaletid er', int(minutter),'minutter og', int(sekunder),'sekunder')  #skriver ut resultat til skjerm


#%% Del e) finne antall henvendelser per supportvakt og visualiser i kakediagram

def tell_henvendelser_per_vakt(supportvakter):  #funksjon for å telle henvendelser per supportvakt
    vakt1 = 0  #øke teller per vakt
    vakt2 = 0
    vakt3 = 0
    vakt4 = 0

    for klokkeslett in supportvakter:  #går gjennom hvert klokkeslett
        time_str, minutt, sekund = klokkeslett.split(":")  #splitter klokkeslett i timer, minutt og sekund
        time_int = int(time_str)  # gjør om time_str til heltall
        
        if 8 <= time_int < 10:  #sjekker hvilken vakt klokkeslettet tilhører og øker riktig teller
           vakt1 += 1
           
        elif 10 <= time_int < 12:  
           vakt2 += 1
           
        elif 12 <= time_int < 14:
           vakt3 += 1
           
        elif 14 <= time_int < 16:
           vakt4 += 1
           
    return vakt1, vakt2, vakt3, vakt4  #returnerer antall henvendelser per supportvakt

vakt1, vakt2, vakt3, vakt4 = tell_henvendelser_per_vakt(kl_slett)  #kjører funksjon

henvendelser_per_supportvakt = np.array([vakt1, vakt2, vakt3, vakt4])  #lager array med henvendelser per supportvakt

vakt_tidspunkt = ['8-10', '10-12', '12-14', '14-16']  #lager labels til kakediagram
uthev = [0.1, 0, 0, 0]  #lager utheving til kakediagram

plt.pie(henvendelser_per_supportvakt, labels=vakt_tidspunkt, explode = uthev, autopct='%1.1f%%', shadow=True)  #lager kakediagram
plt.title('Henvendelser per vakt')  #gir tittel til diagram
plt.show()  #vis diagram


#%% Del f) regn ut supportavdelingens NPS (tilfredshets-score) og skriv ut svaret til skjerm

def regn_ut_nps(tilfredshet):  #funksjon for å regne ut nps
    positiv = 0  #teller antall positive svar 
    noytral = 0  #teller antall nøytrale svar
    negativ = 0  #teller antall negative svar
    
    for score in tilfredshet:  #går gjennom alle score  
        
        if pd.isna(score):  #hopper over hvis score ikke er gitt (ikke er et tall)
            continue
           
        elif 9 <= score <= 10:  #øker teller hvis score er 9-10
            positiv += 1
            
        elif 7 <= score <= 8:  #øker teller hvis score er 7-8
            noytral += 1 
        
        elif 1 <= score <= 6:  #øker teller hvis score er 1-6
            negativ += 1 
            
    totalt_antall_svar = positiv + noytral + negativ  #regner ut antall totale svar gitt
    prosent_positiv = positiv / totalt_antall_svar * 100  #regner ut prosentandel positive svar
    prosent_negativ = negativ / totalt_antall_svar * 100  #regner ut prosentandel negative svar
    nps = prosent_positiv - prosent_negativ  #regner ut nps
    return nps  #returnerer nps

nps = regn_ut_nps(score)  #kjører funksjon

print("NPS for MORSE er", round(nps))  #skriver ut avrundet nps til skjerm