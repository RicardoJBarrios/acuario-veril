# ¿Por dónde pasa el agua de Veril?

[Aprender con Veril · Nivel 1](README.md#el-recorrido-del-agua) · [Medidas y fotografías de la urna](../conocimiento/04_hardware/urna/README.md) · [Infraestructura de Veril](../sistema/01_dimensiones/01_infraestructura.md)

Mira la urna vacía. La zona donde viven los animales se llama *display*. A su derecha se encuentra el compartimento que reúne el equipo técnico. Las dos zonas forman parte de la misma urna. Esa disposición recibe el nombre de AIO, del inglés *all in one*.

![Urna vacía con el compartimento técnico lateral](../conocimiento/04_hardware/urna/vista-general-urna-vacia.jpg)

## Localiza los dos pasos entre cámaras

![Vista superior del compartimento técnico](../conocimiento/04_hardware/urna/vista-superior-compartimento-tecnico.jpg)

Sigue el recorrido con la [vista lateral](../conocimiento/04_hardware/urna/vista-lateral-compartimento-tecnico.jpg) abierta. Desde arriba es fácil perder de vista el paso que queda bajo el primer separador.

| Tramo | Por dónde pasa el agua | Qué buscar en la fotografía o en el plano |
| --- | --- | --- |
| Display → Entrada | Perforación circular de 50 mm de diámetro | Abertura en la pared que separa ambas zonas |
| Entrada → Skimmer | Por debajo del primer separador | Hueco inferior de unos 50 mm |
| Skimmer → Retorno | Por encima del segundo separador | Hueco superior de unos 50 mm |
| Retorno → display | La bomba impulsa el agua hacia el pico de pato | Salida en la parte superior derecha del display |

La [ficha técnica](../conocimiento/04_hardware/urna/tecnica.md#recorrido-hidráulico) indica 400 mm de altura exterior, 10 mm de fondo y 340 mm de altura de cada separador. ¿Por qué dos piezas iguales pueden obligar al agua a pasar por sitios opuestos?

<details>
<summary>Reconstruir la geometría</summary>

La altura interior nominal es 400 − 10 = **390 mm**. Al restar los 340 mm de vidrio quedan **50 mm**. En el primer separador el espacio queda abajo y en el segundo arriba. El diámetro de la entrada circular también mide 50 mm, pero describe otra geometría. La coincidencia de cifras no implica que ambas aberturas tengan la misma sección.

</details>

## ¿Por qué aparecen 96, 75 y 60 litros?

Multiplicar las dimensiones exteriores de la urna da 75 × 32 × 40 = 96.000 cm³, equivalentes a **96 L de volumen exterior**. Ese cálculo incluye el espacio ocupado por el vidrio y llega hasta el borde. Para saber cuánta agua hay también influyen el nivel, las rocas, el sustrato y el equipo.

En Veril se utilizan **75 L nominales** para el sistema y **60 L nominales** para la zona visible. La [ficha hidráulica](../sistema/01_dimensiones/03_hidraulica.md#disposición-y-ajuste-vigente-de-la-mantis) explica las hipótesis del cálculo del display.

**Prueba.** ¿Se puede deducir que las tres cámaras contienen exactamente 15 L de agua porque 75 − 60 = 15?

<details>
<summary>Comprobar el alcance de la resta</summary>

La diferencia entre las dos referencias nominales es 15 L. Para determinar el agua que contiene cada cámara harían falta su sección interior, su nivel de trabajo y el volumen desplazado por lo que aloja. El [depósito de reposición de 15 L](../conocimiento/04_hardware/dd-h2ocean-compact-ato/graf-barril-agroalimentario-15l.md) es un recipiente independiente.

</details>

[Medir el retorno](retorno.md) · [Estudiar la circulación entre las rocas](circulacion.md) · [Entender el cambio de nivel](reposicion.md)
