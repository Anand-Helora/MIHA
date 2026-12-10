#!/usr/bin/env python3
"""Affiche les propriétés d'un ou plusieurs contrôles (et leur ligne dans le YAML). Usage : montre.py nom [nom...]"""
import sys, glob, os
APP = os.environ.get('APP', '/home/claude/miha/rounds/T25/app') + '/screens'
noms = sys.argv[1:]
for f in sorted(glob.glob(APP + '/*.yaml')):
    L = open(f, encoding='utf-8').read().split('\n')
    for i, l in enumerate(L):
        s = l.strip()
        if s.startswith('- ') and s[2:].rstrip(':') in noms:
            ind = len(l) - len(l.lstrip())
            j = i + 1
            while j < len(L) and (not L[j].strip() or len(L[j]) - len(L[j].lstrip()) > ind):
                if L[j].strip().startswith('- ') and len(L[j]) - len(L[j].lstrip()) > ind + 4 and 'Children' not in L[j-1]:
                    pass
                j += 1
            print(f'--- {os.path.basename(f)}:{i+1}')
            for k in range(i, min(j, i + int(os.environ.get('MAX', '40')))):
                print(L[k][:220])
