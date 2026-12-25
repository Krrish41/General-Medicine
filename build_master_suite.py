# -*- coding: utf-8 -*-
"""Builds the General Medicine portal: python build_master_suite.py

This file holds only what is particular to the subject. Everything else is made by portal-core,
which is edited in the bds-vault repository.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BASE, os.path.join(BASE, "portal-core")]

from content.diagrams_data import FLASHCARDS, LAYMAN_ANALOGIES, generate_svg_schematic
from content.interactive_data import CLASSIFICATION_PRESETS, EXAM_RUBRIC_CRITERIA, SPOTTER_HOTSPOTS
from portal_build import Portal, load_topics

# The content files, in the order the topics appear
TOPIC_FILES = """
    gastrointestinal_and_hepato cardiovascular infections_and_endocrine hematology_renal_neuro cheat_sheet
""".split()

# Read aloud in full by the Voice Walk
SPEECH = {
    "HBV": "Hepatitis B Virus", "HCV": "Hepatitis C Virus", "HAV": "Hepatitis A Virus", "HDV": "Hepatitis D Virus", "HEV": "Hepatitis E Virus",
    "HBsAg": "Hepatitis B Surface Antigen", "HBeAg": "Hepatitis B E Antigen", "anti-HBs": "Antibody to Hepatitis B Surface Antigen",
    "anti-HBc": "Antibody to Hepatitis B Core Antigen", "AML": "Acute Myeloid Leukemia", "ALL": "Acute Lymphoblastic Leukemia",
    "CML": "Chronic Myeloid Leukemia", "CLL": "Chronic Lymphocytic Leukemia", "STEMI": "S T Elevation Myocardial Infarction",
    "NSTEMI": "Non S T Elevation Myocardial Infarction", "DKA": "Diabetic Ketoacidosis", "CKD": "Chronic Kidney Disease",
    "ESRD": "End Stage Renal Disease", "VSD": "Ventricular Septal Defect", "ASD": "Atrial Septal Defect", "PDA": "Patent Ductus Arteriosus",
    "TOF": "Tetralogy of Fallot", "BP": "Blood Pressure", "HR": "Heart Rate", "CVP": "Central Venous Pressure", "SVR": "Systemic Vascular Resistance",
    "CO": "Cardiac Output", "IV": "intravenous", "IM": "intramuscular", "PO": "orally", "BD": "twice daily", "TDS": "three times daily",
    "OD": "once daily", "mg/kg": "milligrams per kilogram", "mL/kg": "milliliters per kilogram", "MSN": "M S N",
}

if __name__ == "__main__":
    Portal("medicine", BASE).build(
        load_topics(TOPIC_FILES), "General Medicine", EXAM_RUBRIC_CRITERIA,
        name="Medicine Pro", search="Search conditions, signs, drugs",
        analogies=LAYMAN_ANALOGIES, flashcards=FLASHCARDS, presets=CLASSIFICATION_PRESETS, diagram=generate_svg_schematic,
        spotters=SPOTTER_HOTSPOTS, speech=SPEECH.items(),
    )
