# Guía para proponer plantillas

Gracias por compartir tu trabajo. Esta fuente quiere plantillas **útiles, limpias y seguras**;
cada propuesta se revisa con estas reglas antes de publicarse.

## Cómo se decide

1. Abres un *pull request* con tu plantilla.
2. La **revisión automática** comprueba el formato y las reglas técnicas, y compila la plantilla.
   Si falla, el *pull request* muestra qué corregir.
3. El **mantenedor** la revisa a mano (contenido, diseño, licencia) y la aprueba, pide cambios o la
   rechaza con un comentario. Nada se publica sin su aprobación.
4. Al unirse a `main`, la plantilla aparece en el catálogo de todos los que usan esta fuente.

Las actualizaciones de una plantilla publicada siguen el mismo camino: súbele la `version` en
`plantilla.json` (1.0.0 → 1.1.0) para que Tinta ofrezca **Actualizar**.

## Política

### 1. Derechos y licencia

- La plantilla es tuya o tienes derecho a publicarla.
- Se publica con una **licencia libre**; de preferencia **CC0-1.0** (dominio público), para que
  cualquiera la use sin trámites. También se aceptan CC-BY-4.0, CC-BY-SA-4.0, MIT, LPPL-1.3c y
  OFL-1.1 (para fuentes tipográficas).
- Las fuentes tipográficas e imágenes que traiga tienen licencia libre.
- **No** se aceptan copias de plantillas con derechos (editoriales, revistas, universidades),
  logos ni marcas registradas ajenas.

### 2. Esqueleto, no documento

- Trae **una muestra de cada elemento** que ofrece: un recuadro de cada tipo, una tabla, una
  figura, una fórmula, una lista. Lo suficiente para ver cómo se usa, no un documento completo.
- El texto es **relleno neutro** («Título de la sección», «Texto de ejemplo…»).
- **Sin datos reales**: ni nombres de personas, estudiantes, clientes o empresas, ni documentos de
  identidad, correos, teléfonos o direcciones. Donde haga falta un dato, usa uno genérico
  («Nombre Apellido», «Institución»).
- Usa `{{TITULO}}` donde va el título del documento: Tinta lo cambia por el nombre del proyecto.

### 3. Forma separada del contenido

- El diseño va en un `.sty` o `.cls` propio con un nombre que identifique su estilo
  (por ejemplo `estilo-taller.sty`); el `main.tex` es corto y se entiende solo.
- Comandos y recuadros con nombres claros en español, documentados con un comentario.
- Si tu plantilla es una variante de otra de esta fuente (otra paleta u otra portada con los mismos
  recuadros), usa el **mismo archivo de estilo con el mismo nombre** y los mismos comandos, y pon el
  mismo valor en `familia`: así Tinta puede cambiar un documento de una a otra sin tocar el texto.

### 4. Reglas técnicas (las revisa la revisión automática)

- Compila con el motor de su `plantilla.json` (`pdflatex`, `xelatex`, `lualatex` o `tectonic`) y
  paquetes estándar de TeX Live, **sin shell-escape**.
- Nada que ejecute programas o lea fuera de la carpeta: `\write18`, `\ShellEscape`, `\input|…`,
  `\directlua`, `\luaexec`, `os.execute`, `io.popen`, `shellesc`; sin enlaces simbólicos.
- Hasta 300 archivos y 20 MB.
- Incluye `vistas/1.jpg` (y `vistas/2.jpg` si tiene más de una página): la primera página
  compilada, unos 514 px de alto.

### 5. `plantilla.json` completo

En esta fuente son obligatorios: `formato` (1), `id` (igual al nombre de la carpeta), `nombre`,
`tipo`, `descripcion`, `autor`, `licencia` y `version`. Recomendados: `rasgos`, `motor` y
`familia`. La descripción dice qué trae y para qué sirve, en una o dos frases.

```json
{
  "formato": 1,
  "id": "informe-tecnico",
  "nombre": "Informe técnico con tablas y figuras",
  "tipo": "Documentos formales",
  "descripcion": "Título centrado, secciones numeradas, tablas con líneas finas y figuras con leyenda.",
  "rasgos": ["Tablas", "Diagramas y figuras", "Diseño sencillo"],
  "motor": "pdflatex",
  "autor": "Tu nombre",
  "licencia": "CC0-1.0",
  "version": "1.0.0"
}
```

## Antes de abrir el *pull request*

```sh
python3 tools/validar.py --indice    # revisa las reglas y actualiza tinta-plantillas.json
```

Sube también el `tinta-plantillas.json` actualizado. Las plantillas que no cumplen estas reglas no
se publican; si no estás seguro de algo, ábrelo igual y pregunta en el *pull request*.
