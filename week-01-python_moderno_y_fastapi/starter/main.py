# ============================================
# PROYECTO: API CASA HOGAR ADULTOS MAYORES
# ============================================
# Semana 01 - Bootcamp FastAPI
#
# Dominio: Casa hogar / Adultos mayores
# Entidades: residents, caregivers, activities, health_records
#
# Tecnologías:
# - FastAPI
# - Type hints
# - Path parameters
# - Query parameters
# ============================================

from fastapi import FastAPI

# ============================================
# TODO 1: CREAR LA INSTANCIA DE FASTAPI
# ============================================

app = FastAPI(
    title="Casa Hogar API",
    description="API para la gestión de residentes, cuidadores y actividades",
    version="1.0.0"
)

# ============================================
# TODO 2: ENDPOINT RAÍZ
# ============================================

@app.get("/")
async def root() -> dict[str, str]:
    """Información general de la API."""
    return {
        "name": "Casa Hogar API",
        "version": "1.0.0",
        "domain": "casa-hogar-adultos-mayores"
    }

# ============================================
# TODO 3: BIENVENIDA PERSONALIZADA
# ============================================

@app.get("/caregiver/{name}")
async def welcome_caregiver(
    name: str,
    language: str = "es",
) -> dict[str, str]:
    """
    Mensaje de bienvenida para cuidadores.
    
    Args:
        name: Nombre del cuidador
        language: Idioma (es, en, fr)
    
    Returns:
        dict: Mensaje personalizado
    """

    messages = {
        "es": f"Bienvenido al sistema de la casa hogar, {name}",
        "en": f"Welcome to the nursing home system, {name}",
        "fr": f"Bienvenue dans le système de la maison de retraite, {name}",
    }

    message = messages.get(language, messages["es"])

    return {
        "message": message,
        "caregiver": name,
        "language": language
    }

# ============================================
# TODO 4: INFORMACIÓN DE RESIDENTES
# ============================================

@app.get("/residents/{resident_id}/info")
async def resident_info(
    resident_id: str,
    detail_level: str = "basic",
) -> dict:
    """
    Retorna información de un residente.
    
    Args:
        resident_id: ID del residente
        detail_level: Nivel de detalle (basic, full)
    
    Returns:
        dict: Información del residente
    """

    basic_info = {
        "id": resident_id,
        "name": "Juan Pérez",
        "age": 78,
        "room": "A-12"
    }

    if detail_level == "full":
        basic_info.update({
            "health_status": "Estable",
            "caregiver": "María López",
            "activities": ["Ejercicio suave", "Lectura"]
        })

    return basic_info

# ============================================
# TODO 5: SERVICIO SEGÚN HORARIO
# ============================================

def get_schedule(hour: int) -> tuple[str, list[str]]:
    """
    Determina los servicios disponibles según la hora.
    
    Args:
        hour: Hora del día (0-23)
    
    Returns:
        tuple: (mensaje, lista de servicios)
    """
    if 6 <= hour <= 11:
        return ("Turno de mañana", ["Desayuno", "Ejercicio", "Chequeo médico"])
    elif 12 <= hour <= 17:
        return ("Turno de tarde", ["Almuerzo", "Actividades recreativas"])
    else:
        return ("Turno de noche", ["Cena", "Descanso", "Monitoreo"])

@app.get("/service/schedule")
async def service_schedule(hour: int) -> dict:
    """
    Retorna los servicios disponibles según la hora.
    
    Args:
        hour: Hora del día (0-23)
    
    Returns:
        dict: Información del servicio
    """

    if hour < 0 or hour > 23:
        return {"error": "La hora debe estar entre 0 y 23"}

    message, services = get_schedule(hour)

    return {
        "message": message,
        "available_services": services,
        "hour": hour
    }

# ============================================
# TODO 6: HEALTH CHECK
# ============================================

@app.get("/health")
async def health_check() -> dict[str, str]:
    """
    Verifica el estado de la API.
    
    Returns:
        dict: Estado del sistema
    """
    return {
        "status": "healthy",
        "domain": "casa-hogar-adultos-mayores"
    }

# ============================================
# FIN DEL ARCHIVO
# ============================================