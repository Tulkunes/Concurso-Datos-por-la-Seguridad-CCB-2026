#!/usr/bin/env bash
# run_all.sh — Pipeline completo de análisis DataJam 2026
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$REPO_ROOT"

echo "============================================================"
echo "=== DataJam 2026 — Pipeline de Análisis de Seguridad ==="
echo "============================================================"
echo ""

echo "--- [1/5] Percepción, victimización e índices IRET/IBPV ---"
uv run python src/analysis/percepcion_victimizacion.py

echo ""
echo "--- [2/5] Correlaciones cancelación empresarial ---"
uv run python src/analysis/cancelacion_empresarial.py

echo ""
echo "--- [3/5] Dimensión de género ---"
uv run python src/analysis/dimension_genero.py

echo ""
echo "--- [4/5] Costo económico ---"
uv run python src/analysis/costo_economico.py

echo ""
echo "--- [5/6] Figuras adicionales (cadena causal, brecha temporal, paradoja de género) ---"
uv run python src/analysis/figuras_adicionales.py

echo ""
echo "--- [6/6] Modelos avanzados (WLS, logística, Baron-Kenny, Moran's I, VBG, SIEDCO) ---"
uv run python src/analysis/modelos_avanzados.py

echo ""
echo "============================================================"
echo "=== Pipeline completado ==="
echo "============================================================"
echo "Outputs generados en: outputs/"
