# Producción y aceptación del agua RO/DI de Veril

[TDS y lectura por etapas](../tds.md) · [Preparación de agua salada](../../preparacion-y-cambios/README.md)

<a id="circuito-previsto"></a>

## Objetivo y alcance

El procedimiento abarca la producción de agua RO/DI para el acuario, la sustitución de la resina y la comprobación de la salida.

### Circuito instalado

El **29/12/2026** se instaló el [RO6CB con bomba](../ro6cb/ro6cb-unidad.md) según el manual. Antes de su entrada se añadieron una válvula de corte y un manómetro, en ese orden. El manómetro indicó **2 bar (≈30 psi)** el día de la instalación. Mide la alimentación del RO. La cifra se encuentra entre el mínimo de **1 bar** del manual de la variante con bomba y el máximo de **6 bar**. El anuncio indicaba un mínimo de **1,5 bar**. No se indicó si la lectura se tomó con el equipo produciendo agua.

```mermaid
flowchart TB
    subgraph ALIM["Alimentación"]
        red(["Agua fría de red"]) --> corte["Válvula general"]
        corte --> manometro["Manómetro<br/>2 bar el día de la instalación"]
    end

    subgraph RO["RO6-CB · Prefiltración y membrana"]
        sedimentos["1. Sedimentos · 5 µm<br/>Retiene arena y partículas"]
        granulado["2. Carbón granulado<br/>Reduce el cloro"]
        bloque["3. Carbón en bloque<br/>Reduce olores y sabores"]
        membrana["4. Membrana RO · 50 GPD<br/>Separa permeado y rechazo"]
        sedimentos --> granulado --> bloque
        bloque -->|Presión de la bomba| membrana
    end

    subgraph DOM["Postratamiento para el grifo doméstico"]
        carbon["5. Postfiltro de carbón<br/>Acondiciona el sabor y el olor"]
        mineral["6. Remineralizador<br/>Aporta minerales"]
        consumo(["Grifo de consumo"])
        carbon --> mineral --> consumo
    end

    subgraph DI["Rama para producir agua RO/DI"]
        entrada["Válvula de entrada DI"]
        cartucho["Único cartucho DI · T33 vertical<br/>Entrada superior · esponja y filtro<br/>Lecho de resina XEPTA<br/>Salida inferior · esponja y filtro"]
        salida["Válvula de salida DI"]
        arka["ARKA TDSIL<br/>Único punto de medida"]
        llenado(["Tubo libre de llenado"])

        entrada -->|Codo de entrada · ¼″| cartucho
        cartucho -->|Codo de salida · ¼″| salida
        salida --> arka --> llenado
    end

    manometro --> sedimentos
    membrana -->|Rechazo| restrictor["Restrictor de caudal"] --> desague(["Desagüe"])
    membrana -->|Permeado| linea["Línea de permeado<br/>Tramo del presostato de alta"]
    linea --> derivacion{"T añadida para DI"}
    derivacion --> entrada
    derivacion --> teeCasa["T de fábrica en la entrada<br/>del postfiltro de carbón"]
    teeCasa <-->|Llenado y retorno por el mismo tubo| deposito[("Depósito doméstico<br/>Almacena permeado de la membrana")]
    teeCasa --> carbon

    classDef comun fill:#e8f0fa,stroke:#42668b,color:#152c44
    classDef domestica fill:#f9eddb,stroke:#9c652a,color:#452d18
    classDef desionizada fill:#e4f4ef,stroke:#287565,color:#113d36
    classDef corteValve fill:#fff0d4,stroke:#97620d,color:#4d3108
    classDef medida fill:#e8ebfd,stroke:#5657a3,color:#27265a
    classDef rechazo fill:#eceff3,stroke:#626d79,color:#28313b
    class red,sedimentos,granulado,bloque,membrana,linea,derivacion comun
    class restrictor,desague rechazo
    class teeCasa,deposito,carbon,mineral,consumo domestica
    class cartucho,llenado desionizada
    class corte,entrada,salida corteValve
    class manometro,arka medida
```

