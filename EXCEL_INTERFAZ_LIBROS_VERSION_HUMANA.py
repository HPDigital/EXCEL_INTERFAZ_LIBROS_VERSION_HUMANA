"""
EXCEL_INTERFAZ_LIBROS_VERSION_HUMANA
"""

#!/usr/bin/env python
# coding: utf-8

# In[5]:


import os
from docx import Document
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_openai.chat_models import ChatOpenAI
from PyPDF2 import PdfReader  # Para leer PDFs

# Cargar las variables de entorno desde el archivo .env
load_dotenv()

# Obtener la API key de las variables de entorno
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("La clave de la API de OpenAI no se encontró en las variables de entorno.")

# Crear el cliente LLM
llm = ChatOpenAI(api_key=api_key, model="o3-mini-2025-01-31", temperature=1)

# ===============================
# 1. PROMPT PARA RESUMEN DE FUNCIONES DE EXCEL
# ===============================
prompt_template_1 = PromptTemplate(
    input_variables=["capitulo", "pestania", "grupo", "funcion"],
    template="""Explica de manera clara y estructurada la función de Excel indicada en {funcion}, ubicada en el grupo {grupo} dentro de la pestaña {pestania}, en el contexto del capítulo {capitulo}. 
Incluye su definición, sintaxis detallada con cada argumento explicado y casos de uso. 
Brinda ejemplos prácticos paso a paso con resultados esperados, errores comunes con soluciones y comparaciones con funciones similares.
La respuesta debe ser utilizando un lenguaje didáctico, directo y fácil de entender. Utiliza el siguiente ejemplo de redacción 100% humana obtenido de un documento PDF para aprender a redactar respuestas largas, fluidas y con un uso adecuado de los conectores en español.  
No se trata de resumir el contenido del ejemplo, sino de imitar su estilo gramatical de redacción.

Basándote en las instrucciones, y tomando en cuenta que estamos escribiendo un libro académico sobre EXCEL.

Output Format:
El texto debe ser FORMAL ACADÉMICO, imitando el estilo gramatical de redacción y el uso de palabras conectadoras del idioma español. 
El texto debe ser formal y académico.

Basándote en las instrucciones, elabora un texto corto con los siguientes detalles:
Capítulo: {capitulo}
Pestaña: {pestania}
Grupo: {grupo}
Función: {funcion}

Proporciona un resumen que incluya:
1. El propósito de la función.
2. El encaminamiento en Excel para encontrarla.
3. Un ejemplo de caso de uso.

La explicación debe ser clara, concisa, con tono profesional y limitarse a un máximo de 300 tokens.
"""
)

def interactuar_proposito(capitulo, pestania, grupo, funcion):
    """
    Genera un resumen de la función de Excel utilizando prompt_template_1.
    """
    chain = prompt_template_1 | llm
    response = chain.invoke({
        "capitulo": capitulo,
        "pestania": pestania,
        "grupo": grupo,
        "funcion": funcion
    })
    return response.content.strip()

# ===============================
# 2. LECTURA DE PDF Y PROMPT PARA ESTILO DE REDACCIÓN
# ===============================
def leer_pdf(ruta_pdf, max_tokens=50000):
    """
    Lee y extrae el texto de un archivo PDF, retornando únicamente los primeros max_tokens tokens.

    Args:
        ruta_pdf (str): Ruta al archivo PDF.
        max_tokens (int, opcional): Número máximo de tokens a extraer. Por defecto es 50,000.

    Returns:
        str: Texto extraído hasta el límite de tokens o una cadena vacía en caso de error.
    """
    try:
        reader = PdfReader(ruta_pdf)
        tokens_totales = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                tokens_page = page_text.split()  # Se tokeniza el texto por espacios
                tokens_totales.extend(tokens_page)
                if len(tokens_totales) >= max_tokens:
                    tokens_totales = tokens_totales[:max_tokens]
                    break
        print(f"Total tokens leídos del PDF: {len(tokens_totales)}")
        return " ".join(tokens_totales)
    except Exception as e:
        print(f"Error al leer el PDF: {e}")
        return ""

