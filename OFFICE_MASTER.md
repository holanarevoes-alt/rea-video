# OFFICE_MASTER — Sistema de 5 Agentes para Producción de Vídeo Viral

## 1. Propósito

Este documento define las reglas generales, el flujo entre los 5 agentes y la **puerta de aprobación humana obligatoria** antes de cualquier publicación.

## 2. Datos del Proyecto (rellenar)

- **Nicho / temática:** `[PON AQUÍ TU NICHO, EJ: fitness, finanzas personales, humor, IA, negocios]`
- **Idioma del contenido:** `[ESPAÑOL / INGLÉS / ETC.]`
- **Recursos disponibles hoy:** `[PON AQUÍ LO QUE TENGAS O ESCRIBE "SOLO TEXTO, ARCHIVOS LOCALES Y HERRAMIENTAS GRATUITAS POR AHORA"]`

## 3. Agentes y orden de ejecución

| # | Agente | Archivo | Salida principal |
|---|--------|---------|------------------|
| 1 | Researcher | `agents/01_researcher.md` | Reporte de temas virales |
| 2 | Competitor Analysis | `agents/02_competitor_analysis.md` | Análisis diario de competencia |
| 3 | Video Generator | `agents/03_video_generator.md` | Guion + prompts + paquete de producción |
| 4 | Video Editing | `agents/04_video_editor.md` | Guion técnico de edición |
| 5 | Approval & Upload | `agents/05_approval_and_upload.md` | Paquete de revisión + plan de subida |

## 4. Flujo entre agentes

```
[Researcher] + [Competitor Analysis]
        ↓  (temas + patrones validados)
   [Video Generator]  → guion, prompts, paquete de producción
        ↓
   [Video Editing]    → guion técnico de montaje
        ↓
   [Approval & Upload] → paquete de revisión humana OBLIGATORIA
        ↓
   APROBACIÓN HUMANA (manual, no automatizable)
        ↓
   Subida por plataforma (según plan/script)
```

## 5. Reglas estrictas

1. **Ningún agente publica sin aprobación humana.** El Agente 5 solo *prepara* el paquete; la publicación la ejecuta el humano.
2. **No se inventan métricas ni resultados.** Si falta una API, clave o archivo, se deja el hueco/plantilla y se marca como `PENDIENTE`.
3. **Trazabilidad:** cada run se guarda en `runs/<run_id>/` con los 5 artefactos.
4. **Idioma:** todo el contenido generado debe respetar el idioma configurado en la sección 2.
5. **Confidencialidad:** no se incluyen credenciales en archivos; se referencian por nombre de variable/env.

## 6. Puerta de aprobación humana

Antes de publicar, el humano debe confirmar:
- [ ] El guion es fiel al mensaje de marca.
- [ ] El vídeo editado cumple calidad (audio, subtítulos, ritmo).
- [ ] Metadatos (título, descripción, tags) aprobados.
- [ ] Plataformas y fechas/horas de publicación confirmadas.
- [ ] No hay claims falsos ni contenido sensible.

## 7. Estructura de carpetas

```
/
├── OFFICE_MASTER.md
├── agents/
│   ├── 01_researcher.md
│   ├── 02_competitor_analysis.md
│   ├── 03_video_generator.md
│   ├── 04_video_editor.md
│   └── 05_approval_and_upload.md
└── runs/
    └── sample_run_01/
        ├── 01_idea_viral.md
        ├── 02_analisis_base.md
        ├── 03_guion.md
        ├── 04_guia_edicion.md
        └── 05_ficha_aprobacion.md
```
