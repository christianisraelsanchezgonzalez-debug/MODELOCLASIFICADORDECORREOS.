#//////////////////////////////////////////////////////////////////////////////////////////
#//moderador de redes sociales

# 1. NUESTROS DATOS (Comentarios en una publicación)
comentarios_nuevos = [
     "que fea eres",
     " que negro estas ",
     "que gorda estas",
     "vistete bien almenos",
     "que bobo eres",
     "pareces tonto con esa pose",
     "te vez mal",
     "que feo cabello tienes"    
]

# 2. NUESTRO MODELO (Palabras prohibidas por la comunidad)
palabras_antisonantes = ["fea", "mal", "negro", "gorda", "vistete", "bobo", "tonto", "feo"]

def modelo_ia_moderador(palabras_antisonantes):
    comentario_minuscula = comentario.lower()
    
    # El modelo busca si hay lenguaje ofensivo
    for palabra in list(palabras_antisonantes):
        if palabra in comentario_minuscula:
            return "BLOQUEADO (Tóxico)" # Predicción 1
            
    return "APROBADO (Seguro)" # Predicción 2

# 3. EVALUACIÓN Y PREDICCIÓN
print("--- MODERADOR DE REDES SOCIALES ---")
for i, comentario in enumerate(comentarios_nuevos, 1):
    prediccion = modelo_ia_moderador(palabras_antisonantes)
    print(f"Comentario {i}: '{comentario}' -> ESTADO: {prediccion}")