Las etapas numeradas siguen el [esquema de conexiones](../ro6cb/ro6cb.md#manual-pagina-03), el [orden de los prefiltros](../ro6cb/ro6cb.md#manual-pagina-14) y la [descripción de los filtros](../ro6cb/ro6cb.md#manual-pagina-26) del RO6-CB.

El **depósito doméstico se llena con permeado de la membrana**. Su tubo se conecta a la [T de fábrica en la entrada del postfiltro de carbón](../ro6cb/ro6cb.md#manual-pagina-20). Cuando se abre el grifo, el agua almacenada vuelve por ese mismo tubo a la T y pasa por el postfiltro de carbón y el remineralizador.

La **T añadida para el DI** está en la línea de permeado, entre el presostato de alta y la T de fábrica del postfiltro. La rama DI toma el agua antes de los tratamientos finales de la rama doméstica. La rama usa **una sola carcasa DI rellenable de tipo T33**, montado en vertical, con **entrada superior y salida inferior de ¼″**. Cada extremo lleva **una esponja y un filtro de retención**. El lecho contiene [XEPTA RODI Resin](../resina-xepta-rodi/resina-xepta-rodi-unidad.md). La carga inicial se hizo sin medir la cantidad. Se medirá y anotará en la próxima recarga. La instalación de una segunda T33 queda como **ampliación futura condicionada**, sin fecha ni condiciones definidas. El montaje en serie y los tres puntos de medida del TRM-1 se describen en el [estudio de diseño con Resinex MX-2](../resina-xepta-rodi/resinex-mx-2.md#cálculo-del-diseño-de-septiembre).

El [ARKA TDSIL](../arka-myaqua-in-line-tds/arka-myaqua-in-line-tds-unidad.md) está después de la válvula de salida del DI y antes del tubo libre de llenado. Es el único punto instrumentado. En la primera prueba indicó **0 TDS** en el agua de salida. [Serie de TDS](../tds.md#evolución-en-veril).

#### Fotografías del montaje

[![Vista de conjunto del RO/DI bajo el fregadero](fotos-instalacion/vista-general.jpg)](fotos-instalacion/vista-general.jpg)

[![Detalle del cartucho DI en vertical, sus válvulas y el ARKA](fotos-instalacion/detalle-di.jpg)](fotos-instalacion/detalle-di.jpg)

La vista general muestra el depósito doméstico a la izquierda, el RO al fondo y el cartucho DI en el lateral derecho. El detalle muestra la carcasa transparente en línea, sujeta por dos abrazaderas, con codos de conexión rápida en ambos extremos. El ARKA está en la rama DI y el manómetro, más abajo, en la alimentación del RO. Son fotos del 29/12/2026. Queda por instalar la sujeción de los tubos.

## Material y condiciones previas

Para producir agua, usa el equipo montado y un recipiente limpio. Para renovar la resina, prepara los materiales indicados en el apartado de renovación y aísla la rama DI.

### Inventario y puesta en servicio

El diseño previo identificaba un anuncio de carcasas T33 Frefgikty de 10 pulgadas, ABS y conexiones rápidas de ¼″. El título anunciaba dos piezas, mientras que otra descripción del paquete era ambigua. El montaje físico documentado usa una sola T33. La marca y las características del anuncio no se atribuyen automáticamente a la carcasa instalada. [Anuncio](https://www.amazon.es/dp/B0CJYFRFN3).

El anuncio identifica el producto como ASIN B0CJYFRFN3 y declara origen en China y longitud aproximada de 25,4 cm. Una ficha de referencia de la familia T33/K33 indica 4,4–40 °C, 8,6 bar máximos y 4 L/min. Estos límites corresponden a esa referencia y no establecen las especificaciones de la carcasa instalada. [Ficha T33/K33](https://assets.freshwatersystems.com/image/upload/s--ESFcwQ0c--/14400906b07f8646d67e1082e3fdd817e8d36ab9.pdf).

El manómetro identificado en la planificación era The Water Filter Men, con rosca declarada de ¼ NPT y racor para tubo de ¼″. La instalación tiene un manómetro antes del RO, cuya lectura fue de 2 bar el 29/12. La correspondencia del ejemplar con el anuncio, su escala y su precisión no están documentadas. [Ficha comercial](https://thewaterfiltermen.co.uk/products/reverse-osmosis-pressure-gauge-with-fittings).

El anuncio identificaba una unidad de acero inoxidable de 60 g, ASIN B00BZTFI5M. [Anuncio del manómetro](https://www.amazon.es/dp/B00BZTFI5M).

El kit HUAZIZ comunicado comprendía 10 m de tubo blanco de ¼″ y conexiones rectas, codos, T, Y, válvulas y cortatubos. El anuncio no establece el inventario físico recibido ni identifica por sí solo cada pieza instalada.

La descripción facilitada declaraba material apto para uso alimentario, pared nominal de 0,0635 pulgadas y peso de 310 g. La longitud instalada no se ha registrado.

El diseño anterior contemplaba un monitor HM Digital TRM-1 de tres puntos, antes, entre y después de dos T33. El fabricante declara para ese modelo 0–9990 ppm, resolución de 1 ppm hasta 999 ppm y de 10 ppm a partir de 1000 ppm, precisión ±2 %, tres sondas para tubo de ¼″, dos pilas LR44, apagado automático a los diez minutos y calibración de fábrica con NaCl de 342 ppm. Es una referencia del diseño anterior. El único medidor instalado documentado es el ARKA de la salida DI. [Ficha HM Digital](https://hmdigital.com/trm-1/).

El TRM-1 declara una autonomía aproximada de 1.000 horas y utiliza una conversión de conductividad referida a NaCl con factor medio 0,5. El anuncio se identificó como ASIN B00GKLD5QY. [Anuncio del TRM-1](https://www.amazon.es/dp/B00GKLD5QY).

| Elemento | Evidencia y comprobación |
| --- | --- |
| [RO6CB](../ro6cb/ro6cb-unidad.md) | Recibido el 24/09/2026 e instalado el 29/12. Válvula general y manómetro antes de la entrada. |
| Derivación y cartucho DI | T tras el presostato, dos válvulas en línea y un T33 vertical con codos de ¼″. Cada extremo lleva una esponja y un filtro. |
| [XEPTA RODI Resin](../resina-xepta-rodi/resina-xepta-rodi-unidad.md) | Bote de 1.000 mL, comprado el 19/10 y abierto el 29/11. Resina cargada el 29/12. |
| [ARKA TDSIL](../arka-myaqua-in-line-tds/arka-myaqua-in-line-tds-unidad.md) | Instalado en la salida. Primera indicación **0 TDS**. |

Quedan por registrar el régimen en el que se midió la presión y la parada automática. Hasta el 29/12 se asume [UNEX-NEUTREX de garrafa](../unex-neutrex-agua-desionizada/unex-neutrex-agua-desionizada.md) para el agua desionizada de aporte. Desde el 30/12 se usa por defecto el RO/DI local, salvo indicación distinta. A las **10:00 del 30/12** se añadieron **5 L de RO/DI** al bidón del ATO, hasta **14,5 L**.

### Tiempo de llenado RO/DI: 7,5 L en 25 minutos

El **30/12/2026 a las 10:30** terminó la producción de **7,5 L** destinados a preparar agua para un cambio. El llenado tardó **25 minutos** y se midieron **0 TDS**; la hora de la medición no se indicó. El caudal medio de esa tanda fue **7,5 ÷ 25 = 0,3 L/min**, equivalente a **18 L/h**. La mezcla de sal comenzó a las 10:45 y a las 13:00 se midieron **35 ppt**. El cambio de agua no se ha registrado todavía.

Para estimar otro llenado a ese mismo caudal: **minutos = litros × 25 ÷ 7,5**, aproximadamente **3 minutos y 20 segundos por litro**. La regla es una extrapolación de una sola tanda; el caudal puede variar, por ejemplo, con la presión, la temperatura o el estado de carga del depósito doméstico. La presión de 2 bar corresponde a la instalación del día anterior y no se registró durante esta tanda.

| Agua RO/DI | Tiempo estimado |
| ---: | ---: |
| 1 L | 3 min 20 s |
| 5 L | 16 min 40 s |
| 7,5 L | 25 min, medidos |
| 10 L | 33 min 20 s |
| 15 L | 50 min |
| 20 L | 1 h 6 min 40 s |
| 25 L | 1 h 23 min 20 s |
| 27 L | 1 h 30 min |
| 30 L | 1 h 40 min |
| 75 L | 4 h 10 min |

La [cantidad inicial de Tropic Marin Pro-Reef para cada volumen](../../salinidad/tropic-marin-pro-reef-sal-marina/tropic-marin-pro-reef-sal-marina.md#cálculo-de-sal-combinaciones-y-comprobaciones-de-veril) se calcula aparte y se comprueba mediante la salinidad de la mezcla.

## Pasos

### Uso de las dos válvulas DI

Entre llenados, ambas válvulas DI quedan cerradas. La entrada aísla la rama del circuito RO y la salida mantiene separado el depósito DI del tubo de llenado. Estas válvulas pertenecen a la rama DI. La válvula general anterior al manómetro corta la alimentación del RO completo.

1. Para producir agua, coloca el tubo de salida sobre un recipiente limpio con el extremo por encima de su nivel de rebose. Abre primero la válvula de salida y luego la de entrada.
2. Deja correr el agua inicial aparte hasta que se estabilicen el flujo y la lectura del ARKA. La subida transitoria del TDS del permeado al arrancar una membrana tras reposo puede consumir resina. Descartar agua después del DI permite comprobar la salida estabilizada. Esa agua ya ha pasado por el lecho. [Buckeye Hydro, lectura estabilizada y TDS de arranque](https://www.buckeyehydro.com/faq/).
3. Al acabar, cierra primero la válvula de entrada DI, deja que cese el flujo por la salida y cierra después la válvula de salida. Así se alivia la presión de la rama y se conserva la resina húmeda entre usos.
4. En una primera comprobación tras cerrar, verifica que el RO recupera su funcionamiento doméstico y que, una vez lleno su depósito y con el grifo cerrado, se detienen la bomba y el rechazo. La parada depende del circuito de control del RO. [Buckeye Hydro, cierre automático](https://www.buckeyehydro.com/content/Auto_Shut_Off_Valve.pdf#page=1).

Mantén el extremo libre por encima del agua y fuera del recipiente al guardarlo. La separación de aire evita que el líquido del recipiente pueda retornar por la manguera. [EPA, separación de aire y retorno](https://www.epa.gov/sites/default/files/2019-08/documents/sanitary_survey_learners_guide_508_8.27.19.pdf#page=257).

### Rellenado y renovación de la resina

El procedimiento sirve para renovar la resina del depósito DI instalado. Usa resina identificada y mide la cantidad que se carga. La orientación se decide por la flecha o la documentación de la carcasa.

Al abrir el depósito, inspecciona el cierre, las esponjas y los filtros de retención de ambos extremos. Los **0,3 L por T33** eran un supuesto del diseño anterior. Usa resina mixta nueva, húmeda y sin contaminación visible. Mantén juntos los componentes del lecho y carga el depósito sin carbón, medios mineralizadores ni otros rellenos. Trabaja con la rama aislada y despresurizada.

#### Materiales y preparación

- Resina de lecho mixto XEPTA RODI RESIN
- Bandeja o cubeta limpia, toallas y recipiente o bolsa cerrable para la resina agotada
- Embudo limpio dedicado a agua y resina
- Guantes limpios y protección ocular durante la apertura y el vertido
- Agua RO o RO/DI para enjuagar la carcasa vacía, nunca agua de red
- Etiquetas de entrada y salida
- Medidor TDS ARKA y un recipiente para recoger el agua de enjuague

Antes de intervenir, registrar el TDS en el punto instrumentado, cuando esté operativo, comprobar que las conexiones rápidas y los tubos están identificados y preparar una bandeja bajo el conjunto. La resina agotada no se vierte al desagüe: se recoge y gestiona conforme a la normativa local, ya que puede contener los contaminantes retenidos durante su uso.

#### Inspección al abrir el cartucho

Abre el cartucho T33 sobre la bandeja, sin forzar la tapa ni las conexiones. Antes de retirar cualquier pieza se fotografiarán y anotarán:

- Flecha o sentido de flujo marcado en el cuerpo
- Extremo o tapa que se abre
- Número, posición y estado de mallas, esponjas, discos, juntas u otras retenciones internas
- Diámetro y tipo de los puertos, y presencia de fugas, grietas o deformación
- Volumen de agua que cabe hasta el nivel de cierre y volumen de resina realmente cargado

Si la carcasa no se abre de forma inequívoca o carece de una retención que impida la salida de perlas, se detiene el llenado. No se improvisa una malla, pegamento o modificación bajo presión sin documentar antes su compatibilidad y resistencia.

#### Vaciado y limpieza

1. Cerrar la entrada de la rama DI y abrir la salida de llenado hasta que deje de salir agua para aliviar presión.
2. Desconectar la carcasa teniendo en cuenta el sentido de flujo. Las conexiones rápidas se liberan presionando el collarín según su diseño, sin tirar del tubo.
3. Abrirla sobre la bandeja y conservar en orden todas las mallas, esponjas, discos y juntas.
4. Retirar la resina agotada a la bolsa o recipiente destinado a residuos. No dejar perlas en el suelo, la bancada ni los desagües.
5. Enjuagar cuerpo, tapas y elementos de retención con agua RO o RO/DI. Revisar que las mallas no estén rotas u obstruidas y que las juntas, las roscas y las superficies de cierre estén limpias y sin daños.
6. Sustituir cualquier malla, esponja o junta deformada antes de volver a montar. No añadir lubricante a una junta salvo que el fabricante de la carcasa lo indique expresamente.

#### Carga de resina nueva

1. Instalar primero la malla o retención inferior si el diseño la incorpora.
2. Verter la resina lentamente mediante el embudo, en cantidades pequeñas. Mantener la mezcla homogénea y evitar que entre resina en un eventual tubo central o puerto interno.
3. Asentar las perlas con vibración suave o golpecitos con la palma sobre una superficie protegida. No golpear ni dejar caer la carcasa transparente contra una superficie dura.
4. Repetir llenado y asentado hasta que el lecho quede compacto y uniforme, sin huecos evidentes. La cantidad final debe dejar el espacio que requieran la malla o espuma superior y el cierre; no se fuerza la tapa ni se comprime la resina contra la rosca.
5. Colocar la retención superior, limpiar cualquier perla de roscas, junta y superficies de sellado, y cerrar a mano según el diseño comprobado.
6. Registrar el volumen o la masa de resina introducida en el depósito.

Un lecho poco asentado favorece caminos preferentes de agua y reduce el aprovechamiento de la resina. La retención superior y la limpieza de las superficies de cierre evitan, respectivamente, arrastre de perlas y fugas.

#### Montaje, enjuague y aceptación

1. Reinstalar el cartucho con la entrada arriba y la salida abajo, conservando la esponja y el filtro de cada extremo.
2. Conectar los tubos hasta el tope y volver a colocar los clips de seguridad si el sistema los utiliza.
3. Abrir la salida y, a continuación, abrir la entrada de la rama DI lentamente. Recoger el agua inicial fuera del sistema. Comprobar uniones, tapas y cuerpo mientras se presurizan.
4. Enjuagar a bajo caudal hasta que no se observen finos ni coloración anómala y las lecturas TDS se estabilicen. No se fija todavía un volumen universal de enjuague: depende del volumen real cargado, la resina y las instrucciones que acompañen al producto recibido.
5. Repetir la comprobación de fugas tras mantener el conjunto presurizado y después de detener y reanudar el flujo.
6. Comprobar la estanqueidad y una lectura estable en el ARKA de la salida. El TDS final debe cumplir el criterio operativo que se establezca para Veril.

Conserva el sentido de flujo de la carcasa instalada y consulta su flecha o documentación si la sustituyes.

#### Cuándo revisar la resina

Si el TDS final sube, repite la medición tras estabilizar el flujo y revisa la instalación y las condiciones del agua de entrada. Si deja de cumplir el criterio operativo, detén la producción para Veril hasta comprobar la salida tras la intervención.

La lectura final describe el resultado del conjunto. Si sube de forma persistente, una medición independiente del permeado antes de la resina permite distinguir un cambio en el RO de una pérdida de rendimiento del lecho.

#### Cómo comparar dos revisiones

Compara las lecturas del mismo punto, con el mismo instrumento y condiciones de flujo comparables. Si cambia la posición del medidor, inicia una serie diferenciada. Anota la renovación del cartucho y los cambios conocidos en el agua de entrada.

#### Registro de cada ejecución

| Campo | Registro |
| --- | --- |
| Fecha y motivo del cambio | |
| Cartucho intervenido y sentido de flujo | |
| Instrumento, punto de lectura y condiciones de flujo | |
| Resina, lote y estado del envase | |
| Volumen o masa de resina cargada | |
| Componentes internos observados | |
| TDS del punto instrumentado antes del cambio | |
| Volumen o tiempo de enjuague | |
| TDS del punto instrumentado tras estabilizar | |
| Fugas, finos, coloración u otras incidencias | |
| Destino dado a la resina agotada | |
| Resultado de aceptación | |

Cada ejecución real se registrará en [Operaciones](../../../../operaciones/README.md), junto con fotografías si aportan evidencia sobre montaje, fugas o componentes internos.

## Criterios de aceptación y respuesta

Comprueba la estanqueidad y una lectura estable en el ARKA antes de usar el agua. Si sube el TDS de forma persistente, sigue las comprobaciones del apartado «Cuándo revisar la resina».

## Registro

Anota la renovación en Operaciones usando el apartado «Registro de cada ejecución». Conserva la cantidad de resina, el punto de medida y las lecturas originales.

## Fuentes

### Fuentes y límites

- [Bulk Reef Supply: How to Refill a DI Resin Cartridge](https://www.bulkreefsupply.com/content/post/how-to-refill-di-resin-cartridge): vaciado, limpieza, carga incremental, asentado, espuma y limpieza de roscas en un cartucho DI rellenable vertical.
- [Buckeye Hydro FAQ](https://www.buckeyehydro.com/faq/): necesidad de compactar la resina mixta para evitar separación y canales preferentes, y enjuague de resina nueva.
- [Fresh Water Systems: Refillable Cartridge Assembly](https://assets.freshwatersystems.com/image/upload/s--TTUKRIBC--/eqddknvyya4nffgigrcx.pdf): función de espuma, junta, tapa, medio y orientación en un cartucho rellenable distinto.
- [Oceanic Water Systems EC20101 manual](https://manuals.plus/asin/B08ZSJZDLD): procedimiento de apertura, mallas, llenado y comprobación de junta en una carcasa transparente rellenable distinta.
- [SDS de Resinex MX-2](https://media.miele.com/downloads/98/bf/00_C7F13838FC0D1FE181CC0BB71B9998BF.pdf): no verter resina usada a desagües ni al medio, y gestionar los residuos conforme a la normativa aplicable.

Las fuentes describen cartuchos o sistemas comparables. Sus pasos se han adaptado como procedimiento conservador y quedan subordinados a la etiqueta, el manual y la geometría del producto recibido.

[Estudiar qué detecta cada punto de lectura](../tds.md#agua-de-partida-y-ósmosis)
