# -*- coding: utf-8 -*-
"""
ops/reading/build_printable_kit.py
-----------------------------------
Factoría determinista del Kit Imprimible Comercial para Lector Arcade (Hito R.11).
Genera de manera reproducible bajo SDD:
  1. 01_Flashcards_Recortables_Silabas_y_Phonics.pdf (PyMuPDF - 16 págs A4, 120 tarjetas).
  2. 02_Cuaderno_Trabajo_Lectoescritura_6_Niveles.pdf (PyMuPDF - 16 págs A4).
  3. 03_Tracker_Fluidez_Lectora_Aula_y_Familia.xlsx (openpyxl - 4 hojas con fórmulas de fluidez).
  4. LEEME_GUIA_USO_FAMILIAS_Y_COLEGIOS.md y SHA256SUMS.txt.
  5. Empaquetado en packages/reading/Kit_Imprimible_Lector_Arcade_Dual.zip y
     sincronización con packages/00_DISTRIBUCION_LEMONSQUEEZY/.
"""

from __future__ import annotations

import os
import sys
import shutil
import zipfile
import hashlib
from pathlib import Path
from typing import List, Tuple, Dict, Any

import fitz  # PyMuPDF
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

PACKAGES_READING_DIR = ROOT_DIR / "packages" / "reading"
LEMON_DIST_DIR = ROOT_DIR / "packages" / "00_DISTRIBUCION_LEMONSQUEEZY"

FLASHCARDS_PDF_PATH = PACKAGES_READING_DIR / "01_Flashcards_Recortables_Silabas_y_Phonics.pdf"
WORKBOOK_PDF_PATH = PACKAGES_READING_DIR / "02_Cuaderno_Trabajo_Lectoescritura_6_Niveles.pdf"
TRACKER_XLSX_PATH = PACKAGES_READING_DIR / "03_Tracker_Fluidez_Lectora_Aula_y_Familia.xlsx"
README_MD_PATH = PACKAGES_READING_DIR / "LEEME_GUIA_USO_FAMILIAS_Y_COLEGIOS.md"
SHA256_PATH = PACKAGES_READING_DIR / "SHA256SUMS.txt"
ZIP_PATH = PACKAGES_READING_DIR / "Kit_Imprimible_Lector_Arcade_Dual.zip"
LEMON_ZIP_PATH = LEMON_DIST_DIR / "Kit_Imprimible_Lector_Arcade_Dual.zip"


def compute_sha256(file_path: Path) -> str:
    """Calcula el hash SHA-256 de un archivo binario."""
    hasher = hashlib.sha256()
    with open(file_path, "rb") as f:
        while chunk := f.read(65536):
            hasher.update(chunk)
    return hasher.hexdigest()


# ==============================================================================
# DATOS CANÓNICOS DE LAS 120 FLASHCARDS (60 ES + 60 EN)
# ==============================================================================

FLASHCARDS_DATA_ES: List[Dict[str, str]] = [
    # 001 - 020: Letras y Fonemas Iniciales (L1)
    {"num": "CARD #001", "level": "ES · L1 FONEMA", "word": "A", "syl": "[ A ]", "sample": "Avión / Amor"},
    {"num": "CARD #002", "level": "ES · L1 FONEMA", "word": "E", "syl": "[ E ]", "sample": "Estrella / Elefante"},
    {"num": "CARD #003", "level": "ES · L1 FONEMA", "word": "I", "syl": "[ I ]", "sample": "Isla / Imán"},
    {"num": "CARD #004", "level": "ES · L1 FONEMA", "word": "O", "syl": "[ O ]", "sample": "Oso / Ojo"},
    {"num": "CARD #005", "level": "ES · L1 FONEMA", "word": "U", "syl": "[ U ]", "sample": "Uva / Unicornio"},
    {"num": "CARD #006", "level": "ES · L1 FONEMA", "word": "M", "syl": "[ M ]", "sample": "Manzana / Mamá"},
    {"num": "CARD #007", "level": "ES · L1 FONEMA", "word": "P", "syl": "[ P ]", "sample": "Pato / Papá"},
    {"num": "CARD #008", "level": "ES · L1 FONEMA", "word": "L", "syl": "[ L ]", "sample": "Luna / León"},
    {"num": "CARD #009", "level": "ES · L1 FONEMA", "word": "S", "syl": "[ S ]", "sample": "Sol / Sapo"},
    {"num": "CARD #010", "level": "ES · L1 FONEMA", "word": "T", "syl": "[ T ]", "sample": "Taza / Tomate"},
    {"num": "CARD #011", "level": "ES · L1 FONEMA", "word": "D", "syl": "[ D ]", "sample": "Dado / Diente"},
    {"num": "CARD #012", "level": "ES · L1 FONEMA", "word": "N", "syl": "[ N ]", "sample": "Nido / Nube"},
    {"num": "CARD #013", "level": "ES · L1 FONEMA", "word": "F", "syl": "[ F ]", "sample": "Foca / Fuego"},
    {"num": "CARD #014", "level": "ES · L1 FONEMA", "word": "C", "syl": "[ C ]", "sample": "Casa / Cama"},
    {"num": "CARD #015", "level": "ES · L1 FONEMA", "word": "B", "syl": "[ B ]", "sample": "Barco / Bola"},
    {"num": "CARD #016", "level": "ES · L1 FONEMA", "word": "V", "syl": "[ V ]", "sample": "Vela / Vaso"},
    {"num": "CARD #017", "level": "ES · L1 FONEMA", "word": "R", "syl": "[ R ]", "sample": "Rana / Rosa"},
    {"num": "CARD #018", "level": "ES · L1 FONEMA", "word": "G", "syl": "[ G ]", "sample": "Gato / Gorra"},
    {"num": "CARD #019", "level": "ES · L1 FONEMA", "word": "J", "syl": "[ J ]", "sample": "Jarra / Jirafa"},
    {"num": "CARD #020", "level": "ES · L1 FONEMA", "word": "Ñ", "syl": "[ Ñ ]", "sample": "Ñandú / Piña"},
    # 021 - 040: Sílabas Directas Básicas (L1/L2)
    {"num": "CARD #021", "level": "ES · L1 SÍLABA", "word": "MA", "syl": "[ MA ]", "sample": "Mano / Mapa"},
    {"num": "CARD #022", "level": "ES · L1 SÍLABA", "word": "ME", "syl": "[ ME ]", "sample": "Mesa / Melón"},
    {"num": "CARD #023", "level": "ES · L1 SÍLABA", "word": "MI", "syl": "[ MI ]", "sample": "Miel / Mina"},
    {"num": "CARD #024", "level": "ES · L1 SÍLABA", "word": "MO", "syl": "[ MO ]", "sample": "Mono / Moto"},
    {"num": "CARD #025", "level": "ES · L1 SÍLABA", "word": "MU", "syl": "[ MU ]", "sample": "Muro / Música"},
    {"num": "CARD #026", "level": "ES · L1 SÍLABA", "word": "PA", "syl": "[ PA ]", "sample": "Pala / Pato"},
    {"num": "CARD #027", "level": "ES · L1 SÍLABA", "word": "PE", "syl": "[ PE ]", "sample": "Pera / Pelota"},
    {"num": "CARD #028", "level": "ES · L1 SÍLABA", "word": "PI", "syl": "[ PI ]", "sample": "Pino / Piña"},
    {"num": "CARD #029", "level": "ES · L1 SÍLABA", "word": "PO", "syl": "[ PO ]", "sample": "Pollo / Pozo"},
    {"num": "CARD #030", "level": "ES · L1 SÍLABA", "word": "PU", "syl": "[ PU ]", "sample": "Puente / Puma"},
    {"num": "CARD #031", "level": "ES · L1 SÍLABA", "word": "LA", "syl": "[ LA ]", "sample": "Lana / Lago"},
    {"num": "CARD #032", "level": "ES · L1 SÍLABA", "word": "LE", "syl": "[ LE ]", "sample": "León / Leche"},
    {"num": "CARD #033", "level": "ES · L1 SÍLABA", "word": "LI", "syl": "[ LI ]", "sample": "Limón / Libro"},
    {"num": "CARD #034", "level": "ES · L1 SÍLABA", "word": "LO", "syl": "[ LO ]", "sample": "Lobo / Loro"},
    {"num": "CARD #035", "level": "ES · L1 SÍLABA", "word": "LU", "syl": "[ LU ]", "sample": "Luna / Luz"},
    {"num": "CARD #036", "level": "ES · L1 SÍLABA", "word": "SA", "syl": "[ SA ]", "sample": "Sapo / Sala"},
    {"num": "CARD #037", "level": "ES · L1 SÍLABA", "word": "SE", "syl": "[ SE ]", "sample": "Seta / Sello"},
    {"num": "CARD #038", "level": "ES · L1 SÍLABA", "word": "SI", "syl": "[ SI ]", "sample": "Silla / Silbato"},
    {"num": "CARD #039", "level": "ES · L1 SÍLABA", "word": "SO", "syl": "[ SO ]", "sample": "Sopa / Sol"},
    {"num": "CARD #040", "level": "ES · L1 SÍLABA", "word": "SU", "syl": "[ SU ]", "sample": "Suma / Suelo"},
    # 041 - 060: Vocabulario Curado L2, L3, L4 (MESA, NIDO, NUDO, VELA, PERA...)
    {"num": "CARD #041", "level": "ES · L2 PALABRA", "word": "MESA", "syl": "[ ME ] - [ SA ]", "sample": "Mueble con tablero"},
    {"num": "CARD #042", "level": "ES · L2 PALABRA", "word": "NIDO", "syl": "[ NI ] - [ DO ]", "sample": "Hogar de aves"},
    {"num": "CARD #043", "level": "ES · L2 PALABRA", "word": "NUDO", "syl": "[ NU ] - [ DO ]", "sample": "Lazo o amarre marinero"},
    {"num": "CARD #044", "level": "ES · L2 PALABRA", "word": "VELA", "syl": "[ VE ] - [ LA ]", "sample": "Luz de cera / Barco"},
    {"num": "CARD #045", "level": "ES · L2 PALABRA", "word": "PERA", "syl": "[ PE ] - [ RA ]", "sample": "Fruta dulce jugosa"},
    {"num": "CARD #046", "level": "ES · L2 PALABRA", "word": "PATO", "syl": "[ PA ] - [ TO ]", "sample": "Ave acuática nadadora"},
    {"num": "CARD #047", "level": "ES · L2 PALABRA", "word": "CASA", "syl": "[ CA ] - [ SA ]", "sample": "Vivienda familiar"},
    {"num": "CARD #048", "level": "ES · L2 PALABRA", "word": "LUNA", "syl": "[ LU ] - [ NA ]", "sample": "Satélite brillante"},
    {"num": "CARD #049", "level": "ES · L2 PALABRA", "word": "SOPA", "syl": "[ SO ] - [ PA ]", "sample": "Caldo caliente nutritivo"},
    {"num": "CARD #050", "level": "ES · L2 PALABRA", "word": "FOCA", "syl": "[ FO ] - [ CA ]", "sample": "Mamífero marino ágil"},
    {"num": "CARD #051", "level": "ES · L2 PALABRA", "word": "BOLA", "syl": "[ BO ] - [ LA ]", "sample": "Esfera para jugar"},
    {"num": "CARD #052", "level": "ES · L2 PALABRA", "word": "GATO", "syl": "[ GA ] - [ TO ]", "sample": "Felino doméstico suave"},
    {"num": "CARD #053", "level": "ES · L2 PALABRA", "word": "PIÑA", "syl": "[ PI ] - [ ÑA ]", "sample": "Fruta tropical sabrosa"},
    {"num": "CARD #054", "level": "ES · L2 PALABRA", "word": "DADO", "syl": "[ DA ] - [ DO ]", "sample": "Cubo con puntos 1 al 6"},
    {"num": "CARD #055", "level": "ES · L2 PALABRA", "word": "TAZA", "syl": "[ TA ] - [ ZA ]", "sample": "Recipiente para beber"},
    {"num": "CARD #056", "level": "ES · L4 COMPLEJA", "word": "ÁRBOL", "syl": "[ ÁR ] - [ BOL ]", "sample": "Sílaba inversa inicial"},
    {"num": "CARD #057", "level": "ES · L4 TRABADA", "word": "PLATO", "syl": "[ PLA ] - [ TO ]", "sample": "Sílaba trabada con PL"},
    {"num": "CARD #058", "level": "ES · L4 TRABADA", "word": "BRAZO", "syl": "[ BRA ] - [ ZO ]", "sample": "Sílaba trabada con BR"},
    {"num": "CARD #059", "level": "ES · L4 INVERSA", "word": "BARCO", "syl": "[ BAR ] - [ CO ]", "sample": "Sílaba inversa con AR"},
    {"num": "CARD #060", "level": "ES · L4 TRABADA", "word": "TREN", "syl": "[ TREN ]", "sample": "Monosílaba trabada TR"},
]

