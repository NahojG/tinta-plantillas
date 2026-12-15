# Plantillas para Tinta

Una fuente de plantillas LaTeX en el [formato abierto de Tinta](https://github.com/NahojG/Tinta/blob/main/FORMATO-PLANTILLAS.md).
Cualquiera puede proponer una plantilla; cada propuesta se revisa automáticamente y la aprueba a
mano el mantenedor antes de publicarse.

## Usar estas plantillas en Tinta

En Tinta, ve a **Configuración → Plantillas → Fuentes de plantillas**, pega

```
https://github.com/NahojG/tinta-plantillas
```

y oprime **Agregar fuente**. Aparece el catálogo: **Instalar** copia la plantilla a tu Tinta y la
deja en la galería; cuando se publica una versión nueva, el botón cambia a **Actualizar**.

Tinta no depende de esta fuente: es una entre las que cualquiera puede publicar.

## Proponer una plantilla

Lee la [guía de contribución](CONTRIBUTING.md). En resumen:

1. Crea la plantilla en Tinta (**Plantilla → Guardar como plantilla**) y descárgala en ZIP desde
   **Configuración → Plantillas**.
2. Haz un *fork* de este repositorio y copia la carpeta en `plantillas/<id>/`.
3. Corre `python3 tools/validar.py --indice` y abre un *pull request*.

## Licencia

Las plantillas y el código de este repositorio están en el dominio público
([CC0 1.0](LICENSE)), salvo que una plantilla indique otra licencia libre en su `plantilla.json`.