# Este prompt utiliza el texto extraído del PDF (documento de estilo "contexto2") para imitar su redacción.
prompt_template_estilo = PromptTemplate(
    input_variables=["capitulo", "pestania", "grupo", "funcion", "texto_estilo", "contenido"],
    template="""Utiliza el siguiente ejemplo de redacción 100% humana obtenido de un documento PDF para aprender a redactar respuestas largas, fluidas y con un uso adecuado de los conectores en español.  
No se trata de resumir el contenido del ejemplo, sino de imitar su estilo gramatical de redacción.

Siguiendo las siguientes reglas:
1. El largo de cada oración debe ser mayor que lo habitual.
2. Cada frase debe contener varias oraciones.
3. Toma el texto y divídelo en dos o más frases completas, asegurándote de mantener la esencia y el significado original sin cambiar demasiado las palabras. 
4. Cada frase debe ser clara y estructurada, respetando la coherencia y fluidez del contenido.
5. Mantén el tono formal y académico. 
6. No elimines información clave, pero reorganiza el contenido si es necesario para que cada frase tenga sentido por sí misma.
7. Utiliza menos puntos separadores y conecta las oraciones usando conectores en español.
8. Evita redundancias y divagaciones; expón las ideas de forma directa.
9. Usa un lenguaje accesible, priorizando palabras comunes sobre términos complejos.
10. Adapta el nivel a una audiencia universitaria, sin tecnicismos excesivos.
11. Las frases deben ser largas y contener, al menos, dos oraciones conectadas.
12. Conecta las ideas de forma natural, sin transiciones forzadas.
13. Respeta las normas convencionales de puntuación.
14. Varía la estructura sintáctica para evitar monotonía.
15. La respuesta debe ser una sola frase compuesta de varias oraciones.
16. Evita conectores innecesarios (por ejemplo: "de hecho", "además", "por lo tanto", etc.).
17. Asegúrate de que las oraciones sean coherentes y fáciles de entender.
18. Considera el tono y el contexto original.
19. Tu respuesta debe estar estrictamente relacionada con el subtítulo proporcionado, explicando de forma directa y precisa los aspectos que se mencionan en él.
20. No te desvíes del tema central del subtítulo y relaciona el contenido exclusivamente con esa temática.
21. La respuesta final debe tener oraciones largas que conformen desde un mínimo de dos frases hasta un máximo de cinco frases. 
22. Debes escoger la cantidad de frases que contendrá la respuesta de forma aleatoria, entre mínimo dos frases y máximo cinco frases.

Basándote en las instrucciones, y tomando en cuenta que estamos escribiendo un libro académico sobre EXCEL.

Output Format:
El texto debe ser FORMAL ACADÉMICO, imitando el estilo gramatical de redacción y el uso de palabras conectadoras del idioma español. 
El texto debe ser formal y académico.

Basándote en las instrucciones, elabora un texto corto con los siguientes detalles:
Capítulo: {capitulo}
Pestaña: {pestania}
Grupo: {grupo}
Función: {funcion}

Proporciona un resumen que incluya:
1. El propósito de la función.
2. El encaminamiento en Excel para encontrarla.
3. Un ejemplo de caso de uso.

La explicación debe ser clara, concisa, con tono profesional y limitarse a un máximo de 300 tokens.

Utiliza el siguiente ejemplo de redacción 100% humana obtenido de un documento PDF para aprender a redactar respuestas largas, fluidas y con un uso adecuado de los conectores en español.  
No se trata de resumir el contenido del ejemplo, sino de imitar su estilo.

Ejemplo de estilo:
{texto_estilo}

Ahora, redacta el siguiente contenido utilizando un estilo similar, con oraciones largas y conectores adecuados:
{contenido}


Respuesta:"""
)

def interactuar_estilo(capitulo, pestania, grupo, funcion, contenido, ruta_pdf_estilo):
    """
    Transforma el contenido generado para que adopte el estilo de redacción del ejemplo obtenido del PDF (documento "contexto2").
    """
    estilo_texto = leer_pdf(ruta_pdf_estilo, max_tokens=80000)
    if not estilo_texto:
        print("No se pudo extraer texto del PDF de estilo; se usará el contenido original.")
        return contenido

    chain = prompt_template_estilo | llm
    response = chain.invoke({
        "capitulo": capitulo,
        "pestania": pestania,
        "grupo": grupo,
        "funcion": funcion,
        "texto_estilo": estilo_texto,
        "contenido": contenido  # Contenido original generado por interactuar_proposito
    })
    return response.content.strip()

# ===============================
# 3. FUNCIÓN CENTRAL QUE INTEGRA AMBOS PROCESOS
# ===============================
def interactuar_gpt(capitulo, pestania, grupo, funcion, ruta_pdf_estilo=None):
    """
    Genera el resumen de una función de Excel y, opcionalmente, lo transforma para que adopte un estilo
    de redacción largo y natural basado en un ejemplo obtenido de un PDF (documento "contexto2").
    """
    proposito = interactuar_proposito(capitulo, pestania, grupo, funcion)

    if ruta_pdf_estilo:
        proposito = interactuar_estilo(capitulo, pestania, grupo, funcion, proposito, ruta_pdf_estilo)

    return proposito

