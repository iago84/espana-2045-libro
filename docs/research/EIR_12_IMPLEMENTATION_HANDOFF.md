# EIR-12 — Handoff de implementación para TRAE / KiloCode

## Orden recomendado de ejecución

1. Leer EIR-10, EIR-11, especificación del simulador y esquema de datos.
2. Inventariar estado real del repositorio y confirmar rama.
3. SIM-01: auditar y corregir el motor horario existente. No empezar por la UI.
4. SIM-02: normalizar parámetros, unidades, validación y perfiles CSV.
5. SIM-03: construir MVP Streamlit local-first con motor desacoplado.
6. Añadir presets EIR-I, costera, interior e industrial.
7. ECO-01: economía y análisis de sensibilidad.
8. Tests, documentación, captura de UI y entrega reproducible.

## Comandos de referencia actuales

Desde raíz del repositorio:
```bash
python scripts/eir_hydraulic_screen.py
python scripts/eir_structural_screen.py
python scripts/eir_hourly_simulator.py
python -m unittest discover -s tests -p 'test_*.py' -v
```

La aplicación nueva deberá documentar sus dependencias y añadir un comando claro, previsiblemente:
```bash
python -m venv .venv
# activar entorno según Windows/WSL/Linux
pip install -r requirements-eir-simulator.txt
streamlit run app.py
```

No crear archivos de dependencias hasta revisar los existentes y evitar duplicidades.

## Estado de GitHub al crear este handoff

- Repositorio: `iago84/espana-2045-libro`.
- Rama de trabajo: `research/espana-2045-validation-v1`.
- HEAD previo a esta documentación: `6d85703a7a27128cf31b3e6a38f454b86f683e00`.
- Workflow `Build and validate ESPAÑA 2045 editorial edition`, run `48137256982`: completado con conclusión `success`; compilación, reproducibilidad, validadores, aritmética, tests y preflight de PDF finalizaron correctamente.
- Este éxito CI valida el estado del repositorio y sus comprobaciones automatizadas; no certifica el diseño EIR ni la viabilidad financiera.
- `main` no se modifica ni se fusiona.

## Definition of done para el primer handoff

- Aplicación arranca localmente en Windows/WSL.
- Tres presets funcionan.
- Resultados actualizan al cambiar controles.
- Balance de masa y energía visible.
- Escenario guarda y vuelve a cargar.
- Exporta configuración y resultados.
- Tests cubren invariantes físicas simplificadas.
- Informe de límites y supuestos incluido.
- Sin despliegue público ni merge a main.
