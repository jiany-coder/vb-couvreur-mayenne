#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Renseigne téléphone, e-mail et nom de domaine dans tout le site.
Usage : python3 renseigner-coordonnees.py --tel "02 43 00 00 00" --email contact@exemple.fr --domaine https://www.exemple.fr
"""
import argparse, os, re
ap=argparse.ArgumentParser()
ap.add_argument('--tel',required=True); ap.add_argument('--email'); ap.add_argument('--domaine')
a=ap.parse_args()
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
digits=re.sub(r'\D','',a.tel)
if digits.startswith('33'): digits=digits[2:]
digits=digits.lstrip('0'); intl='+33'+digits
disp=' '.join(re.sub(r'\D','',a.tel)[i:i+2] for i in range(0,10,2)) if len(re.sub(r'\D','',a.tel))==10 else a.tel
rep=[('0X XX XX XX XX',disp),('+33XXXXXXXXX',intl)]
if a.email: rep.append(('contact@vbcouverturemayenne.fr',a.email))
if a.domaine: rep.append(('https://www.vbcouverturemayenne.fr',a.domaine.rstrip('/')))
n=0
for dp,_,fs in os.walk(root):
    for f in fs:
        if f.endswith(('.html','.xml','.txt','.json')) and f!='renseigner-coordonnees.py':
            p=os.path.join(dp,f); s=open(p,encoding='utf-8').read(); o=s
            for x,y in rep: s=s.replace(x,y)
            if s!=o: open(p,'w',encoding='utf-8').write(s); n+=1
print(n,'fichiers mis à jour')
