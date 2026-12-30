#!/usr/bin/env python3
"""Fabrique /tmp/w/src/fus/v2/sp.json. Relançable, hors ligne (sauf sitelinks des sports, en cache).
Collecte : dico_sp_{get*,wd,sq,fetch}.py puis les bases de /tmp/w/src/{ten,f1,bas}."""
import sys,json,glob,re,csv,collections,unicodedata,os
sys.path.insert(0,'/tmp/w/build');sys.dont_write_bytecode=True
from dico_sp_wd import *
from dico_sp_old import load as oldload
g=oldload()
exec(open('/tmp/w/build/dico_sp_b1.py').read())   # aides + footballeurs
exec(open('/tmp/w/build/dico_sp_b2.py').read())   # basket, tennis, F1
exec(open('/tmp/w/build/dico_sp_b3.py').read())   # clubs, pays, villes, sports, rugby, cyclisme, stades
exec(open('/tmp/w/build/dico_sp_b4.py').read())   # contrôle et écriture
