from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import random

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

concepts = {
    "Thermodynamics": "Thermodynamics is the study of energy, heat, and work.",
    "Mechanics": "Mechanics deals with forces and motion of objects.",
    "Materials": "Materials science studies properties of materials.",
    "Fluid Mechanics": "Fluid mechanics studies behavior of fluids in motion."
}

formulas = {
    "Force": "F = m * a",
    "Pressure": "P = F / A"
}


projects = [
    "Solar-powered water heater",
    "Mini wind turbine",
    "Hydraulic lift mechanism"
]

hi = [
    "How are you",
    "Kia haal hai Engr..",
]

@app.get("/chat")
def chat(message: str):
    message_lower = message.lower()

    if "concept" in message_lower:
        for topic in concepts:
            if topic.lower() in message_lower:
                return JSONResponse({"reply": concepts[topic]})
        return JSONResponse({"reply": "Concept not found."})

    elif "formula" in message_lower:
        for name in formulas:
            if name.lower() in message_lower:
                return JSONResponse({"reply": f"{name}: {formulas[name]}"})
        return JSONResponse({"reply": "Formula not found."})

    elif "project" in message_lower:
        return JSONResponse({"reply": random.choice(projects)})
    
    elif "hi" in message_lower:
        return JSONResponse({"reply": random.choice(hi)}

        )

    else:
        return JSONResponse({"reply": "Ask about concept, formula or project."})
    
       
   
