# Modelos de madurez y capacidad de procesos

**Selección académica:** MoProSoft orienta la gestión del proyecto por su origen mexicano y su adecuación a organizaciones pequeñas; TMMi complementa las prácticas de pruebas. No hubo evaluación formal ni se declara ningún nivel alcanzado.

La **madurez organizacional** describe el desempeño de un conjunto de prácticas dentro de una unidad evaluada. La **capacidad de proceso** analiza cómo se realiza un proceso o área de práctica en particular. Una escala por áreas no equivale a una calificación organizacional; los niveles de distintos modelos no son intercambiables.

| Modelo | Origen, objetivo y enfoque | Escala de referencia |
|---|---|---|
| **CMMI** | Surgió del trabajo del SEI de Carnegie Mellon con organizaciones de gobierno e industria; el CMMI Institute/ISACA mantiene la referencia. Integra prácticas para mejorar procesos y desempeño en múltiples áreas. | Capacidad por área: 0 incompleta, 1 inicial, 2 gestionada, 3 definida. Madurez: 1 inicial, 2 gestionada, 3 definida, 4 gestionada cuantitativamente, 5 en optimización. La página de niveles describe también 0 incompleto; no se presenta como uno de los cinco niveles de madurez de la evaluación descrita por ISACA. |
| **SPICE / ISO/IEC 33000** | La familia internacional sucede a ISO/IEC 15504 (SPICE). Aporta conceptos y marcos de medición para evaluar procesos. Se toma ISO/IEC 33020:2019 como referencia específica de capacidad, no como escala organizacional automática. | Capacidad por proceso: 0 incompleto, 1 realizado, 2 gestionado, 3 establecido, 4 predecible, 5 innovador. |
| **MoProSoft** | Modelo mexicano asociado a la Secretaría de Economía, con participación académica y del sector de software, recogido en la serie NMX-I-059-NYCE. Orienta la mejora del desarrollo y mantenimiento, desde la dirección hasta la operación. | Capacidad por proceso: 0 incompleto, 1 realizado, 2 gestionado, 3 establecido, 4 predecible y 5 optimizado. |
| **MPS.BR** | Programa brasileño iniciado en 2003 y coordinado por Softex para mejorar procesos de las organizaciones, incluidas las pequeñas. Aquí se compara solo el modelo de software MR-MPS-SW, no los de servicios o gestión de personas. | Siete niveles de madurez, de menor a mayor: G, F, E, D, C, B y A. Cada escalón incorpora exigencias progresivas de procesos y sus atributos. |
| **TMMi** | Marco de TMMi Foundation para mejorar la gestión, diseño, ejecución y medición de las pruebas. Su enfoque es escalonado y especializado en pruebas. | Madurez de pruebas: 1 inicial, 2 gestionada, 3 definida, 4 medida y 5 en optimización. |

| Modelo | Ventaja | Desventaja y complejidad | Uso proporcionado en un equipo pequeño y en Café Rewards |
|---|---|---|---|
| CMMI | Visión transversal de desempeño y prácticas de gestión. | Alta si se cubren varias áreas o se busca una evaluación formal. | Útil como comparación; tomar ideas de gestión de configuración sin adoptar el modelo completo. |
| SPICE / ISO/IEC 33000 | Permite separar la capacidad de procesos concretos. | Media a alta si se exige un modelo de evaluación y calificación de atributos. | Útil para distinguir la revisión de requisitos de la de pruebas; no se medirán atributos ni asignarán niveles. |
| MoProSoft | Vocabulario y estructura cercanos a organizaciones pequeñas mexicanas. | Media en su aplicación completa; una réplica documental literal distraería del MVP. | Referencia principal: acta y responsables para dirección, backlog/riesgos/cambios para gestión y trazabilidad/pruebas para operación. |
| MPS.BR | Progresión por pasos y experiencia con equipos pequeños. | Media; aplicar todas las exigencias del programa sería desproporcionado para esta demo. | Referencia comparativa para revisar planificación y gestión de requisitos. No se adopta como segundo marco de gestión. |
| TMMi | Da foco al riesgo, al entorno de pruebas y a la gestión de defectos. | Media en uso selectivo, alta en evaluación formal; no cubre por sí solo gestión de producto. | Referencia complementaria: plan de calidad, entorno PostgreSQL aislado, casos trazados y resultados registrados. |

**Evidencia disponible.** MoProSoft ofrece un vocabulario para relacionar restricciones y [acta](../project/PROJECT_CHARTER.md) con dirección, [backlog](../management/BACKLOG.md), riesgos y cambios con gestión, y requisitos y pruebas con operación. TMMi es una referencia para el [plan de calidad](../quality/QUALITY_PLAN.md), el aislamiento de la base de pruebas y el [registro de resultados reales](../quality/VALIDATION_REPORT.md). Estas correspondencias no prueban capacidad de proceso ni madurez organizacional.

## Fuentes y límites de la comparación

- **CMMI:** [Carnegie Mellon SEI, historia del modelo](https://www.sei.cmu.edu/library/cmmi-a-short-history/), [CMMI Institute, escalas](https://cmmiinstitute.com/learning/appraisals/levels) e [ISACA, distinción entre capacidad y madurez en evaluaciones](https://support.isaca.org/s/article/Should-we-try-to-get-a-maturity-level-or-capability-levels-1598331747722).
- **SPICE:** [ISO/IEC 33001:2015, conceptos y terminología](https://www.iso.org/standard/54175.html), [ISO/IEC 33020:2019, marco de medición](https://www.iso.org/standard/78526.html) y [vista pública de la escala (iTeh)](https://www.iteh.fr/catalog/standards/iso/a6266bce-03e8-44be-bc31-9ee7962bf3de/iso-iec-33020-2019).
- **MoProSoft:** [Diario Oficial de la Federación, declaratoria de NMX-I-059-2-NYCE-2016](https://dof.gob.mx/normasOficiales/6138/seeco15_C/seeco15_C.html) y [estudio académico sobre PROSOFT y la escala de capacidad](https://www.scielo.org.mx/scielo.php?lng=es&nrm=iso&pid=S1870-39252021000100108&script=sci_arttext_plus).
- **MPS.BR:** [Softex, historia del programa](https://softex.br/mpsbr-completa-20-anos/) y [Guia Geral MPS de Software, 2024](https://mpsbr.softex.br/download/guia-geral-mps-de-software2024/).
- **TMMi:** [TMMi Foundation, modelo y niveles](https://www.tmmi.org/tmmi-model/) y [documentos del marco, incluida la versión 2.0](https://www.tmmi.org/tmmi-documents/).

Las ventajas, desventajas y estimaciones de complejidad son juicios de adecuación al proyecto académico, no resultados de auditoría ni equivalencias normativas.

**CR-002 y MoProSoft.** En administración del proyecto específico, la [solicitud](../management/CR-002.md), el [plan](../project/PROJECT_PLAN.md#ampliación-posterior-cr-002) y los riesgos delimitan alcance, esfuerzo estimado y seguimiento. En desarrollo y mantenimiento de software, los requisitos, modelos, migración e [informe de verificación](../quality/REDEMPTION_VALIDATION.md) relacionan el cambio con sus resultados. Es una alineación parcial como referencia metodológica; no acredita procesos, madurez ni certificación.