FLASHCARDS_DATA_EN: List[Dict[str, str]] = [
    # 061 - 080: Letters & Phonics Sounds (L1)
    {"num": "CARD #061", "level": "EN · L1 PHONICS", "word": "A", "syl": "[ A /æ/ ]", "sample": "Apple / Ant"},
    {"num": "CARD #062", "level": "EN · L1 PHONICS", "word": "B", "syl": "[ B /b/ ]", "sample": "Ball / Bear"},
    {"num": "CARD #063", "level": "EN · L1 PHONICS", "word": "C", "syl": "[ C /k/ ]", "sample": "Cat / Cup"},
    {"num": "CARD #064", "level": "EN · L1 PHONICS", "word": "D", "syl": "[ D /d/ ]", "sample": "Dog / Duck"},
    {"num": "CARD #065", "level": "EN · L1 PHONICS", "word": "E", "syl": "[ E /e/ ]", "sample": "Egg / Elephant"},
    {"num": "CARD #066", "level": "EN · L1 PHONICS", "word": "F", "syl": "[ F /f/ ]", "sample": "Fish / Frog"},
    {"num": "CARD #067", "level": "EN · L1 PHONICS", "word": "G", "syl": "[ G /g/ ]", "sample": "Goat / Girl"},
    {"num": "CARD #068", "level": "EN · L1 PHONICS", "word": "H", "syl": "[ H /h/ ]", "sample": "Hat / House"},
    {"num": "CARD #069", "level": "EN · L1 PHONICS", "word": "I", "syl": "[ I /ɪ/ ]", "sample": "Igloo / Ink"},
    {"num": "CARD #070", "level": "EN · L1 PHONICS", "word": "J", "syl": "[ J /dʒ/ ]", "sample": "Jam / Jug"},
    {"num": "CARD #071", "level": "EN · L1 PHONICS", "word": "K", "syl": "[ K /k/ ]", "sample": "Kite / King"},
    {"num": "CARD #072", "level": "EN · L1 PHONICS", "word": "L", "syl": "[ L /l/ ]", "sample": "Lion / Lamp"},
    {"num": "CARD #073", "level": "EN · L1 PHONICS", "word": "M", "syl": "[ M /m/ ]", "sample": "Moon / Milk"},
    {"num": "CARD #074", "level": "EN · L1 PHONICS", "word": "N", "syl": "[ N /n/ ]", "sample": "Nest / Nut"},
    {"num": "CARD #075", "level": "EN · L1 PHONICS", "word": "O", "syl": "[ O /ɒ/ ]", "sample": "Octopus / Orange"},
    {"num": "CARD #076", "level": "EN · L1 PHONICS", "word": "P", "syl": "[ P /p/ ]", "sample": "Pig / Pen"},
    {"num": "CARD #077", "level": "EN · L1 PHONICS", "word": "R", "syl": "[ R /r/ ]", "sample": "Ring / Red"},
    {"num": "CARD #078", "level": "EN · L1 PHONICS", "word": "S", "syl": "[ S /s/ ]", "sample": "Sun / Star"},
    {"num": "CARD #079", "level": "EN · L1 PHONICS", "word": "T", "syl": "[ T /t/ ]", "sample": "Tree / Top"},
    {"num": "CARD #080", "level": "EN · L1 PHONICS", "word": "U", "syl": "[ U /ʌ/ ]", "sample": "Umbrella / Up"},
    # 081 - 100: CVC Word Families & Blends/Digraphs (L1/L4)
    {"num": "CARD #081", "level": "EN · L1 RIME", "word": "-AT", "syl": "[ AT ]", "sample": "Cat, Bat, Hat"},
    {"num": "CARD #082", "level": "EN · L1 RIME", "word": "-AN", "syl": "[ AN ]", "sample": "Pan, Man, Van"},
    {"num": "CARD #083", "level": "EN · L1 RIME", "word": "-OG", "syl": "[ OG ]", "sample": "Dog, Fog, Log"},
    {"num": "CARD #084", "level": "EN · L1 RIME", "word": "-ET", "syl": "[ ET ]", "sample": "Net, Pet, Wet"},
    {"num": "CARD #085", "level": "EN · L1 RIME", "word": "-IN", "syl": "[ IN ]", "sample": "Pin, Tin, Win"},
    {"num": "CARD #086", "level": "EN · L1 RIME", "word": "-OP", "syl": "[ OP ]", "sample": "Hop, Mop, Top"},
    {"num": "CARD #087", "level": "EN · L1 RIME", "word": "-UG", "syl": "[ UG ]", "sample": "Bug, Hug, Rug"},
    {"num": "CARD #088", "level": "EN · L1 RIME", "word": "-AP", "syl": "[ AP ]", "sample": "Cap, Map, Tap"},
    {"num": "CARD #089", "level": "EN · L1 RIME", "word": "-ED", "syl": "[ ED ]", "sample": "Bed, Red, Fed"},
    {"num": "CARD #090", "level": "EN · L1 RIME", "word": "-IP", "syl": "[ IP ]", "sample": "Lip, Tip, Zip"},
    {"num": "CARD #091", "level": "EN · L4 BLEND", "word": "BL", "syl": "[ BL ]", "sample": "Blue, Black"},
    {"num": "CARD #092", "level": "EN · L4 BLEND", "word": "CL", "syl": "[ CL ]", "sample": "Clap, Clock"},
    {"num": "CARD #093", "level": "EN · L4 BLEND", "word": "FL", "syl": "[ FL ]", "sample": "Flag, Fly"},
    {"num": "CARD #094", "level": "EN · L4 BLEND", "word": "GL", "syl": "[ GL ]", "sample": "Glad, Glass"},
    {"num": "CARD #095", "level": "EN · L4 BLEND", "word": "PL", "syl": "[ PL ]", "sample": "Play, Plum"},
    {"num": "CARD #096", "level": "EN · L4 BLEND", "word": "BR", "syl": "[ BR ]", "sample": "Brave, Brown"},
    {"num": "CARD #097", "level": "EN · L4 BLEND", "word": "CR", "syl": "[ CR ]", "sample": "Crab, Cry"},
    {"num": "CARD #098", "level": "EN · L4 BLEND", "word": "DR", "syl": "[ DR ]", "sample": "Drum, Drop"},
    {"num": "CARD #099", "level": "EN · L4 DIGRAPH", "word": "CH", "syl": "[ CH ]", "sample": "Chip, Chair"},
    {"num": "CARD #100", "level": "EN · L4 DIGRAPH", "word": "SH", "syl": "[ SH ]", "sample": "Ship, Shop"},
    # 101 - 120: Curated English Vocabulary (L2, L3, L4)
    {"num": "CARD #101", "level": "EN · L2 CVC", "word": "CAT", "syl": "[ C - A - T ]", "sample": "Playful furry pet"},
    {"num": "CARD #102", "level": "EN · L2 CVC", "word": "DOG", "syl": "[ D - O - G ]", "sample": "Friendly barking friend"},
    {"num": "CARD #103", "level": "EN · L2 CVC", "word": "SUN", "syl": "[ S - U - N ]", "sample": "Warm shining star"},
    {"num": "CARD #104", "level": "EN · L2 CVC", "word": "PIG", "syl": "[ P - I - G ]", "sample": "Farm animal with curly tail"},
    {"num": "CARD #105", "level": "EN · L2 CVC", "word": "FOX", "syl": "[ F - O - X ]", "sample": "Clever wild animal"},
    {"num": "CARD #106", "level": "EN · L2 CVC", "word": "BAT", "syl": "[ B - A - T ]", "sample": "Flying nocturnal animal"},
    {"num": "CARD #107", "level": "EN · L2 CVC", "word": "CUP", "syl": "[ C - U - P ]", "sample": "Vessel for warm tea"},
    {"num": "CARD #108", "level": "EN · L2 CVC", "word": "BUS", "syl": "[ B - U - S ]", "sample": "Large school vehicle"},
    {"num": "CARD #109", "level": "EN · L2 CVC", "word": "HAT", "syl": "[ H - A - T ]", "sample": "Headwear for sunny days"},
    {"num": "CARD #110", "level": "EN · L2 CVC", "word": "BED", "syl": "[ B - E - D ]", "sample": "Soft place to sleep"},
    {"num": "CARD #111", "level": "EN · L2 BLEND", "word": "NEST", "syl": "[ N - E - S - T ]", "sample": "Twig home for eggs"},
    {"num": "CARD #112", "level": "EN · L2 BLEND", "word": "FROG", "syl": "[ F - R - O - G ]", "sample": "Green jumping pond animal"},
    {"num": "CARD #113", "level": "EN · L2 DIGRAPH", "word": "SHIP", "syl": "[ S - H - I - P ]", "sample": "Big vessel on the ocean"},
    {"num": "CARD #114", "level": "EN · L2 DIGRAPH", "word": "DUCK", "syl": "[ D - U - C - K ]", "sample": "Swimming pond bird"},
    {"num": "CARD #115", "level": "EN · L2 DOUBLE", "word": "BELL", "syl": "[ B - E - L - L ]", "sample": "Ringing school chime"},
    {"num": "CARD #116", "level": "EN · L4 DIGRAPH", "word": "ROCK", "syl": "[ R - O - C - K ]", "sample": "Hard stone on the ground"},
    {"num": "CARD #117", "level": "EN · L4 VOWEL", "word": "TREE", "syl": "[ T - R - E - E ]", "sample": "Tall plant with green leaves"},
    {"num": "CARD #118", "level": "EN · L4 BLEND", "word": "DRUM", "syl": "[ D - R - U - M ]", "sample": "Rhythmic musical instrument"},
    {"num": "CARD #119", "level": "EN · L4 BLEND", "word": "CRAB", "syl": "[ C - R - A - B ]", "sample": "Seashore creature with claws"},
    {"num": "CARD #120", "level": "EN · L4 BLEND", "word": "STAR", "syl": "[ S - T - A - R ]", "sample": "Twinkling light in night sky"},
]

