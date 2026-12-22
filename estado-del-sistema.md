# Estado del sistema

Veril es un nanoarrecife en maduración, con una urna de compartimento técnico integrado (AIO). Para calcular la fracción de agua
renovada se usan **75 L nominales de sistema**. Los **60 L nominales**
del display sirven para cálculos de esa zona.

La diferencia importa. Un cambio de 7,5 L equivale al 10 % del sistema nominal. Para expresar el [caudal de retorno en volúmenes del display por hora](aprender/retorno.md) se divide entre 60 L. Ambas bases son nominales.

## Fase, equipo y habitantes

| Aspecto | Estado documentado | Ampliar |
| --- | --- | --- |
| Fase | Ciclado cerrado el 18/11/2026. Maduración e incorporaciones progresivas | [Criterios y seguimiento](planes-y-procedimientos/maduracion/README.md) · [Cómo valorar otra incorporación](aprender/valorar-una-incorporacion.md) |
| Circulación | Jebao DC-650 para retorno desde el 31/10/2026 y Mantis Tourbon 60 para movimiento | [Circuito y ajustes](sistema/01_dimensiones/03_hidraulica.md) · [Qué bomba se midió](aprender/historial-retorno.md) |
| Procesamiento | Roca, arena, [Mantis Bio-Filter Spheres y Life Bio Fil](sistema/01_dimensiones/07_procesamiento.md#medios-biológicos-documentados) y espumador Sicce Shark Skimmer 300 | [Procesamiento](sistema/01_dimensiones/07_procesamiento.md) |
| Piezas impresas instaladas | Soportes de biobolas y rejilla de aspiración de la Jebao DC-650 | [Modelos y montaje](planes-y-procedimientos/disenos-3d/README.md) |
| Temperatura | ICA Temperamatic Pro 100 W junto a las biobolas según el propietario. Piloto de refrigeración del despacho mediante el Rowenta | [Control térmico](sistema/04_control-termico.md) |
| Reposición | D-D Compact ATO Gen 2 con agua de ósmosis y desionización. [Capacidad del depósito](conocimiento/04_hardware/dd-h2ocean-compact-ato-gen-2/dd-h2ocean-compact-ato-gen-2.md#aplicación-en-veril) de 15 L | [Diferenciar evaporación y cambio de agua](aprender/reposicion.md) |
| Luz | AI Prime 16HD Reef. [Cambio a Azul 55](operaciones/2026/12.md#azul-55) el 22/12/2026 a las 10:23 | [Plan de seis etapas](planes-y-procedimientos/maduracion/05_plan-iluminacion.md#progresión-de-azul-45-a-arrecife-75) · [Luz en la roca de los zoas](aprender/zoas-y-luz.md) |
| Habitantes de noviembre | Observaciones de Ofelia, Stroll, esponjas y organismos del cristal. Inoculación de copépodos | [Cronología de noviembre](planes-y-procedimientos/maduracion/README.md#primeras-observaciones-e-incorporaciones) |
| Corales | Incorporación de [cuatro grupos de zoas](sistema/03_biologia/04_unidades-incorporadas/zoas-2026-12-16.md) el 16/12/2026. [Estiramiento y fotos antes del encendido](operaciones/2026/12.md#dia-22) del 22/12/2026 | [Identificaciones y fechas por unidad](sistema/03_biologia/04_unidades-incorporadas/README.md) |

## Pautas de aportes

Las pautas de referencia de Veril son **5 mL semanales de [AF Life Source](conocimiento/05_productos/33_aquaforest-life-source/aquaforest-life-source.md)** y **0,75 mL diarios de [Easybooster Nano](conocimiento/05_productos/34_easy-reefs-easybooster-nano/easy-reefs-easybooster-nano.md)**. Consulta [cómo distinguir las pautas de cada etapa](planes-y-procedimientos/operacion-recurrente/README.md#cómo-interpretar-las-pautas-de-aportes). Para conocer las cantidades administradas en una fecha concreta, consulta el [diario de operaciones](operaciones/README.md).

[Comparar las pautas con las cantidades comunicadas](aprender/evaluar-aportes.md)

## Mediciones fechadas

Esta tabla resume el [diario del 12](operaciones/2026/12.md#dia-12) y las [dos rondas del 16 de diciembre](operaciones/2026/12.md#dia-16). Cada fila muestra la última lectura de ese parámetro en esas jornadas. Abre el parámetro para consultar su método.

| Parámetro | Resultado en Veril | Objetivo o referencia | Fecha |
| --- | --- | --- | --- |
| [Temperatura del agua](quimica/temperatura/README.md) | **25,1 °C** | 24,5–26,5 °C | 16/12/2026 · 21:45 |
| [Salinidad](quimica/salinidad/README.md) | **35,5 ppt** | 35 ppt | 16/12/2026 · 21:45 |
| [Amoníaco y amonio (NH₃ + NH₄⁺)](quimica/amonio/README.md) | **0,0 mg/L** | No detectable | 12/12/2026 |
| [Nitrito (NO₂)](quimica/nitrito/README.md) | **0,05 mg/L** según el diario | No detectable | 12/12/2026 |
| [Nitrato (NO₃)](quimica/nitrato/README.md) | **16 mg/L** | 5–25 mg/L | 16/12/2026 · 21:45 |
| [Alcalinidad (KH)](quimica/alcalinidad/README.md) | **7,3 dKH** | 7–8 dKH | 16/12/2026 · 21:45 |
| [Calcio (Ca)](quimica/calcio/README.md) | **410 ppm** (≈419 mg/L) | 380–450 mg/L | 16/12/2026 · 10:00 |
| [Magnesio (Mg)](quimica/magnesio/README.md) | **1.350 ppm** (≈1.381 mg/L) | 1.250–1.400 mg/L | 16/12/2026 · 10:00 |
| [pH](quimica/ph/README.md) | **8,0** | 7,8–8,4 | 16/12/2026 · 10:00 |
| [Fosfato (PO₄)](quimica/fosfato/README.md) | **27 ppb de P** → **0,083 ppm de PO₄** calculado | 0,03–0,10 mg/L | 16/12/2026 · 21:45 |

El diario usa 1,023 kg/L para calcular las equivalencias de calcio y magnesio. El fosfato procede de la [conversión de fósforo](aprender/fosforo-y-fosfato.md). Para compararlo con la referencia en mg/L hay que tener en cuenta la densidad.

**Diferencias con la síntesis consultada el 20/12/2026.** Aquella síntesis indicaba 0,0 mg/L de nitrito para el día 12 y ≈0,083 mg/L de fosfato para el 16. El diario conserva un resultado distinto de nitrito y expresa el fosfato en ppm. Estas diferencias entre documentos no representan cambios observados en el agua.

[Cómo interpretar las dos fechas de la tabla](quimica/interpretar-una-serie.md#reconstruir-dos-fechas) · [Por qué se usan estas referencias](sistema/01_dimensiones/05_quimica.md#referencias-químicas-para-la-maduración) · [Cómo leer un test de KH](aprender/alcalinidad.md)

## Referencias para cambios de agua

Consulta la [pauta, la sal elegida y la capacidad de la estación](cambios-de-agua.md#referencias-para-cambios-de-agua) antes de preparar el agua nueva.

[Inicio](README.md) · [Configuración completa](sistema/README.md) · [Planes e historial](planes-y-procedimientos/README.md)
