# Sistema de Gestión de Renovación de Pólizas

## Descripción General

Esta aplicación fue desarrollada para reemplazar el proceso manual basado en Excel utilizado por asesores de seguros para realizar seguimiento a pólizas próximas a vencer, renovaciones y gestiones comerciales.

La solución está diseñada específicamente para resolver los problemas descritos en el caso de María:

* Identificar pólizas próximas a vencer.
* Priorizar pólizas dentro de la ventana crítica de renovación.
* Evitar la pérdida de clientes por falta de seguimiento.
* Registrar gestiones realizadas.
* Mantener historial de contacto con cada cliente.
* Reemplazar la columna manual de "Gestionado" utilizada en Excel.
* Centralizar toda la operación en una única pantalla.

---

## Contexto de Negocio

Según el contexto planteado, una póliza puede ser renovada por el mismo intermediario dentro de los 30 días posteriores a su vencimiento sin perder continuidad comercial.

Esta ventana de 30 días es crítica porque:

* Una póliza vencida hace pocos días sigue siendo recuperable.
* Una póliza vencida hace más de 30 días se considera una nueva contratación.
* El asesor pierde ventaja competitiva después de este periodo.

Por esta razón, la aplicación incorpora esta regla como parte central de la lógica de negocio.

---

## Funcionalidades Implementadas

### Dashboard Operativo

Pantalla principal única desde donde el asesor puede:

* Visualizar todas las pólizas.
* Filtrar por estado.
* Identificar oportunidades prioritarias.
* Ver pólizas gestionadas.
* Registrar nuevas gestiones.
* Renovar pólizas.
* Consultar fechas de vencimiento.

---

### Clasificación Automática de Pólizas

Las pólizas son clasificadas automáticamente en:

| Estado        | Descripción                          |
| ------------- | ------------------------------------ |
| Expiring Soon | Vence dentro de los próximos 7 días  |
| Grace Period  | Venció dentro de los últimos 30 días |
| Lost          | Venció hace más de 30 días           |
| Active        | No requiere acción inmediata         |

---

### Indicador de Gestión

Para reemplazar la columna "X" utilizada por María en Excel, cada póliza registra:

* Estado gestionado.
* Fecha de última gestión.
* Historial completo de interacciones.

Esto permite saber rápidamente qué clientes ya fueron contactados sin perder el contexto comercial.

---

### Sistema de Prioridades

Las pólizas se ordenan automáticamente según su relevancia comercial:

| Prioridad   | Estado        |
| ----------- | ------------- |
| Alta        | Grace Period  |
| Media       | Expiring Soon |
| Baja        | Active        |
| Informativa | Lost          |

Esto permite que el asesor enfoque sus esfuerzos en las oportunidades con mayor probabilidad de renovación.

---

## Decisiones Técnicas

### Flask

Se seleccionó Flask por ser:

* Liviano.
* Fácil de ejecutar.
* Adecuado para el alcance de la prueba.
* Suficiente para exponer una API REST sencilla.

### SQLite

Se utilizó SQLite porque:

* No requiere instalación adicional.
* Facilita la evaluación del proyecto.
* Cumple adecuadamente con el volumen de datos planteado.

### Dashboard de Pantalla Única

Se decidió implementar una única pantalla principal porque el caso describe un flujo operativo simple donde el asesor necesita ver y gestionar toda su cartera desde un único lugar.

---

## Funcionalidades No Implementadas

Las siguientes funcionalidades fueron consideradas fuera del alcance de la prueba:

* Autenticación de usuarios.
* Roles y permisos.
* Integración con correo electrónico.
* Integración con WhatsApp.
* Notificaciones automáticas.
* Importación y exportación de archivos Excel.
* Soporte multiusuario.

Estas funcionalidades podrían incorporarse en una evolución futura del producto.

---

## Estructura del Proyecto

```text
castelblanco_oscar/
├── spec.md
├── README.md
├── code_review.md
├── ai_history/
├── src/
└── tests/
```

---

## Instalación

Instalar dependencias:

```bash
pip install -r src/requirements.txt
```

---

## Ejecución

Ejecutar:

```bash
python run.py
```

Al iniciar la aplicación:

* Se crea la base de datos automáticamente si no existe.
* Se cargan datos de demostración en la primera ejecución.
* Se inicia el servidor Flask.
* Se abre automáticamente el dashboard en el navegador.

Acceso:

```text
http://127.0.0.1:5000
```

---

## Ejecución de Pruebas

Ejecutar:

```bash
pytest
```

---

## Casos de Negocio Validados

Las pruebas implementadas se enfocan en la regla más importante del negocio: la ventana de renovación de 30 días.

### Póliza en Ventana de Renovación

Póliza vencida hace 5 días.

Resultado esperado:

```text
grace_period
```

### Póliza Perdida

Póliza vencida hace 35 días.

Resultado esperado:

```text
lost
```

### Póliza Próxima a Vencer

Póliza que vence en 3 días.

Resultado esperado:

```text
expiring_soon
```

---

## Mejoras Futuras

* Notificaciones automáticas.
* Recordatorios por correo electrónico.
* Integración con WhatsApp.
* Gestión de múltiples asesores.
* Reportes avanzados.
* Importación de clientes desde Excel.
* Integración con calendarios.

---

## Reflexión Final

La decisión más importante del diseño fue convertir la ventana de renovación de 30 días en una regla central del sistema.

En lugar de tratar todas las pólizas vencidas de la misma manera, la solución diferencia entre oportunidades recuperables y clientes potencialmente perdidos, permitiendo al asesor priorizar mejor su tiempo y aumentar sus posibilidades de renovación.

Además, se buscó mantener la simplicidad operativa del Excel utilizado por María, agregando trazabilidad, priorización y contexto comercial sin aumentar innecesariamente la complejidad de uso.

---

## Video Explicativo
https://youtu.be/yf7HMRYjXc8
