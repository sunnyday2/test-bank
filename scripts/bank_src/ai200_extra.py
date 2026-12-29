# Preguntas adicionales de AI-200 tomadas de capturas de Drive (kiro-acceso/MS EntraID test, captura del 12-dic-2026:
# examen final del Bootcamp Azure AI Cloud Developer Associate de Código Facilito).
EXTRA=[
dict(t="Develop containerized solutions on Azure",ord=True,c=[],
 q="Una imagen Docker debe ejecutar initialize.ps1 durante la compilación y arrancar CarbonOps.dll al iniciar el contenedor. Ordene las instrucciones del Dockerfile.",
 o=["FROM (imagen base)","WORKDIR (carpeta de trabajo)","COPY (copiar los archivos)","RUN (ejecutar initialize.ps1 durante la compilación)","CMD (arrancar CarbonOps.dll al iniciar el contenedor)"],
 n="FROM siempre va primero. Luego se define la carpeta de trabajo y se copian los archivos. RUN ejecuta el script durante la compilación, por lo que el archivo ya debe estar copiado. CMD va al final porque define qué se ejecuta al arrancar el contenedor, no durante la compilación."),
]