ALL_FLASHCARDS = FLASHCARDS_DATA_ES + FLASHCARDS_DATA_EN


# ==============================================================================
# 1. GENERADOR DE FLASHCARDS PDF (16 Páginas A4)
# ==============================================================================

def build_flashcards_pdf(output_path: Path = FLASHCARDS_PDF_PATH) -> Path:
    """Genera 01_Flashcards_Recortables_Silabas_y_Phonics.pdf con 16 páginas A4 y 120 tarjetas."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = fitz.open()

    PAGE_W = 595.28
    PAGE_H = 841.89

    # --------------------------------------------------------------------------
    # PÁGINA 1: PORTADA EJECUTIVA E INSTRUCCIONES DE CORTE
    # --------------------------------------------------------------------------
    p1 = doc.new_page(width=PAGE_W, height=PAGE_H)
    # Fondo elegante oscuro
    p1.draw_rect(fitz.Rect(0, 0, PAGE_W, PAGE_H), color=(0.07, 0.10, 0.17), fill=(0.07, 0.10, 0.17))
    # Acento superior
    p1.draw_rect(fitz.Rect(45, 55, PAGE_W - 45, 59), color=(0.06, 0.73, 0.51), fill=(0.06, 0.73, 0.51))

    p1.insert_text(fitz.Point(45, 95), "DATALARIA EDTECH · APRENDIZAJE LECTOR LÚDICO", fontsize=11, fontname="hebo", color=(0.22, 0.74, 0.97))
    p1.insert_text(fitz.Point(45, 140), "120 FLASHCARDS RECORTABLES", fontsize=28, fontname="hebo", color=(0.97, 0.98, 0.99))
    p1.insert_text(fitz.Point(45, 175), "Silabario Progresivo (ES) & Synthetic Phonics (EN)", fontsize=16, fontname="helv", color=(0.96, 0.62, 0.04))

    desc_lines = [
        "Material manipulativo bilingüe de alta resolución diseñado para el trabajo de la conciencia fonológica,",
        "la decodificación grafema-fonema y la fluidez lectora en casa o en el aula escolar.",
        "",
        "Estructura del Paquete Manipulativo:",
        "  • 60 Tarjetas en Español (CARD #001 a #060): Fonemas, sílabas directas/inversas/trabadas y léxico curado.",
        "  • 60 Tarjetas en Inglés (CARD #061 a #120): Phonics sounds, rimas CVC, consonant blends y digraphs.",
        "  • Formato 2x4 (8 tarjetas por página A4): Líneas de corte punteadas para tijeras o guillotina.",
        "  • Pauta Caligráfica Inferior: Espacio para trazado a lápiz de grafemas y división silábica.",
    ]
    y_text = 225
    for line in desc_lines:
        p1.insert_text(fitz.Point(45, y_text), line, fontsize=11, fontname="hebo" if line.startswith("Estructura") else "helv", color=(0.88, 0.91, 0.94))
        y_text += 20

    # Cuadro de Instrucciones Prácticas
    inst_box = fitz.Rect(45, 410, PAGE_W - 45, 740)
    p1.draw_rect(inst_box, color=(0.14, 0.20, 0.33), fill=(0.10, 0.14, 0.24), width=1.5)
    p1.insert_text(fitz.Point(65, 445), "INSTRUCCIONES DE IMPRESIÓN Y RECOMENDACIONES DIDÁCTICAS", fontsize=13, fontname="hebo", color=(0.22, 0.74, 0.97))

    tips = [
        "1. Impresión en Papel Grueso: Se recomienda imprimir a doble cara o en cartulina de 180 g - 250 g.",
        "2. Recorte Guiado: Sigue las líneas discontinuas exteriores para obtener tarjetas homogéneas de 9x12 cm.",
        "3. Plastificado Opcional: El plastificado permite reutilizar las tarjetas con rotuladores de pizarra blanca.",
        "4. Dinámica Dual con la App Web: Utiliza estas tarjetas junto con Lector Arcade en https://datalaria.com/apps/reading/",
        "   para escuchar el audio nativo 1.0x y el modo tortuga 0.5x con animación de karaoke silábico.",
        "5. Juego de Lectura Rápida: Cronometra cuántas tarjetas es capaz de leer el alumno en 60 segundos",
        "   para practicar el modo Sprint y registrar los avances en la plantilla Excel del Kit.",
    ]
    yt = 480
    for tip in tips:
        p1.insert_text(fitz.Point(65, yt), tip, fontsize=10, fontname="helv", color=(0.85, 0.88, 0.92))
        yt += 36

    p1.insert_text(fitz.Point(45, 800), "© 2026 Datalaria EdTech · Lector Arcade v1.1 · Uso para Familias y Centros Educativos", fontsize=9, fontname="helv", color=(0.58, 0.64, 0.72))

    # --------------------------------------------------------------------------
    # PÁGINAS 2 A 16: 15 PÁGINAS CON REJILLA 2x4 = 120 FLASHCARDS
    # --------------------------------------------------------------------------
    MARGIN_X = 35.0
    MARGIN_Y = 40.0
    AVAIL_W = PAGE_W - (MARGIN_X * 2)  # 525.28
    AVAIL_H = PAGE_H - (MARGIN_Y * 2)  # 761.89

    COLS = 2
    ROWS = 4
    CARD_W = (AVAIL_W - 14.0) / COLS   # ~ 255.6 pt
    CARD_H = (AVAIL_H - 24.0) / ROWS   # ~ 184.4 pt
    GAP_X = 14.0
    GAP_Y = 8.0

    cards_per_page = COLS * ROWS  # 8
    total_pages = 15

    for page_idx in range(total_pages):
        page = doc.new_page(width=PAGE_W, height=PAGE_H)
        start_card_idx = page_idx * cards_per_page
        end_card_idx = start_card_idx + cards_per_page
        page_cards = ALL_FLASHCARDS[start_card_idx:end_card_idx]

        # Cabecera sutil de página
        page.insert_text(
            fitz.Point(MARGIN_X, 28),
            f"DATALARIA LECTOR ARCADE · FLASHCARDS RECORTABLES (PÁGINA {page_idx + 1} DE {total_pages})",
            fontsize=8,
            fontname="helv",
            color=(0.58, 0.64, 0.72)
        )

        for i, card_info in enumerate(page_cards):
            col = i % COLS
            row = i // COLS

            x0 = MARGIN_X + col * (CARD_W + GAP_X)
            y0 = MARGIN_Y + row * (CARD_H + GAP_Y)
            x1 = x0 + CARD_W
            y1 = y0 + CARD_H
            card_rect = fitz.Rect(x0, y0, x1, y1)

            # Fondo blanco limpio para imprimir
            page.draw_rect(card_rect, color=(0.80, 0.83, 0.88), fill=(1.0, 1.0, 1.0), width=1, dashes="[3 3]")

            # Barra superior de la tarjeta
            page.draw_rect(fitz.Rect(x0, y0, x1, y0 + 26), color=(0.94, 0.96, 0.98), fill=(0.94, 0.96, 0.98))
            page.draw_line(fitz.Point(x0, y0 + 26), fitz.Point(x1, y0 + 26), color=(0.85, 0.88, 0.92))

            # Número de tarjeta
            page.insert_text(fitz.Point(x0 + 10, y0 + 17), card_info["num"], fontsize=9, fontname="hebo", color=(0.35, 0.42, 0.52))
            # Nivel y Tipo
            is_es = card_info["num"] <= "CARD #060"
            badge_color = (0.02, 0.52, 0.78) if is_es else (0.85, 0.35, 0.05)
            badge_w = fitz.get_text_length(card_info["level"], fontname="hebo", fontsize=8)
            page.insert_text(fitz.Point(x1 - badge_w - 10, y0 + 17), card_info["level"], fontsize=8, fontname="hebo", color=badge_color)

            # Contenido Central: Grafema o Palabra Principal
            main_text = card_info["word"]
            font_size = 32 if len(main_text) <= 3 else (26 if len(main_text) <= 5 else 20)
            text_w = fitz.get_text_length(main_text, fontname="hebo", fontsize=font_size)
            center_x = (x0 + x1) / 2
            page.insert_text(fitz.Point(center_x - text_w / 2, y0 + 82), main_text, fontsize=font_size, fontname="hebo", color=(0.07, 0.10, 0.17))

            # Descomposición Silábica / Fonética
            syl_text = card_info["syl"]
            syl_w = fitz.get_text_length(syl_text, fontname="hebo", fontsize=13)
            page.insert_text(fitz.Point(center_x - syl_w / 2, y0 + 112), syl_text, fontsize=13, fontname="hebo", color=(0.02, 0.52, 0.78))

            # Pista contextual o palabra de ejemplo
            sample_text = card_info["sample"]
            sample_w = fitz.get_text_length(sample_text, fontname="helv", fontsize=9)
            page.insert_text(fitz.Point(center_x - sample_w / 2, y0 + 130), sample_text, fontsize=9, fontname="helv", color=(0.45, 0.52, 0.62))

            # Pauta caligráfica inferior Montessori (línea base y techo para trazo a lápiz)
            pauta_y = y1 - 22
            page.draw_line(fitz.Point(x0 + 18, pauta_y - 12), fitz.Point(x1 - 18, pauta_y - 12), color=(0.88, 0.90, 0.94), width=0.8, dashes="[2 2]")
            page.draw_line(fitz.Point(x0 + 18, pauta_y), fitz.Point(x1 - 18, pauta_y), color=(0.75, 0.78, 0.84), width=1.0)
            page.insert_text(fitz.Point(x0 + 10, pauta_y + 12), "✍️ Copia:", fontsize=7, fontname="helv", color=(0.60, 0.65, 0.72))

    doc.save(str(output_path), garbage=4, deflate=True)
    doc.close()
    print(f" -> Flashcards generadas: {output_path} ({output_path.stat().st_size} bytes)")
    return output_path


# ==============================================================================
# 2. GENERADOR DEL CUADERNO DE LECTOESCRITURA PDF (16 Páginas A4)
# ==============================================================================

def build_workbook_pdf(output_path: Path = WORKBOOK_PDF_PATH) -> Path:
    """Genera 02_Cuaderno_Trabajo_Lectoescritura_6_Niveles.pdf con 16 páginas A4 estructuradas."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc = fitz.open()

    PAGE_W = 595.28
    PAGE_H = 841.89

    def draw_wb_header_footer(p: fitz.Page, page_num: int, title: str):
        p.draw_rect(fitz.Rect(40, 35, PAGE_W - 40, 36.5), color=(0.06, 0.73, 0.51), fill=(0.06, 0.73, 0.51))
        p.insert_text(fitz.Point(40, 30), "DATALARIA LECTOR ARCADE · CUADERNO DE LECTOESCRITURA (6 NIVELES)", fontsize=8, fontname="helv", color=(0.45, 0.52, 0.62))
        p.insert_text(fitz.Point(PAGE_W - 140, 30), title, fontsize=8, fontname="hebo", color=(0.06, 0.73, 0.51))

        p.draw_line(fitz.Point(40, PAGE_H - 35), fitz.Point(PAGE_W - 40, PAGE_H - 35), color=(0.85, 0.88, 0.92))
        p.insert_text(fitz.Point(40, PAGE_H - 22), "© Datalaria EdTech · Material Imprimible Bilingüe (ES / EN)", fontsize=8, fontname="helv", color=(0.58, 0.64, 0.72))
        p.insert_text(fitz.Point(PAGE_W - 75, PAGE_H - 22), f"Pág. {page_num} / 16", fontsize=8, fontname="helv", color=(0.45, 0.52, 0.62))

    # PÁGINA 1: PORTADA
    p1 = doc.new_page(width=PAGE_W, height=PAGE_H)
    p1.draw_rect(fitz.Rect(0, 0, PAGE_W, PAGE_H), color=(0.07, 0.10, 0.17), fill=(0.07, 0.10, 0.17))
    p1.draw_rect(fitz.Rect(45, 55, PAGE_W - 45, 59), color=(0.22, 0.74, 0.97), fill=(0.22, 0.74, 0.97))

    p1.insert_text(fitz.Point(45, 110), "DATALARIA EDTECH · CUADERNO OFICIAL DE TRABAJO", fontsize=11, fontname="hebo", color=(0.22, 0.74, 0.97))
    p1.insert_text(fitz.Point(45, 155), "CUADERNO DE LECTOESCRITURA", fontsize=28, fontname="hebo", color=(0.97, 0.98, 0.99))
    p1.insert_text(fitz.Point(45, 190), "6 Niveles Adaptativos de Caligrafía, Comprensión y Fluidez", fontsize=15, fontname="helv", color=(0.96, 0.62, 0.04))

    box = fitz.Rect(45, 240, PAGE_W - 45, 520)
    p1.draw_rect(box, color=(0.14, 0.20, 0.33), fill=(0.10, 0.14, 0.24), width=1.5)

    p1.insert_text(fitz.Point(70, 280), "PROGRAMA DIDÁCTICO INTEGRAL BILINGÜE:", fontsize=13, fontname="hebo", color=(0.22, 0.74, 0.97))
    program = [
        "• Nivel 1: Primeras Letras, Conciencia Fonológica y Trazado de Fonemas (ES / EN).",
        "• Nivel 2: Palabras Bisílabas y Rimas CVC con Apoyo Ilustrado (Mesa, Nido, Nudo...).",
        "• Nivel 3: Letras Faltantes y Escritura Ortográfica con Teclado Visual.",
        "• Nivel 4: Palabras Complejas, Sílabas Inversas, Trabadas y Micro-Comprobaciones.",
        "• Nivel 5: Lectura Cronometrada de Frases de 2 Líneas y Registro de PPM.",
        "• Nivel 6: Mini-Relatos de 3 Líneas con Preguntas Inferenciales de Comprensión.",
        "• Plantilla Imprimible de Vocabulario Semanal (Deberes 'Mis Palabras').",
        "• Diploma Oficial de Honor A4 para Graduación Lectora.",
    ]
    py = 315
    for item in program:
        p1.insert_text(fitz.Point(70, py), item, fontsize=10.5, fontname="helv", color=(0.88, 0.91, 0.94))
        py += 24

    # Cuadro para rellenar datos del alumno
    stud_box = fitz.Rect(45, 560, PAGE_W - 45, 730)
    p1.draw_rect(stud_box, color=(0.22, 0.74, 0.97), fill=(0.12, 0.17, 0.28), width=1.5)
    p1.insert_text(fitz.Point(70, 600), "DATOS DEL ALUMNO / LEARNER PROFILE:", fontsize=12, fontname="hebo", color=(0.96, 0.62, 0.04))
    p1.insert_text(fitz.Point(70, 640), "Nombre del Estudiante: ____________________________________________________", fontsize=11, fontname="helv", color=(0.88, 0.91, 0.94))
    p1.insert_text(fitz.Point(70, 675), "Centro Educativo / Aula: _____________________  Edad / Curso: _______________", fontsize=11, fontname="helv", color=(0.88, 0.91, 0.94))
    p1.insert_text(fitz.Point(70, 710), "Fecha de Inicio: ___________________________  Tutor / Docente: _____________", fontsize=11, fontname="helv", color=(0.88, 0.91, 0.94))

    # PÁGINA 2: GUÍA METODOLÓGICA
    p2 = doc.new_page(width=PAGE_W, height=PAGE_H)
    draw_wb_header_footer(p2, 2, "GUÍA METODOLÓGICA")
    p2.insert_text(fitz.Point(40, 70), "GUÍA METODOLÓGICA PARA FAMILIAS Y DOCENTES", fontsize=16, fontname="hebo", color=(0.07, 0.10, 0.17))

    sections = [
        ("1. Enfoque Pedagógico Dual-Mode (Analógico + Digital)",
         "Este cuaderno complementa la experiencia interactiva de Lector Arcade (https://datalaria.com/apps/reading/). "
         "Mientras la aplicación afianza la velocidad de decodificación y el reconocimiento auditivo inmediato con audio "
         "a 1.0x y modo tortuga a 0.5x, este cuaderno fija la motricidad fina, la memoria ortográfica y la caligrafía a lápiz."),

        ("2. El Método Silábico en Español vs. Synthetic Phonics en Inglés",
         "En español, la progresión silábica directa (M-A -> MA, M-E -> ME) permite formar palabras con rapidez gracias "
         "a la transparencia ortográfica del idioma. En inglés, el enfoque de Synthetic Phonics trabaja primero las rimas "
         "CVC (-at, -an, -og) y familias de palabras cortas, avanzando después hacia consonant blends (bl, cr) y vowel teams."),

        ("3. Cómo Medir y Registrar la Fluidez Lectora Objetiva (PPM / WPM)",
         "En los Niveles 5 y 6, el alumno lee el texto en voz alta. El tutor activa el cronómetro y lo detiene justo cuando "
         "pronuncia la última palabra. Se aplica la fórmula oficial de Lector Arcade:\n"
         "  PPM = (Palabras Leídas / Segundos Empleados) x 60\n"
         "Para garantizar que no se lee sin comprender, cada reto se acompaña de un micro-check. La Fluidez Efectiva pondera:\n"
         "  PPM Efectiva = PPM x (Aciertos / Total Preguntas)"),

        ("4. Rutina Diaria Recomendada de 15 Minutos",
         "  • 5 min: Práctica en la Web App (1 ronda Contrarreloj o Reto Diario).\n"
         "  • 8 min: Actividades de caligrafía y huecos en este cuaderno.\n"
         "  • 2 min: Anotar la puntuación y PPM en la hoja de seguimiento Excel del Kit."),
    ]
    sy = 105
    for stitle, sbody in sections:
        p2.insert_text(fitz.Point(40, sy), stitle, fontsize=11, fontname="hebo", color=(0.02, 0.52, 0.78))
        sy += 16
        for line in sbody.split("\n"):
            p2.insert_text(fitz.Point(40, sy), line, fontsize=9.5, fontname="helv", color=(0.25, 0.30, 0.38))
            sy += 14
        sy += 12

    # PÁGINAS 3 A 14: 12 PÁGINAS DE EJERCICIOS (NIVELES 1 A 6 EN ES Y EN)
    exercises_data = [
        # Pág 3: L1 ES
        {"level": "NIVEL 1 (ES) · PRIMERAS LETRAS Y TRAZADO",
         "intro": "Traza cada letra en la pauta caligráfica y pronuncia su sonido en voz alta:",
         "items": [
             ("M - Manzana", "[ MA - ME - MI - MO - MU ]", "Mi mamá me mima"),
             ("P - Pato", "[ PA - PE - PI - PO - PU ]", "Papá pasa el puente"),
             ("L - Luna", "[ LA - LE - LI - LO - LU ]", "La luna luce limpia"),
             ("S - Sapo", "[ SA - SE - SI - SO - SU ]", "Susi sube la sala"),
         ]},
        # Pág 4: L1 EN
        {"level": "LEVEL 1 (EN) · EARLY PHONICS & LETTER SOUNDS",
         "intro": "Trace each initial phoneme and practice the short vowel sound aloud:",
         "items": [
             ("A - Apple", "[ /æ/ short a ]", "An apple on the mat"),
             ("B - Ball", "[ /b/ voiced labial ]", "Bob has a big ball"),
             ("C - Cat", "[ /k/ hard c ]", "A cat on the red cap"),
             ("D - Dog", "[ /d/ alveolar ]", "Dan digs in the sand"),
         ]},
        # Pág 5: L2 ES
        {"level": "NIVEL 2 (ES) · PALABRAS BISÍLABAS DIRECTAS",
         "intro": "Lee cada palabra, separa sus sílabas con palmadas y cópiala en la pauta Montessori:",
         "items": [
             ("MESA", "ME - SA (2 sílabas)", "La mesa de madera"),
             ("NIDO", "NI - DO (2 sílabas)", "El nido del árbol"),
             ("NUDO", "NU - DO (2 sílabas)", "Un nudo marinero"),
             ("VELA", "VE - LA (2 sílabas)", "La vela ilumina"),
         ]},
        # Pág 6: L2 EN
        {"level": "LEVEL 2 (EN) · CVC WORD FAMILIES",
         "intro": "Read each CVC word, blend onset and rime, and write on the handwriting line:",
         "items": [
             ("CAT", "C - AT (Rime -at)", "The cat has a hat"),
             ("DOG", "D - OG (Rime -og)", "The dog saw a frog"),
             ("SUN", "S - UN (Rime -un)", "The sun is hot today"),
             ("PIG", "P - IG (Rime -ig)", "A big pig in the mud"),
         ]},
        # Pág 7: L3 ES
        {"level": "NIVEL 3 (ES) · LETRAS FALTANTES Y ORTOGRAFÍA",
         "intro": "Descubre la letra que falta, escríbela en el hueco y vuelve a escribir la palabra completa:",
         "items": [
             ("M _ S A  (Falta la E)", "M E S A", "Completa la letra central de la mesa"),
             ("N _ D O  (Falta la I)", "N I D O", "Completa el nido de los pájaros"),
             ("N _ D O  (Falta la U)", "N U D O", "Completa el nudo de la cuerda"),
             ("V _ L A  (Falta la E)", "V E L A", "Completa la vela encendida"),
         ]},
        # Pág 8: L3 EN
        {"level": "LEVEL 3 (EN) · MISSING LETTERS & ONSET-RIME",
         "intro": "Fill in the missing vowel or consonant, then write the full word correctly:",
         "items": [
             ("C _ T  (Missing A)", "C A T", "Complete the word for the pet"),
             ("D _ G  (Missing O)", "D O G", "Complete the word for the puppy"),
             ("F _ X  (Missing O)", "F O X", "Complete the word for the clever fox"),
             ("N _ S T  (Missing E)", "N E S T", "Complete the word for bird nest"),
         ]},
        # Pág 9: L4 ES
        {"level": "NIVEL 4 (ES) · SÍLABAS TRABADAS E INVERSAS",
         "intro": "Lee con atención las palabras complejas y responde a las micro-comprobaciones:",
         "items": [
             ("ÁRBOL", "Sílaba inversa [ ÁR ]", "¿Qué tiene el árbol?  [ ] Ruedas  [ ] Hojas  [ ] Olas"),
             ("PLATO", "Sílaba trabada [ PLA ]", "¿Para qué sirve el plato?  [ ] Dormir  [ ] Comer  [ ] Correr"),
             ("BRAZO", "Sílaba trabada [ BRA ]", "¿Dónde está el brazo?  [ ] En el pie  [ ] En el cuerpo  [ ] En el cielo"),
             ("BARCO", "Sílaba inversa [ BAR ]", "¿Por dónde viaja el barco?  [ ] Por el mar  [ ] Por el bosque  [ ] Por la luna"),
         ]},
        # Pág 10: L4 EN
        {"level": "LEVEL 4 (EN) · BLENDS, DIGRAPHS & COMPREHENSION",
         "intro": "Practice reading consonant blends and digraphs, then answer the comprehension check:",
         "items": [
             ("ROCK", "Digraph [ -CK ]", "Where is the rock?  [ ] On the road  [ ] In the cloud  [ ] In milk"),
             ("TREE", "Vowel team [ -EE ]", "What grows on a tree?  [ ] Apples  [ ] Books  [ ] Clocks"),
             ("DRUM", "Consonant blend [ DR- ]", "What does a drum make?  [ ] Music  [ ] Soup  [ ] Snow"),
             ("SHIP", "Digraph [ SH- ]", "Where does the ship sail?  [ ] On water  [ ] On grass  [ ] In trees"),
         ]},
        # Pág 11: L5 ES
        {"level": "NIVEL 5 (ES) · FRASES Y LECTURA CONTRARRELOJ",
         "intro": "Cronometra el tiempo que tardas en leer cada frase sin equivocarte:",
         "items": [
             ("Frase 1 (11 palabras):",
              "El león dorado camina tranquilo por la hierba verde del campo.",
              "[ Tiempo: ___ s ] [ Fluidez: ___ PPM ] | Pregunta: ¿De qué color es el león? [ ] Azul  [ ] Dorado  [ ] Gris"),
             ("Frase 2 (12 palabras):",
              "La niña pequeña guarda su libro de aventuras dentro de la mochila azul.",
              "[ Tiempo: ___ s ] [ Fluidez: ___ PPM ] | Pregunta: ¿Qué guarda la niña? [ ] Manzanas  [ ] Un libro  [ ] Un zapato"),
         ]},
        # Pág 12: L5 EN
        {"level": "LEVEL 5 (EN) · 2-LINE SENTENCES & WPM TIMING",
         "intro": "Time your reading speed in seconds and calculate your WPM fluency score:",
         "items": [
             ("Sentence 1 (12 words):",
              "The friendly brown puppy ran quickly across the green park to fetch the ball.",
              "[ Time: ___ s ] [ Fluency: ___ WPM ] | Check: What did the puppy fetch? [ ] The ball  [ ] A cat  [ ] A rock"),
             ("Sentence 2 (12 words):",
              "Seven shining stars twinkled brightly above the quiet forest during the peaceful night.",
              "[ Time: ___ s ] [ Fluency: ___ WPM ] | Check: Where were the stars? [ ] In the river  [ ] In the sky  [ ] Under grass"),
         ]},
        # Pág 13: L6 ES
        {"level": "NIVEL 6 (ES) · MINI-RELATO Y COMPRENSIÓN INFERENCIAL",
         "intro": "Lee el mini-relato completo, para el cronómetro al terminar y contesta la pregunta clave:",
         "items": [
             ("Mini-Relato: 'El Secreto del Barco' (26 palabras)",
              "El zorro vio un nudo firme en la soga vieja del barco marinero. Intentó desatar el lazo con cuidado, pero el perro guardián ladró muy fuerte. El zorro escapó veloz.",
              "[ Tiempo: _____ s ]  [ Palabras: 26 ]  [ Fluidez Calculada: _____ PPM ]\n"
              "Micro-Check Inferencial: ¿Por qué escapó el zorro?\n"
              "  [  ] Porque tenía sueño y se fue a descansar.\n"
              "  [  ] Porque el perro guardián ladró y lo asustó.\n"
              "  [  ] Porque el barco zarpó mar adentro."),
         ]},
        # Pág 14: L6 EN
        {"level": "LEVEL 6 (EN) · NARRATIVE PASSAGE & FLUENCY CHALLENGE",
         "intro": "Read the short narrative passage, freeze the timer on the last word, and test comprehension:",
         "items": [
             ("Short Story: 'The Nest on the Oak' (28 words)",
              "A little grey bird built a warm nest high in the old oak tree. The gentle summer breeze shook the green leaves, keeping the three tiny blue eggs safe and warm.",
              "[ Time: _____ s ]  [ Words: 28 ]  [ Computed Fluency: _____ WPM ]\n"
              "Reading Comprehension Question: What was the mother bird protecting?\n"
              "  [  ] Three small blue eggs in the nest.\n"
              "  [  ] Fresh sweet berries on the ground.\n"
              "  [  ] A shiny key hidden in the trunk."),
         ]},
    ]

    for p_num, ex_data in enumerate(exercises_data, start=3):
        p = doc.new_page(width=PAGE_W, height=PAGE_H)
        draw_wb_header_footer(p, p_num, ex_data["level"][:32])

        p.insert_text(fitz.Point(40, 70), ex_data["level"], fontsize=13, fontname="hebo", color=(0.02, 0.52, 0.78))
        p.insert_text(fitz.Point(40, 90), ex_data["intro"], fontsize=9.5, fontname="helv", color=(0.35, 0.42, 0.52))

        ey = 120
        for item in ex_data["items"]:
            t1, t2, t3 = item
            card_box = fitz.Rect(40, ey, PAGE_W - 40, ey + 130 if len(ex_data["items"]) == 4 else ey + 250)
            p.draw_rect(card_box, color=(0.85, 0.88, 0.92), fill=(0.98, 0.99, 1.0), width=1)

            p.insert_text(fitz.Point(55, ey + 24), t1, fontsize=12, fontname="hebo", color=(0.07, 0.10, 0.17))
            p.insert_text(fitz.Point(55, ey + 44), t2, fontsize=10, fontname="hebo", color=(0.06, 0.73, 0.51))

            # Líneas de pauta
            py = ey + 75
            for l_idx, line_str in enumerate(t3.split("\n")):
                p.insert_text(fitz.Point(55, py + (l_idx * 16)), line_str, fontsize=9.5, fontname="helv", color=(0.25, 0.30, 0.38))

            # Pauta caligráfica inferior
            bot_y = card_box.y1 - 20
            p.draw_line(fitz.Point(55, bot_y - 10), fitz.Point(PAGE_W - 55, bot_y - 10), color=(0.88, 0.90, 0.94), width=0.8, dashes="[2 2]")
            p.draw_line(fitz.Point(55, bot_y), fitz.Point(PAGE_W - 55, bot_y), color=(0.75, 0.78, 0.84), width=1.0)

            ey = card_box.y1 + 18

    # PÁGINA 15: PLANTILLA DEBERES "MIS PALABRAS DE LA SEMANA"
    p15 = doc.new_page(width=PAGE_W, height=PAGE_H)
    draw_wb_header_footer(p15, 15, "DEBERES: MIS PALABRAS")
    p15.insert_text(fitz.Point(40, 70), "PLANTILLA IMPRIMIBLE: 'MIS PALABRAS DE LA SEMANA'", fontsize=15, fontname="hebo", color=(0.07, 0.10, 0.17))
    p15.insert_text(fitz.Point(40, 90), "Escribe 10 palabras que quieras reforzar esta semana. Practica su silabeo y caligrafía:", fontsize=9.5, fontname="helv", color=(0.35, 0.42, 0.52))

    box_y = 115
    for box_i in range(1, 11):
        b_rect = fitz.Rect(40, box_y, PAGE_W - 40, box_y + 58)
        p15.draw_rect(b_rect, color=(0.85, 0.88, 0.92), fill=(1.0, 1.0, 1.0), width=1)
        p15.insert_text(fitz.Point(55, box_y + 22), f"Palabra {box_i:02d}: __________________________", fontsize=10, fontname="hebo", color=(0.07, 0.10, 0.17))
        p15.insert_text(fitz.Point(340, box_y + 22), "Sílabas: [ ___ ] - [ ___ ] - [ ___ ]", fontsize=9, fontname="helv", color=(0.45, 0.52, 0.62))

        # Pauta
        p15.draw_line(fitz.Point(55, box_y + 44), fitz.Point(PAGE_W - 55, box_y + 44), color=(0.75, 0.78, 0.84), width=1)
        p15.draw_line(fitz.Point(55, box_y + 36), fitz.Point(PAGE_W - 55, box_y + 36), color=(0.88, 0.90, 0.94), width=0.8, dashes="[2 2]")
        box_y += 66

    # PÁGINA 16: DIPLOMA OFICIAL A4
    p16 = doc.new_page(width=PAGE_W, height=PAGE_H)
    # Marco exterior dorado
    p16.draw_rect(fitz.Rect(25, 25, PAGE_W - 25, PAGE_H - 25), color=(0.96, 0.62, 0.04), width=4)
    p16.draw_rect(fitz.Rect(32, 32, PAGE_W - 32, PAGE_H - 32), color=(0.07, 0.10, 0.17), width=1.5, dashes="[4 2]")

    p16.insert_text(fitz.Point(145, 120), "DATALARIA EDTECH · PROGRAMA DE FLUIDEZ LECTORA", fontsize=10, fontname="hebo", color=(0.02, 0.52, 0.78))
    p16.insert_text(fitz.Point(120, 175), "DIPLOMA DE EXCELENCIA LECTORA", fontsize=22, fontname="hebo", color=(0.07, 0.10, 0.17))
    p16.insert_text(fitz.Point(175, 205), "CERTIFICATE OF READING EXCELLENCE", fontsize=13, fontname="helv", color=(0.96, 0.62, 0.04))

    p16.insert_text(fitz.Point(110, 290), "Por la presente se certifica con distinción de honor que:", fontsize=12, fontname="helv", color=(0.35, 0.42, 0.52))

    p16.draw_line(fitz.Point(80, 370), fitz.Point(PAGE_W - 80, 370), color=(0.07, 0.10, 0.17), width=2)
    p16.insert_text(fitz.Point(190, 395), "(Nombre del Alumno / Student Name)", fontsize=9, fontname="helv", color=(0.58, 0.64, 0.72))

    diploma_msg = (
        "Ha superado con éxito los 6 Niveles Adaptativos de Lector Arcade,\n"
        "demostrando sobresaliente conciencia fonológica, precisión en la decodificación silábica\n"
        "y velocidad lectora óptima con comprensión integral demostrada."
    )
    dy = 445
    for dline in diploma_msg.split("\n"):
        p16.insert_text(fitz.Point(80, dy), dline, fontsize=11, fontname="helv", color=(0.20, 0.25, 0.33))
        dy += 22

    # Récord medido
    rec_box = fitz.Rect(120, 530, PAGE_W - 120, 600)
    p16.draw_rect(rec_box, color=(0.06, 0.73, 0.51), fill=(0.94, 0.99, 0.96), width=1.5)
    p16.insert_text(fitz.Point(155, 560), "RÉCORD OFICIAL DE FLUIDEZ ALCANZADO:", fontsize=10, fontname="hebo", color=(0.06, 0.73, 0.51))
    p16.insert_text(fitz.Point(215, 585), "___________  PPM / WPM", fontsize=15, fontname="hebo", color=(0.07, 0.10, 0.17))

    # Firmas
    p16.draw_line(fitz.Point(80, 720), fitz.Point(240, 720), color=(0.35, 0.42, 0.52), width=1)
    p16.insert_text(fitz.Point(100, 740), "Firma del Docente / Tutor", fontsize=9, fontname="helv", color=(0.35, 0.42, 0.52))

    p16.draw_line(fitz.Point(PAGE_W - 240, 720), fitz.Point(PAGE_W - 80, 720), color=(0.35, 0.42, 0.52), width=1)
    p16.insert_text(fitz.Point(PAGE_W - 215, 740), "Firma de la Familia / Sello", fontsize=9, fontname="helv", color=(0.35, 0.42, 0.52))

    p16.insert_text(fitz.Point(235, 795), "Datalaria EdTech · Lector Arcade v1.1", fontsize=8, fontname="helv", color=(0.58, 0.64, 0.72))

    doc.save(str(output_path), garbage=4, deflate=True)
    doc.close()
    print(f" -> Cuaderno generado: {output_path} ({output_path.stat().st_size} bytes)")
    return output_path


