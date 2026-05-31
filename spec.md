# Sistema de Gestión de Renovación de Pólizas

## 1. Entendimiento del problema

El problema principal identificado en el caso de María no es únicamente el almacenamiento de información de clientes y pólizas, sino la falta de control operativo sobre el proceso de renovación.

Actualmente el proceso depende de un archivo Excel manual que presenta varios riesgos:

* Pérdida de información.
* Duplicación de datos.
* Falta de trazabilidad de gestiones realizadas.
* Dificultad para priorizar clientes críticos.
* Riesgo de perder clientes por no gestionar renovaciones oportunamente.

El aspecto más crítico del negocio es la ventana de renovación de 30 días posteriores al vencimiento de una póliza. Durante este periodo el asesor aún puede renovar la póliza conservando beneficios e historial del cliente. Después de ese plazo, la renovación pasa a considerarse una nueva contratación y el asesor pierde ventaja competitiva.

Por esta razón, la solución fue diseñada alrededor de la priorización y seguimiento de pólizas cercanas a vencer o recientemente vencidas.

---

## 2. Objetivo de la solución

Construir una aplicación sencilla que permita al asesor:

* Visualizar las pólizas que requieren atención.
* Priorizar renovaciones críticas.
* Registrar gestiones realizadas a clientes.
* Renovar pólizas fácilmente.
* Mantener trazabilidad básica de interacciones.

La aplicación busca reemplazar el uso operativo del Excel mediante una interfaz simple y enfocada en productividad.

---

## 3. Alcance implementado

La solución implementa:

### Backend API REST

* Gestión de clientes.
* Gestión de pólizas.
* Registro de gestiones comerciales.
* Renovación de pólizas.
* Clasificación automática del estado de pólizas.

### Frontend

* Dashboard principal en una sola pantalla.
* Tabla de pólizas priorizadas.
* Indicadores visuales de estado.
* Registro de acciones comerciales.
* Renovación manual de pólizas.

### Persistencia

* Base de datos SQLite.

### Tests

* Tests enfocados en la lógica crítica del negocio:

  * Ventana de renovación de 30 días.
  * Clasificación de estado.
  * Renovación de pólizas.

---

## 4. Decisiones técnicas

## Backend

Se utilizó Flask por ser un framework liviano, rápido de desarrollar y adecuado para aplicaciones CRUD pequeñas.

## Base de datos

SQLite fue elegido por simplicidad y facilidad de ejecución local sin configuraciones adicionales.

## Frontend

Se priorizó una interfaz sencilla orientada a productividad y rapidez de uso.

## Arquitectura

La lógica de negocio fue separada de las rutas HTTP mediante servicios para mejorar mantenibilidad y facilitar testing.

---

## 5. Reglas de negocio implementadas

La clasificación de pólizas se realiza dinámicamente según la fecha de vencimiento:

* Vigente:
  Póliza activa sin riesgo inmediato.

* Próxima a vencer:
  Póliza que vence en los próximos 7 días.

* En periodo de renovación:
  Póliza vencida hace máximo 30 días.

* Perdida:
  Póliza vencida hace más de 30 días.

Esta clasificación permite priorizar las acciones comerciales del asesor.

---

## 6. Funcionalidades no implementadas

Para mantener el alcance controlado y enfocado en el flujo principal de negocio, no se implementaron:

* Sistema de autenticación.
* Roles y permisos.
* Integraciones externas.
* Notificaciones automáticas.
* Carga masiva desde Excel.
* Envío de mensajes o correos.
* Reportes avanzados.
* Auditoría completa de cambios.

Estas funcionalidades podrían incorporarse en una siguiente iteración del producto.

---

## 7. Posibles mejoras futuras

* Alertas automáticas de vencimiento.
* Integración con WhatsApp o correo.
* Dashboard analítico.
* Gestión multiusuario.
* Historial completo del cliente.
* Importación/exportación de archivos Excel.
* Recordatorios automáticos diarios.
