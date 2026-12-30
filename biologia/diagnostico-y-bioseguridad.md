# Diagnóstico y bioseguridad

La urgencia y la certeza de identificación se valoran por separado. Describe qué cambió, cuándo empezó, si sigue avanzando y qué animales o superficies están afectados. Para prevenir entradas, sigue la [inspección de corales y sus soportes](seleccion-y-recepcion.md#prevenir-la-entrada-de-plagas-con-corales) y los criterios de [cuarentena y hospital](seleccion-y-recepcion.md#cuarentena-y-hospital).

## Prioridad diagnóstica

La respiración alterada, la pérdida activa de tejido y el deterioro rápido requieren priorizar al animal, revisar el entorno y buscar ayuda competente. En un cambio estable, repite la observación bajo condiciones comparables y elige qué dato cambiaría la decisión.

```mermaid
flowchart TD
  A[Describir el cambio y situarlo en el tiempo] --> B{¿Respiración alterada, pérdida activa de tejido o deterioro rápido?}
  B -->|Sí| C[Priorizar al animal y revisar el entorno con ayuda competente]
  B -->|Sin esas señales| D{¿Qué ha cambiado?}
  D -->|Conducta o aspecto| E[Comparar el mismo animal y sus vecinos]
  D -->|Película o filamentos| F[Comparar superficie, forma y extensión]
  D -->|Acompañante| G[Separar presencia, contacto y daño]
  E --> H{¿Qué dato cambiaría la decisión?}
  F --> H
  G --> H
  H -->|Evolución| I[Repetir una observación comparable]
  H -->|Identidad| J[Buscar rasgos distintivos o identificación especializada]
  H -->|Condiciones del agua| K[Contrastar mediciones y cambios recientes]
  C --> L[Revisar la evolución y las actuaciones realizadas]
  I --> L
  J --> L
  K --> L
```

| Situación | Primera comprobación |
| --- | --- |
| Respiración alterada | Comprueba si afecta a otros peces y contrasta temperatura, condiciones del agua y [oxigenación](../quimica/condiciones-del-agua/oxigeno/oxigeno.md). |
| Pérdida de tejido | Mide el avance desde un punto fijo y registra el intervalo. |
| Pólipo cerrado | Compara la misma base y sus vecinas en la misma fase de luz. Revisa la [apertura de los zoas](coraliformes/zoanthus/README.md#medir-apertura-y-crecimiento) y su [ficha de problemas frecuentes](coraliformes/zoanthus/ficha-general.md). |
| Acompañante junto a un daño | Distingue presencia, contacto y cambio visible en el tejido. |
| Película o filamentos | Revisa textura, superficie, extensión e iluminación. Contrasta la [evolución de la proliferación](microfauna/proliferaciones-en-la-maduracion.md). |

## Identificación rápida

| Observación inicial | Posibilidades | Qué comprobar primero |
| --- | --- | --- |
| Polvo pardo que cubre cristal y arena | Diatomeas, detrito o biofilm mixto | Comparar textura, superficies cubiertas y evolución desde la última limpieza |
| Moco pardo con burbujas | Cianobacterias o dinoflagelados | Comparar la misma zona con luz y en oscuridad antes de atribuirlo a nutrientes |
| Manto rojo, granate o verde que se desprende en láminas | Cianobacterias o manto mixto | Situar el borde del manto respecto al detrito y al flujo local. Revisar la serie de nutrientes |
| Filamentos verdes | Alga filamentosa, *Bryopsis* o *Derbesia* | Examinar ramificación y fijación antes de introducir fauna |
| Bolas verdes | *Valonia* u otra alga vesicular | Comparar forma, fijación y número visible en la misma superficie |
| Estructura ramificada semejante a un helecho | *Bryopsis*, hidroides u otra alga | Fotografiar y observar con aumento |
| Pequeñas anémonas transparentes | *Aiptasia*, majano o anémona inocua | Identificar el organismo antes de plantear un tratamiento |
| Tubos calcáreos con hilos de mucus | Vermétidos | Seguir el hilo desde el tubo y observar si el contacto coincide con retracción |
| Coral cerrado | Adaptación, muda, sombra, detrito, plaga o enfermedad | Revisar tejido, base, flujo y cambios recientes |
| Pérdida de tejido | Daño mecánico, depredación, infección o síndrome | Separar la observación del diagnóstico y registrar velocidad |
| Puntos blancos en peces | *Cryptocaryon*, otras causas o contaminación visual | Observar respiración, apetito y evolución. Evaluar por separado si procede un hospital |
| Respiración acelerada | Hipoxia, irritación branquial, parásitos o estrés | Asegurar oxigenación y revisar el pez sin manipularlo innecesariamente |

Distingue una observación compatible con la maduración, una proliferación oportunista, una posible plaga y un síndrome. Compara primero con el patrón habitual. Evalúa expansión, contacto y daño por separado. Un síndrome describe un conjunto de signos. Atribuirlo a una enfermedad o agente concreto requiere evidencia adicional.

En una película parda, la evolución a lo largo del día, el hábitat, el tiempo desde una incorporación y la velocidad de expansión ayudan a orientar la observación. Si distinguir diatomeas, cianobacterias o dinoflagelados cambia la actuación, puede hacer falta microscopía o identificación especializada. Entre los dinoflagelados, *Ostreopsis*, *Amphidinium* y *Prorocentrum* son posibilidades distintas. Contrasta la [serie química](../quimica/medicion/interpretar-una-serie.md) antes de ajustar nutrientes y evita forzar nitrato o fosfato a cero o suspender la circulación para buscar una respuesta visual.

Para estudiar un hilo blanco, combina una toma de conjunto con otra en la que se vea el punto de origen. Si sale de un tubo, comprueba si el hilo alcanza el tejido y si la retracción coincide con el contacto. La foto puede documentar el hilo aunque su origen siga oculto. [Observaciones de filamentos en Veril](microfauna/esponjas/README.md).

## Consultas por grupo

| Tema | Dónde seguir |
| --- | --- |
| Diatomeas, cianobacterias y dinoflagelados | [Proliferaciones durante la maduración](microfauna/proliferaciones-en-la-maduracion.md). [Fichas específicas y géneros](../conocimiento/biologia/microorganismos/microalgas-y-cianobacterias/README.md). |
| Algas oportunistas | [Filamentos verdes, *Bryopsis*, *Derbesia*, *Valonia* y crisofíceas](../conocimiento/biologia/algas/algas-oportunistas.md). |
| Acompañantes | [*Aiptasia* y majano](../conocimiento/biologia/cnidarios-sesiles/aiptasia-y-majano.md) · [Vermétidos e hidroides](../conocimiento/biologia/invertebrados/riesgos/vermetidos-e-hidroides.md) · [Organismos confundidos con plagas](../conocimiento/biologia/invertebrados/riesgos/organismos-confundidos-con-plagas.md). |
| Corales | [Problemas de Zoanthus](coraliformes/zoanthus/ficha-general.md). [Plagas de SPS y LPS](../conocimiento/biologia/cnidarios-sesiles/corales/plagas/plagas-de-sps-y-lps.md) · [Síndromes de corales](../conocimiento/biologia/cnidarios-sesiles/corales/salud/README.md). |
| Peces e invertebrados | [Peces de Veril](peces/README.md) e [invertebrados](invertebrados/README.md). [Salud de peces](../conocimiento/biologia/peces/salud/README.md) · [Riesgos sanitarios de invertebrados](../conocimiento/biologia/invertebrados/riesgos/README.md). |

## Revisar el resultado

Vuelve a la señal que motivó la intervención. Para valorar una lesión, compara el mismo borde. Para valorar la apertura, observa los mismos pólipos a una hora equivalente. Usa la [ficha de intervención](../sistema/mantenimiento.md#ficha-para-copiar) para separar cambios observados, acciones y explicaciones. Si aparece deterioro rápido, vuelve a valorar la prioridad.