# ==============================================================================
# 3. GENERADOR DEL TRACKER EXCEL (openpyxl - 4 Hojas con Fórmulas de Fluidez)
# ==============================================================================

def build_tracker_xlsx(output_path: Path = TRACKER_XLSX_PATH) -> Path:
    """Genera 03_Tracker_Fluidez_Lectora_Aula_y_Familia.xlsx con 4 hojas y fórmulas automáticas."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb = openpyxl.Workbook()
    # Eliminar hoja por defecto
    wb.remove(wb.active)

    # Estilos Corporativos
    header_fill = PatternFill(start_color="12192C", end_color="12192C", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    accent_fill = PatternFill(start_color="F1F5F9", end_color="F1F5F9", fill_type="solid")
    bold_font = Font(name="Calibri", size=11, bold=True)
    title_font = Font(name="Calibri", size=15, bold=True, color="12192C")
    sub_font = Font(name="Calibri", size=10, italic=True, color="64748B")

    thin_border = Border(
        left=Side(style='thin', color='CBD5E1'),
        right=Side(style='thin', color='CBD5E1'),
        top=Side(style='thin', color='CBD5E1'),
        bottom=Side(style='thin', color='CBD5E1')
    )

    # --------------------------------------------------------------------------
    # HOJA 1: 00_INSTRUCCIONES
    # --------------------------------------------------------------------------
    ws0 = wb.create_sheet(title="00_INSTRUCCIONES")
    ws0.views.sheetView[0].showGridLines = True

    ws0["A1"] = "DATALARIA LECTOR ARCADE — TRACKER DE FLUIDEZ LECTORA AULA Y FAMILIA"
    ws0["A1"].font = title_font
    ws0["A2"] = "Guía de uso, baremos pedagógicos de velocidad lectora (PPM) y fórmulas de fluidez efectiva."
    ws0["A2"].font = sub_font

    inst_rows = [
        ("1. Baremos Orientativos de Velocidad Lectora por Edad (PPM):", ""),
        ("Edad 4 - 5 años (Infantil / Pre-K):", "10 - 25 PPM (Reconocimiento fonémico y sílabas directas)"),
        ("Edad 6 - 7 años (1º - 2º Primaria):", "25 - 50 PPM (Decodificación fluida de palabras)"),
        ("Edad 8 - 9 años (3º - 4º Primaria):", "50 - 90 PPM (Frases y lectura comprensiva autónoma)"),
        ("Edad 10 - 11 años (5º - 6º Primaria):", "90 - 140 PPM (Lectura expresiva con micro-checks inferenciales)"),
        ("Adultos / Segundas Lenguas (ESL / ELE):", "140 - 250+ PPM (Velocidad óptima de procesamiento)"),
        ("", ""),
        ("2. Fórmulas Matemáticas Integradas en este Libro:", ""),
        ("PPM Bruta (Palabras Por Minuto):", "=MIN(350, ROUND((Palabras / MAX(0.4, Segundos)) * 60, 0))"),
        ("Fluidez Lectora Efectiva:", "=ROUND(PPM_Bruta * (Precision_Pct / 100), 0)"),
        ("Estrellas de Dominio Pedagógico:", "3★ (>=100 PPM y 90% precisión) · 2★ (>=60 PPM) · 1★ (>=30 PPM)"),
        ("", ""),
        ("3. Estructura de las Hojas de Trabajo:", ""),
        ("• '01_REGISTRO_SESIONES':", "Anota cada partida o sesión de lectura. Calcula PPM y PPM Efectiva al instante."),
        ("• '02_CUADRO_MANDO_AULA':", "Cuadro resumen para 30 alumnos con promedios automáticos de velocidad y estrellas."),
        ("• '03_GENERADOR_MIS_PALABRAS':", "Escribe 10 palabras semanales y genera el enlace directo para Lector Arcade."),
    ]
    for r_idx, (col_a, col_b) in enumerate(inst_rows, start=4):
        ws0.cell(row=r_idx, column=1, value=col_a).font = bold_font if col_a.startswith(("1.", "2.", "3.", "•")) else Font(name="Calibri", size=10)
        ws0.cell(row=r_idx, column=2, value=col_b).font = Font(name="Calibri", size=10, color="0284C7" if "=" in col_b else "1E293B")

    ws0.column_dimensions["A"].width = 44
    ws0.column_dimensions["B"].width = 75

    # --------------------------------------------------------------------------
    # HOJA 2: 01_REGISTRO_SESIONES
    # --------------------------------------------------------------------------
    ws1 = wb.create_sheet(title="01_REGISTRO_SESIONES")
    ws1.views.sheetView[0].showGridLines = True

    headers_1 = [
        "ID_Sesion", "Fecha", "Alumno_Perfil", "Idioma", "Nivel",
        "Modo", "Palabras_Leidas", "Tiempo_Segundos", "Precision_Pct",
        "PPM_Bruta", "PPM_Efectiva"
    ]
    for col_idx, h in enumerate(headers_1, start=1):
        cell = ws1.cell(row=1, column=col_idx, value=h)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border
    ws1.row_dimensions[1].height = 24

    demo_sessions = [
        ("SES-001", "2026-11-01", "Leo García", "ES", "L2", "stopwatch", 12, 10.5, 100),
        ("SES-002", "2026-11-02", "Sofía Martín", "ES", "L3", "normal", 15, 14.0, 93),
        ("SES-003", "2026-11-03", "Lucas Ruiz", "EN", "L2", "stopwatch", 10, 8.2, 100),
        ("SES-004", "2026-11-04", "Emma Smith", "EN", "L5", "stopwatch", 24, 15.0, 95),
        ("SES-005", "2026-11-05", "Leo García", "ES", "L4", "sprint", 30, 22.0, 88),
        ("SES-006", "2026-11-06", "Mateo Díaz", "ES", "L1", "normal", 8, 12.0, 100),
        ("SES-007", "2026-11-07", "Clara Vega", "ES", "L6", "stopwatch", 32, 18.5, 100),
        ("SES-008", "2026-11-08", "Oliver Brown", "EN", "L3", "stopwatch", 14, 11.2, 85),
        ("SES-009", "2026-11-09", "Sofía Martín", "ES", "L5", "stopwatch", 22, 13.0, 100),
        ("SES-010", "2026-11-10", "Emma Smith", "EN", "L6", "stopwatch", 35, 19.0, 92),
    ]

    for r, row_data in enumerate(demo_sessions, start=2):
        for c, val in enumerate(row_data, start=1):
            cell = ws1.cell(row=r, column=c, value=val)
            cell.border = thin_border
            cell.alignment = Alignment(horizontal="center")
            if c in (7, 8, 9):
                cell.alignment = Alignment(horizontal="right")

        # Fórmulas de PPM Bruta y PPM Efectiva
        cell_j = ws1.cell(row=r, column=10, value=f"=MIN(350,ROUND((G{r}/MAX(0.4,H{r}))*60,0))")
        cell_j.border = thin_border
        cell_j.alignment = Alignment(horizontal="right")
        cell_j.font = bold_font

        cell_k = ws1.cell(row=r, column=11, value=f"=ROUND(J{r}*(I{r}/100),0)")
        cell_k.border = thin_border
        cell_k.alignment = Alignment(horizontal="right")
        cell_k.font = Font(name="Calibri", size=11, bold=True, color="047857")

    # Autoajuste de columnas
    for c in range(1, 12):
        ws1.column_dimensions[get_column_letter(c)].width = 16

    # --------------------------------------------------------------------------
    # HOJA 3: 02_CUADRO_MANDO_AULA
    # --------------------------------------------------------------------------
    ws2 = wb.create_sheet(title="02_CUADRO_MANDO_AULA")
    ws2.views.sheetView[0].showGridLines = True

    headers_2 = [
        "ID_Alumno", "Nombre_Alumno", "Nivel_Actual", "Total_Sesiones",
        "PPM_Media", "Precision_Media", "PPM_Maxima", "Estrellas_Dominio"
    ]
    for col_idx, h in enumerate(headers_2, start=1):
        cell = ws2.cell(row=1, column=col_idx, value=h)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = thin_border
    ws2.row_dimensions[1].height = 24

    students = [
        "Leo García", "Sofía Martín", "Lucas Ruiz", "Emma Smith", "Mateo Díaz",
        "Clara Vega", "Oliver Brown", "Hugo Morales", "Mia Johnson", "Daniel López",
        "Valeria Ramos", "Noah Williams", "Elena Castro", "Liam Jones", "Álvaro Sanz",
        "Chloe Davis", "Manuel Ortiz", "Ava Miller", "Pablo Gil", "Sophia Wilson",
        "David Serrano", "James Taylor", "Irene Romero", "Benjamin Anderson", "Carmen Blanco",
        "Lucas Thomas", "Paula Molina", "Henry Jackson", "Alejandro Rubio", "Grace White"
    ]

    for r_idx, s_name in enumerate(students, start=2):
        s_id = f"ALU-{r_idx - 1:03d}"
        s_lvl = f"L{(r_idx % 6) + 1}"

        ws2.cell(row=r_idx, column=1, value=s_id).alignment = Alignment(horizontal="center")
        ws2.cell(row=r_idx, column=2, value=s_name).alignment = Alignment(horizontal="left")
        ws2.cell(row=r_idx, column=3, value=s_lvl).alignment = Alignment(horizontal="center")

        # Fórmulas ligadas a 01_REGISTRO_SESIONES
        ws2.cell(row=r_idx, column=4, value=f"=COUNTIF('01_REGISTRO_SESIONES'!$C$2:$C$100, B{r_idx})").alignment = Alignment(horizontal="right")
        ws2.cell(row=r_idx, column=5, value=f"=IFERROR(ROUND(AVERAGEIF('01_REGISTRO_SESIONES'!$C$2:$C$100, B{r_idx}, '01_REGISTRO_SESIONES'!$J$2:$J$100),0), 0)").alignment = Alignment(horizontal="right")
        ws2.cell(row=r_idx, column=6, value=f"=IFERROR(ROUND(AVERAGEIF('01_REGISTRO_SESIONES'!$C$2:$C$100, B{r_idx}, '01_REGISTRO_SESIONES'!$I$2:$I$100),1), 0)").alignment = Alignment(horizontal="right")
        ws2.cell(row=r_idx, column=7, value=f"=IFERROR(ROUND(MAX(IF('01_REGISTRO_SESIONES'!$C$2:$C$100=B{r_idx}, '01_REGISTRO_SESIONES'!$J$2:$J$100, 0)),0), 0)").alignment = Alignment(horizontal="right")
        ws2.cell(row=r_idx, column=8, value=f'=IF(E{r_idx}>=100,"3★",IF(E{r_idx}>=60,"2★",IF(E{r_idx}>=30,"1★","0★")))').alignment = Alignment(horizontal="center")

        for c_idx in range(1, 9):
            ws2.cell(row=r_idx, column=c_idx).border = thin_border

    ws2.column_dimensions["A"].width = 14
    ws2.column_dimensions["B"].width = 24
    ws2.column_dimensions["C"].width = 14
    ws2.column_dimensions["D"].width = 16
    ws2.column_dimensions["E"].width = 16
    ws2.column_dimensions["F"].width = 18
    ws2.column_dimensions["G"].width = 16
    ws2.column_dimensions["H"].width = 18

    # --------------------------------------------------------------------------
    # HOJA 4: 03_GENERADOR_MIS_PALABRAS
    # --------------------------------------------------------------------------
    ws3 = wb.create_sheet(title="03_GENERADOR_MIS_PALABRAS")
    ws3.views.sheetView[0].showGridLines = True

    ws3["B2"] = "GENERADOR DE ENLACES PARA EL MODO 'MIS PALABRAS' (?words=...)"
    ws3["B2"].font = title_font
    ws3["B3"] = "Escribe hasta 10 palabras en las celdas B6:B15. La fórmula generará automáticamente tu enlace para Lector Arcade."
    ws3["B3"].font = sub_font

    ws3["B5"] = "Palabras de la Semana (Español o Inglés):"
    ws3["B5"].font = bold_font
    ws3["B5"].fill = accent_fill
    ws3["B5"].border = thin_border

    sample_words = ["MESA", "NIDO", "NUDO", "VELA", "PERA", "CASA", "PATO", "LUNA", "SOPA", "FOCA"]
    for i, w in enumerate(sample_words, start=6):
        c = ws3.cell(row=i, column=2, value=w)
        c.border = thin_border
        c.alignment = Alignment(horizontal="center")

    ws3["B17"] = "Enlace Directo Generado (Español):"
    ws3["B17"].font = bold_font
    ws3["B18"] = '="https://datalaria.com/apps/reading/?words="&TEXTJOIN(",",TRUE,B6:B15)&"&lang=es"'
    ws3["B18"].font = Font(name="Calibri", size=10, color="0284C7", underline="single")
    ws3["B18"].border = thin_border

    ws3["B20"] = "Enlace Directo Generado (Inglés):"
    ws3["B20"].font = bold_font
    ws3["B21"] = '="https://datalaria.com/apps/reading/?words="&TEXTJOIN(",",TRUE,B6:B15)&"&lang=en"'
    ws3["B21"].font = Font(name="Calibri", size=10, color="0284C7", underline="single")
    ws3["B21"].border = thin_border

    ws3["B23"] = "Acción Directa en 1 Clic:"
    ws3["B23"].font = bold_font
    ws3["B24"] = '=HYPERLINK(B18, "🚀 Abrir Mis Palabras en Lector Arcade (Web)")'
    ws3["B24"].font = Font(name="Calibri", size=12, bold=True, color="047857")

    ws3.column_dimensions["A"].width = 6
    ws3.column_dimensions["B"].width = 75

    wb.save(str(output_path))
    wb.close()
    print(f" -> Tracker Excel generado: {output_path} ({output_path.stat().st_size} bytes)")
    return output_path


# ==============================================================================
# 4. MANUAL LEEME Y HASHES SHA-256
# ==============================================================================

def build_readme_and_checksums() -> Tuple[Path, Path]:
    """Genera LEEME_GUIA_USO_FAMILIAS_Y_COLEGIOS.md y SHA256SUMS.txt."""
    readme_content = """# Kit Imprimible Lector Arcade (Edición Bilingüe ES / EN)
