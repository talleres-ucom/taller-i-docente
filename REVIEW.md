# Criterios de revisión · Arandu

Cada criterio se responde con sí o no, citando el archivo y la línea del diff.

1. ¿El código cumple la regla tal como está escrita en reglas/reglas-del-dominio.md, incluidos sus bordes?
2. ¿El pull request modificó archivos de tests/ o de casos/? Si sí, ¿el cambio está justificado en la descripción?
3. ¿Hay pruebas unitarias para cada borde de la regla, y no solo para el caso típico?
4. ¿La regla recibe datos ya convertidos (fechas, no texto), y la conversión está en el borde (cli.py)?
5. ¿La integración continua está en verde?
6. ¿Se agregaron dependencias nuevas? Si sí, ¿hacen falta?