# ===============================
# 4. GENERAR DOCUMENTO A PARTIR DE UN JSON
# ===============================
def generar_resumenes_desde_json(json_data, path_out, ruta_pdf_estilo=None):
    """
    Procesa un diccionario JSON con la estructura de capítulos, pestañas, grupos y funciones de Excel;
    y genera un documento Word con el resumen generado para cada función.

    Args:
        json_data (dict): Estructura con la información.
        path_out (str): Ruta donde se guardará el documento Word.
        ruta_pdf_estilo (str, opcional): Ruta al PDF de ejemplo para aplicar estilo ("contexto2").
    """
    doc = Document()
    doc.add_heading("Resumen de Funciones de Excel", level=1)

    for capitulo, pestañas in json_data.items():
        doc.add_heading(f"Capítulo: {capitulo}", level=1)
        for pestania, grupos in pestañas.items():
            doc.add_heading(f"Pestaña: {pestania}", level=2)
            for grupo, funciones in grupos.items():
                doc.add_heading(f"Grupo: {grupo}", level=3)
                for idx, funcion in enumerate(funciones, start=1):
                    print(f"Procesando: Capítulo {capitulo}, Pestaña {pestania}, Grupo {grupo}, Función {funcion}")
                    resumen = interactuar_gpt(capitulo, pestania, grupo, funcion, ruta_pdf_estilo)
                    doc.add_heading(f"{idx}. Función: {funcion}", level=4)
                    doc.add_paragraph(resumen)
    doc.save(path_out)
    print(f"Documento completado y guardado en: {path_out}")

# ===============================
# 5. EJEMPLO DE USO
# ===============================
if __name__ == "__main__":
    # --- Ejemplo 1: Generar documento Word a partir de datos en formato JSON ---
    json_data = {
        "23": {
            "Insertar": {
                "Tablas": [
                    "Tabla",
                    "Tablas",
                    "Tabla",
                    "Formularios"
                ],
                "Ilustraciones": [
                    "Imágenes",
                    "Formas",
                    "Iconos",
                    "Modelos",
                    "SmartArt",
                    "Captura"
                ],
                "Controles": [
                    "Casilla"
                ],
                "Gráficos": [
                    "Gráficos",
                    "Líneas",
                    "Columnas",
                    "Pérdidas",
                    "Mapas",
                    "Gráfico"
                ],
                "Minigráficos": [
                    "Líneas",
                    "Columnas",
                    "Pérdidas"
                ],
                "Filtros": [
                    "Segmentación",
                    "Escala"
                ],
                "Vínculos": [
                    "Vínculo"
                ],
                "Comentarios": [
                    "Comentario"
                ],
                "Texto": [
                    "Cuadro",
                    "Encabezado",
                    "WordArt",
                    "Línea",
                    "Objeto"
                ],
                "Símbolos": [
                    "Ecuación",
                    "Símbolo"
                ]
            }
        }
    }

    capitulo = list(json_data.keys())[0]
    # Actualiza la ruta de salida según tu sistema
    path_out = f"C:\\Users\\HP\\Desktop\\LIBROS PERSO\\EXCEL INTERFAZ GRAFICA\\libro_excel_CAPITULO_{capitulo}.docx"

    # Ruta al PDF que contiene el ejemplo de redacción ("contexto2")
    ruta_pdf_estilo = r"C:\Users\HP\Desktop\LIBROS PERSO\CONTEXTO ESPANIOL\CONTEXTO5.pdf"

    generar_resumenes_desde_json(json_data, path_out, ruta_pdf_estilo)

    # --- Ejemplo 2: Generar respuesta para una función de Excel sin aplicar estilo ---
    respuesta_simple = interactuar_gpt("Ejemplo", "Ejemplo", "Ejemplo", "Ejemplo de función")
    print("Respuesta generada sin aplicar estilo:")
    print(respuesta_simple)


# In[ ]:





# In[2]:


import os
from docx import Document
from dotenv import load_dotenv
from langchain.prompts import PromptTemplate
from langchain_openai.chat_models import ChatOpenAI
from PyPDF2 import PdfReader  # Para leer PDFs

# Cargar las variables de entorno desde el archivo .env
load_dotenv()

# Obtener la API key de las variables de entorno
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("La clave de la API de OpenAI no se encontró en las variables de entorno.")

# Crear el cliente LLM
llm = ChatOpenAI(api_key=api_key, model="o3-mini-2025-01-31", temperature=1)

