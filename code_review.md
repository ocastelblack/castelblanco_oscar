# Code Review - expired_policies.py

## Problema 1: No considera la ventana de renovación de 30 días

### Ubicación

Función:

```python
list_expired_policies()
```

Consulta:

```python
SELECT id, client_id, insurer, expiration_date, status
FROM policies
WHERE advisor_id = ? AND expiration_date < ?
```

### Qué está mal

La consulta agrupa todas las pólizas vencidas en una única categoría.

Sin embargo, según la regla de negocio descrita, existe una diferencia crítica entre:

* Una póliza vencida hace 5 días.
* Una póliza vencida hace 35 días.

Durante los primeros 30 días posteriores al vencimiento el asesor aún tiene una ventaja competitiva para renovar la póliza. Después de ese periodo la renovación pasa a ser una nueva contratación.

El código ignora completamente esta diferencia.

### Impacto en producción

El asesor recibe una lista plana de pólizas vencidas sin distinguir cuáles todavía son recuperables dentro de la ventana de renovación.

Esto provoca que el tiempo comercial se distribuya incorrectamente.

Pólizas vencidas hace pocos días, que representan oportunidades de recuperación con alta probabilidad de éxito, quedan mezcladas con pólizas prácticamente perdidas.

### Impacto de negocio

María puede dedicar tiempo a clientes cuya ventana de renovación ya expiró mientras deja de contactar clientes que aún pueden renovarse fácilmente.

Esto aumenta la pérdida de clientes y reduce la efectividad comercial.

### Cómo lo arreglaría

Clasificar explícitamente las pólizas en categorías:

* Expiring Soon
* Grace Period (0-30 días vencida)
* Lost (>30 días vencida)

La prioridad debe derivarse de esta clasificación y no únicamente de los días transcurridos.

---

## Problema 2: Regla de prioridad incorrecta

### Ubicación

```python
priority = 'urgent' if days_overdue > 7 else 'normal'
```

### Qué está mal

La prioridad se determina usando un umbral arbitrario de 7 días.

No existe ninguna justificación de negocio para ese valor.

Además, la lógica genera situaciones incorrectas.

Ejemplos:

* Póliza vencida hace 8 días → urgent.
* Póliza vencida hace 29 días → urgent.
* Póliza vencida hace 120 días → urgent.

Para el sistema todas tienen exactamente la misma prioridad.

### Impacto en producción

La lista de trabajo del asesor pierde valor porque no diferencia entre oportunidades recuperables y casos prácticamente perdidos.

La priorización deja de reflejar el valor real de cada gestión.

### Impacto de negocio

María puede terminar llamando clientes con muy baja probabilidad de recuperación mientras deja pasar pólizas que todavía están dentro de la ventana crítica de renovación.

Esto afecta directamente las renovaciones y las comisiones del asesor.

### Cómo lo arreglaría

La prioridad debería estar basada en estados de negocio:

* Alta prioridad:
  pólizas vencidas entre 0 y 30 días.

* Prioridad media:
  pólizas próximas a vencer.

* Baja prioridad:
  pólizas activas.

* Sin prioridad comercial:
  pólizas vencidas hace más de 30 días.

---

## Problema 3: Problema de rendimiento (N+1 Queries)

### Ubicación

Dentro del ciclo:

```python
for policy in expired:
```

Consultas ejecutadas:

```python
SELECT name, phone FROM clients WHERE id = ?
```

y

```python
SELECT COUNT(*) FROM contact_attempts WHERE policy_id = ?
```

### Qué está mal

Por cada póliza encontrada se ejecutan dos consultas adicionales.

Si María tiene 280 clientes y muchas pólizas vencidas, el número de consultas crece rápidamente.

Ejemplo:

* 100 pólizas vencidas.
* 1 consulta inicial.
* 100 consultas para clientes.
* 100 consultas para intentos de contacto.

Total:

201 consultas.

### Impacto en producción

A medida que crece la cartera de clientes, el tiempo de respuesta aumenta significativamente.

La pantalla puede volverse lenta o incluso bloquearse cuando el volumen de datos aumenta.

### Impacto de negocio

María pierde rapidez operativa precisamente en el momento donde necesita reaccionar rápido para recuperar clientes.

Una herramienta lenta reduce la productividad y afecta la adopción de la plataforma.

### Cómo lo arreglaría

Reemplazar las consultas dentro del ciclo por joins o consultas agregadas.

La información de clientes e intentos de contacto debería obtenerse en una única consulta optimizada.

---

## Comentario final

El problema más grave no es técnico sino funcional.

El código incumple la regla de negocio más importante del caso: la ventana de renovación de 30 días.

Desde una perspectiva comercial, esto puede provocar que el asesor pierda clientes que todavía eran recuperables.

La prioridad de una póliza debe estar determinada por su estado dentro del proceso de renovación y no únicamente por la cantidad de días transcurridos desde el vencimiento.
