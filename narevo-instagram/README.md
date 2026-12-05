# NAREVO Instagram — Sistema de agentes

## Decisiones tomadas
- Lenguaje: Python 3.11+. CLI `narevo`.
- Base de datos: SQLite en `data/narevo.db`.
- Modelo: API de Anthropic (Claude) para razonar/escribir (integración en fases siguientes).
- Publicación: Instagram Graph API (fase 3).

## Instalación (no programador)
1. Instala Python 3.11+.
2. Copia `.env.example` a `.env` y rellena las claves.
3. Ejecuta: `python narevo.py init-db` y luego `python narevo.py seed`.
4. Prueba: `python narevo.py run-week --dry-run`.

## Claves necesarias
- Anthropic: https://console.anthropic.com
- Apify: https://apify.com (actor de búsqueda de Reels)
- Meta/Instagram: app en https://developers.facebook.com (cuenta profesional vinculada a página de Facebook)

## Fase 1 aceptación
`narevo run-week --dry-run` genera calendario de 7 días que pasa el validador, sin Instagram.