# ===============================
# 1. PROMPT PARA RESUMEN DE FUNCIONES DE EXCEL
# ===============================
prompt_template_1 = PromptTemplate(
    input_variables=["capitulo", "pestania", "grupo", "funcion"],
    template="""Explica de manera clara y estructurada la función de Excel indicada en {funcion}, ubicada en el grupo {grupo} dentro de la pestaña {pestania}, en el contexto del capítulo {capitulo}. 
Incluye su definición, sintaxis detallada con cada argumento explicado y casos de uso. 
Brinda ejemplos prácticos paso a paso con resultados esperados, errores comunes con soluciones y comparaciones con funciones similares.
La respuesta debe ser utilizando un lenguaje didáctico, directo y fácil de entender. Utiliza el siguiente ejemplo de redacción 100% humana obtenido de un documento PDF para aprender a redactar respuestas largas, fluidas y con un uso adecuado de los conectores en español.  
No se trata de resumir el contenido del ejemplo, sino de imitar su estilo gramatical de redacción.

Basándote en las instrucciones, y tomando en cuenta que estamos escribiendo un libro académico sobre EXCEL.

Output Format:
El texto debe ser FORMAL ACADÉMICO, imitando el estilo gramatical de redacción y el uso de conectores del idioma español. 
El texto debe ser formal y académico.

Basándote en las instrucciones, elabora un texto corto con los siguientes detalles:
Capítulo: {capitulo}
Pestaña: {pestania}
Grupo: {grupo}
Función: {funcion}

Proporciona un resumen que incluya:
1. El propósito de la función.
2. El encaminamiento en Excel para encontrarla.
3. Un ejemplo de caso de uso.

La explicación debe ser clara, concisa, con tono profesional y limitarse a un máximo de 300 tokens.
"""
)

def interactuar_proposito(capitulo, pestania, grupo, funcion):
    chain = prompt_template_1 | llm
    response = chain.invoke({
        "capitulo": capitulo,
        "pestania": pestania,
        "grupo": grupo,
        "funcion": funcion
    })
    return response.content.strip()

# ===============================
# 2. LECTURA DE PDF Y PROMPT PARA ESTILO DE REDACCIÓN
# ===============================
def leer_pdf(ruta_pdf, max_tokens=50000):
    try:
        reader = PdfReader(ruta_pdf)
        tokens_totales = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                tokens_totales.extend(page_text.split())
                if len(tokens_totales) >= max_tokens:
                    tokens_totales = tokens_totales[:max_tokens]
                    break
        print(f"Total tokens leídos del PDF: {len(tokens_totales)}")
        return " ".join(tokens_totales)
    except Exception as e:
        print(f"Error al leer el PDF: {e}")
        return ""

# Prompt para transformar el estilo, sin referencias a las variables de detalles
prompt_template_estilo = PromptTemplate(
    input_variables=["texto_estilo", "contenido"],
    template="""Utiliza el siguiente ejemplo de redacción 100% humana obtenido de un documento PDF para aprender a redactar respuestas largas, fluidas y con un uso adecuado de los conectores en español.  
No se trata de resumir el contenido del ejemplo, sino de imitar su estilo.
Siguiendo las siguientes reglas:
1. El largo de cada oracion debe ser mayor que lo habitual.
2. Cada frse vdebe contener varias oraciones
3. Toma el texto y divídelo en dos o mas frases completas, asegurándote de mantener la esencia y el significado original sin cambiar demasiado las palabras. 
4. Cada frase debe ser clara y estructurada, respetando la coherencia y fluidez del contenido.
5. Mantén el tono formal y académico. 
6. No elimines información clave, pero reorganiza el contenido si es necesario para que cada frase tenga sentido por sí misma
7. Utiliza menos puntos separadores y conecta las oraciones usando conectores en español.
8. Evita redundancias y divagaciones; expón las ideas de forma directa.
9. Usa un lenguaje accesible, priorizando palabras comunes sobre términos complejos.
10. Adapta el nivel a una audiencia universitaria, sin tecnicismos excesivos.
11. Las frases deben ser largas y contener, al menos, dos oraciones conectadas.
12. Conecta las ideas de forma natural, sin transiciones forzadas.
13. Respeta las normas convencionales de puntuación.
14. Varía la estructura sintáctica para evitar monotonía.
15. La respuesta debe ser una sola frase compuesta de varias oraciones.
16. Evita conectores innecesarios (por ejemplo: "de hecho", "además", "por lo tanto", etc.).
17. Asegúrate de que las oraciones sean coherentes y fáciles de entender.
18. Considera el tono y el contexto original.
19. Tu respuesta debe estar estrictamente relacionada con el subtítulo proporcionado, explicando de forma directa y precisa los aspectos que se mencionan en él.
20. No te desvíes del tema central del subtítulo y relaciona el contenido exclusivamente con esa temática.
21.  La respuesta final debe tener oraciones largas que conformen desde un minimo dos frases hasta un maximo de cinco frases. 
22. Debes escoger la cantidad de frases que contendra la respuesta de forma aleatoria, entre minimo dos frases hasta maximo cinco frases.

Ejemplo de estilo:
{texto_estilo}

Ahora, redacta el siguiente contenido utilizando un estilo similar:
{contenido}

Respuesta:"""
)

