# remis-panel
Panel Despacho de Remises
# desde cdm - cd (Carpeta de proyecto)
# python app.py

# COMANDO DESDE TERMINAL PARA CAMBIO DE ESTADO

🔄 Estados disponibles
Puedes cambiar "estado" por uno de estos valores:

"libre"
"en_viaje"
"pausa"
"fuera"

Cambiar el estado
Solo cambia el valor de "estado" según lo que necesites:

➤ Poner en libre:

curl -X POST https://remisgds.com/update_status -H "Content-Type: application/json" -d "{\"unidad\": \"JOB795\", \"estado\": \"libre\"}"

➤ Poner en viaje:

curl -X POST https://remisgds.com/update_status -H "Content-Type: application/json" -d "{\"unidad\": \"JOB795\", \"estado\": \"en_viaje\"}"

➤ Poner en pausa:

curl -X POST https://remisgds.com/update_status -H "Content-Type: application/json" -d "{\"unidad\": \"JOB795\", \"estado\": \"pausa\"}"

➤ Fuera de servicio:

curl -X POST https://remisgds.com/update_status -H "Content-Type: application/json" -d "{\"unidad\": \"JOB795\", \"estado\": \"fuera\"}"
