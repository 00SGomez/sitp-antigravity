from fastapi import APIRouter

router = APIRouter()

@router.get("/rutas")
def obtener_rutas():
    return {
        "8-1": {"lat":4.6273, "lon":-74.1568},
        "8-2": {"lat":4.6290, "lon":-74.1587},
        "8-5": {"lat":4.6472, "lon":-74.1736},
        "8-6": {"lat":4.6068, "lon":-74.1509},
        "9-4": {"lat":4.6425, "lon":-74.1652}
    }