def interactuar_estilo(contenido, ruta_pdf_estilo):
    estilo_texto = leer_pdf(ruta_pdf_estilo, max_tokens=80000)
    if not estilo_texto:
        print("No se pudo extraer texto del PDF de estilo; se usará el contenido original.")
        return contenido
    chain = prompt_template_estilo | llm
    response = chain.invoke({
        "texto_estilo": estilo_texto,
        "contenido": contenido
    })
    return response.content.strip()

# ===============================
# 3. FUNCIÓN CENTRAL QUE INTEGRA AMBOS PROCESOS
# ===============================
def interactuar_gpt(capitulo, pestania, grupo, funcion, ruta_pdf_estilo=None):
    proposito = interactuar_proposito(capitulo, pestania, grupo, funcion)
    if ruta_pdf_estilo:
        proposito = interactuar_estilo(proposito, ruta_pdf_estilo)
    return proposito

# ===============================
# 4. GENERAR DOCUMENTO A PARTIR DE UN JSON
# ===============================
def generar_resumenes_desde_json(json_data, path_out, ruta_pdf_estilo=None):
    doc = Document()
    doc.add_heading("Resumen de Funciones de Excel", level=1)
    for capitulo, pestañas in json_data.items():
        doc.add_heading(f"Capítulo: {capitulo}", level=1)
        for pestania, grupos in pestañas.items():
            doc.add_heading(f"Pestaña: {pestania}", level=2)
            for grupo, funciones in grupos.items():
                doc.add_heading(f"Grupo: {grupo}", level=3)
                for idx, funcion in enumerate(funciones, start=1):
                    print(f"Procesando: Capítulo {capitulo}, Pestaña {pestania}, Grupo {grupo}, Función {funcion}")
                    resumen = interactuar_gpt(capitulo, pestania, grupo, funcion, ruta_pdf_estilo)
                    doc.add_heading(f"{idx}. Función: {funcion}", level=4)
                    doc.add_paragraph(resumen)
    doc.save(path_out)
    print(f"Documento completado y guardado en: {path_out}")

# ===============================
# 5. EJEMPLO DE USO
# ===============================
if __name__ == "__main__":
    json_data = {
        "22": {
            "Insertar": {
                "Tablas": [
                    "Tabla",
                    "Tablas",
                    "Tabla",
                    "Formularios"
                ],
                "Ilustraciones": [
                    "Imágenes",
                    "Formas",
                    "Iconos",
                    "Modelos",
                    "SmartArt",
                    "Captura"
                ],
                "Controles": [
                    "Casilla"
                ],
                "Gráficos": [
                    "Gráficos",
                    "Líneas",
                    "Columnas",
                    "Pérdidas",
                    "Mapas",
                    "Gráfico"
                ],
                "Minigráficos": [
                    "Líneas",
                    "Columnas",
                    "Pérdidas"
                ],
                "Filtros": [
                    "Segmentación",
                    "Escala"
                ],
                "Vínculos": [
                    "Vínculo"
                ],
                "Comentarios": [
                    "Comentario"
                ],
                "Texto": [
                    "Cuadro",
                    "Encabezado",
                    "WordArt",
                    "Línea",
                    "Objeto"
                ],
                "Símbolos": [
                    "Ecuación",
                    "Símbolo"
                ]
            }
        }
    }

    capitulo = list(json_data.keys())[0]
    path_out = f"C:\\Users\\HP\\Desktop\\LIBROS PERSO\\EXCEL INTERFAZ GRAFICA\\libro_excel_CAPITULO_{capitulo}.docx"
    ruta_pdf_estilo = r"C:\Users\HP\Desktop\LIBROS PERSO\CONTEXTO ESPANIOL\CONTEXTO5.pdf"

    generar_resumenes_desde_json(json_data, path_out, ruta_pdf_estilo)

    respuesta_simple = interactuar_gpt("Ejemplo", "Ejemplo", "Ejemplo", "Ejemplo de función")
    print("Respuesta generada sin aplicar estilo:")
    print(respuesta_simple)


# In[ ]:




