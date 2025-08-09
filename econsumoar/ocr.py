import pytesseract
from PIL import Image
import tempfile
import re
import os
from typing import List, Dict
from fastapi import UploadFile


async def process_invoice(file: UploadFile) -> dict:
    """
    Recibe un archivo UploadFile, lo guarda temporalmente,
    extrae texto y devuelve análisis.
    """
    suffix = os.path.splitext(file.filename)[1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    img = Image.open(tmp_path)
    text = pytesseract.image_to_string(img)
    os.unlink(tmp_path)

    total_kwh = extract_kwh(text)
    desglose = extract_items(text)

    return {
        "total_kwh": total_kwh,
        "desglose": desglose,
        "raw_text": text
    }


def extract_kwh(text: str) -> int:
    """
    Busca el consumo más reciente en la tabla de consumos anteriores.
    """
    consumos = re.findall(r"\b\d{3,4}\b", text)
    if consumos:
        return int(consumos[-1])  # último valor
    return 0


def extract_items(text: str) -> List[Dict]:
    """
    Extrae el desglose de conceptos e importes.
    """
    items = []
    pattern = re.compile(
        r"(CARGO FIJO|CONSUMO.*RANGO.*|CARGO TARIFARIO.*|LEY.*|IVA.*)\s+([\d,]+)",
        re.IGNORECASE
    )
    for match in pattern.findall(text):
        concepto = match[0].strip()
        importe_str = match[1].replace(",", ".").strip()
        try:
            importe = float(importe_str)
        except ValueError:
            importe = 0.0
        items.append({"concepto": concepto, "importe": importe})
    return items