**Herramientas Manipulativas y de Seguimiento de Fluidez Lectora para Familias y Centros Educativos**  
*Versión: v1.1.0 · Datalaria EdTech (https://datalaria.com/apps/reading/)*

---

## 📦 Contenido del Paquete Digital

Este Kit descargable complementa la aplicación interactiva gratuita **Lector Arcade** con material físico de alta calidad listo para imprimir en casa o en el aula:

1. **`01_Flashcards_Recortables_Silabas_y_Phonics.pdf` (16 páginas A4):**
   - 120 tarjetas bilingües listas para recortar (formato 2x4 por página con línea punteada).
   - **60 Tarjetas en Español (CARD #001 a #060):** Fonemas iniciales, sílabas directas (MA, ME, MI...), sílabas complejas y palabras clave (MESA, NIDO, NUDO, VELA, PERA...).
   - **60 Tarjetas en Inglés (CARD #061 a #120):** Alphabet sounds, rimas CVC (-at, -an, -og...), consonant blends (bl, cr, dr) y digraphs (ch, sh, th).
   - Pauta inferior caligráfica para practicar el trazo a lápiz.

2. **`02_Cuaderno_Trabajo_Lectoescritura_6_Niveles.pdf` (16 páginas A4):**
   - Portada oficial con ficha de alumno.
   - Guía pedagógica con fundamentos del Método Silábico vs. Synthetic Phonics.
   - 12 páginas de actividades graduadas cubriendo los 6 niveles en español e inglés:
     * Trazado de fonemas.
     * Separación silábica.
     * Retos de letras faltantes (M _ S A, N _ D O...).
     * Lecturas cronometradas con casillas de cálculo de PPM.
     * Preguntas inferenciales de micro-check.
   - Plantilla de deberes semanales "Mis Palabras".
   - **Diploma Oficial de Excelencia Lectora A4** para firmar y entregar al estudiante.

3. **`03_Tracker_Fluidez_Lectora_Aula_y_Familia.xlsx` (Libro Excel con 4 hojas):**
   - `00_INSTRUCCIONES`: Baremos orientativos de velocidad lectora por edad (4 a 11 años) y fórmulas explicadas.
   - `01_REGISTRO_SESIONES`: Registro de partidas con cálculo automático de PPM Bruta y PPM Efectiva.
   - `02_CUADRO_MANDO_AULA`: Panel de control para 30 alumnos con promedios y estrellas de dominio (1★ a 3★).
   - `03_GENERADOR_MIS_PALABRAS`: Herramienta para escribir 10 palabras y generar en 1 clic el enlace directo hacia la app web.

---

## 🚀 Cómo Empezar en 3 Pasos

1. **Imprime las Flashcards y el Cuaderno:**
   - Imprime el archivo `01_Flashcards_Recortables...pdf` en cartulina blanca (180g-250g) y recorta por las líneas de puntos.
   - Imprime el cuaderno `02_Cuaderno_Trabajo...pdf` a doble cara o encuadérnalo para el alumno.
2. **Combina con la App Web Lector Arcade:**
   - Abre https://datalaria.com/apps/reading/ desde cualquier tablet, móvil o portátil.
   - Escucha las palabras en velocidad normal (1.0x) o tortuga (0.5x) con karaoke silábico.
3. **Registra los Avances en Excel:**
   - Abre `03_Tracker_Fluidez_Lectora...xlsx` para anotar los tiempos y ver la evolución en PPM de tus alumnos o hijos.

---
© 2026 Datalaria.com · Desarrollado bajo Spec-Driven Development (SDD) Helix
"""
    with open(README_MD_PATH, "w", encoding="utf-8") as f:
        f.write(readme_content)
    print(f" -> Guía README generada: {README_MD_PATH}")

    # Calcular checksums SHA-256 de los 3 archivos principales + README
    files_to_hash = [FLASHCARDS_PDF_PATH, WORKBOOK_PDF_PATH, TRACKER_XLSX_PATH, README_MD_PATH]
    sums_lines = []
    for fp in files_to_hash:
        h = compute_sha256(fp)
        sums_lines.append(f"{h}  {fp.name}")

    with open(SHA256_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(sums_lines) + "\n")
    print(f" -> Checksums guardados: {SHA256_PATH}")

    return README_MD_PATH, SHA256_PATH


# ==============================================================================
# 5. EMPAQUETADOR ZIP DETERMINISTA Y SINCRONIZACIÓN
# ==============================================================================

def package_zip() -> Path:
    """Empaqueta los 5 archivos en el ZIP comercial y sincroniza con Lemon Squeezy."""
    ZIP_PATH.parent.mkdir(parents=True, exist_ok=True)
    LEMON_DIST_DIR.mkdir(parents=True, exist_ok=True)

    files_in_zip = [
        FLASHCARDS_PDF_PATH,
        WORKBOOK_PDF_PATH,
        TRACKER_XLSX_PATH,
        README_MD_PATH,
        SHA256_PATH,
    ]

    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fpath in files_in_zip:
            zf.write(fpath, arcname=fpath.name)

    print(f" -> ZIP comercial generado: {ZIP_PATH} ({ZIP_PATH.stat().st_size} bytes)")

    # Copiar a Lemon Squeezy
    shutil.copy2(ZIP_PATH, LEMON_ZIP_PATH)
    print(f" -> Sincronizado en distribución Lemon Squeezy: {LEMON_ZIP_PATH}")

    return ZIP_PATH


def build_printable_kit():
    """Ejecuta la factoría completa del Kit Imprimible Lector Arcade."""
    print("=" * 80)
    print("INICIANDO FACTORÍA DEL KIT IMPRIMIBLE LECTOR ARCADE (HITO R.11)")
    print("=" * 80)

    build_flashcards_pdf()
    build_workbook_pdf()
    build_tracker_xlsx()
    build_readme_and_checksums()
    package_zip()

    print("=" * 80)
    print("KIT IMPRIMIBLE GENERADO Y EMPAQUETADO EXITOSAMENTE ✅")
    print("=" * 80)


if __name__ == "__main__":
    build_printable_kit()
