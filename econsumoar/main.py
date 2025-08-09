from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from econsumoar.db import get_recommendations
from econsumoar.ocr import process_invoice

app = FastAPI(
    title="EConsumoAR API",
    description="API para analizar facturas de energía y dar recomendaciones",
    version="1.0.0"
)

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    
    return templates.TemplateResponse("index.html", {"request": request, "result": None})


@app.post("/analizar/", response_class=HTMLResponse)
async def analizar_factura_web(request: Request, file: UploadFile = File(...)):
    # Procesar la factura usando tu función (adaptada para asyncccccc)
    resultado = await process_invoice(file)
    recomendaciones = get_recommendations(resultado["total_kwh"])
    resultado["recomendaciones"] = recomendaciones

    return templates.TemplateResponse("index.html", {"request": request, "result": resultado})


@app.post("/analizar/api/")
async def analizar_factura_api(file: UploadFile = File(...)):
  
    resultado = await process_invoice(file)
    recomendaciones = get_recommendations(resultado["total_kwh"])
    resultado["recomendaciones"] = recomendaciones
    return resultado


@app.get("/")
def root():
    return {"message": "EConsumoAR API está funcionando"}
