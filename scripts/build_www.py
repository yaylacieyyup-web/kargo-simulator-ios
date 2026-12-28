#!/usr/bin/env python3
"""oyun/index.html (web sürümü) -> www/index.html (iPhone uygulaması).
Uygulama modunu açar (tam ekran, çentik boşlukları), yazı tiplerini www/fonts içinden yükler.
Oyunu değiştirdikten sonra çalıştır: python3 scripts/build_www.py"""
import os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(R, 'oyun', 'index.html'), encoding='utf-8').read()

def sub(pat, rep, flags=0):
    global s
    s2, n = re.subn(pat, rep, s, count=1, flags=flags)
    assert n == 1, 'bulunamadı: ' + pat
    s = s2

sub(r'<html lang="tr">', '<html lang="tr" class="app">')
sub(r'<meta name="viewport"[^>]*>',
    '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no,viewport-fit=cover">')
sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">\s*', '')
sub(r'<link href="https://fonts.googleapis.com/css2[^>]*>', '<link href="fonts/fonts.css" rel="stylesheet">')
s = re.sub(r'<meta name="claude:search"[^>]*>\s*', '', s)
assert 'googleapis' not in s and 'gstatic' not in s, 'internet adresi kaldı'
open(os.path.join(R, 'www', 'index.html'), 'w', encoding='utf-8').write(s)
print('www/index.html hazır (%d KB)' % (len(s.encode()) // 1024))
