# Correcciones al archivo `Test CLSAN30.xlsx` (Drive: kiro-acceso/AWS)

Columnas del archivo: B = enunciado en inglés, C = enunciado en español, D a H = opciones A a E, I = respuesta (`Rspt`).
La letra de `Rspt` se refiere a la opción, no a la columna: A = columna D, B = E, C = F, D = G, E = H.

## Respuestas incorrectas en el archivo

| Hoja | Fila | Pregunta | Respuesta del archivo | Respuesta correcta | Motivo |
|---|---|---|---|---|---|
| Test 1 | 20 | B (inglés): auditar la gestión de cambios de los recursos. C (español): ejecutar infraestructura de AWS dentro del centro de datos de la empresa. | B = AWS Trusted Advisor | Inglés: AWS Config. Español: AWS Outposts. | Las columnas B y C son preguntas distintas y ninguna de las opciones (Direct Connect, Trusted Advisor, CloudWatch, Inspector) es correcta para ninguna de las dos. Trusted Advisor no audita cambios ni lleva AWS al centro de datos. En el banco se usa el enunciado en español con AWS Outposts como respuesta. |
| Test 1 | 21 | Una instancia EC2 se ejecuta solo cuando es necesario, pero debe permanecer activa durante todo el proceso. | C = AWS CloudFront (opciones: Dedicated Instances, AWS Outposts, AWS CloudFront, AWS Organizations) | On-Demand Instances | Las opciones de esta fila están desplazadas. La misma pregunta en Test 2 fila 2, Test 3 fila 62, Test 4 fila 37 y Test Opcional fila 37 tiene las opciones correctas y Test 2, 3 y 4 marcan C = On-Demand Instances. El banco usa esa versión. |
| Test 6 | 5 | Ventajas de la nube de AWS frente a una solución local tradicional (elija dos). | AC = «no hay que adivinar la capacidad futura» y «los usuarios pueden fijar los costos sin importar el tráfico» | «No hay que adivinar la capacidad futura» y «se puede implementar a nivel mundial en minutos» | En AWS el costo varía con el uso: no se puede fijar sin importar el tráfico. A la fila le falta la quinta opción del examen original. Se reemplazó la opción incorrecta por «Los usuarios pueden implementar aplicaciones a nivel mundial en minutos», que es una ventaja documentada (seis ventajas de la computación en la nube, AWS). |
| Test 7 | 7 | Varias cuentas en AWS Organizations; se quiere aplicar el beneficio de las instancias reservadas a una sola cuenta. | A = comprarlas en la cuenta del pagador y desactivar el uso compartido | C = comprarlas en la cuenta vinculada y desactivar el uso compartido desde la cuenta de administración | Con el uso compartido desactivado, el descuento solo se aplica a la cuenta que compró la reserva ([AWS re:Post](https://repost.aws/knowledge-center/ec2-ri-consolidated-billing), [documentación de AWS Billing](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/ri-turn-off.html)). Si se compran en la cuenta del pagador, el beneficio queda en esa cuenta y no en la que se quiere. |

## Opciones dañadas (la respuesta del archivo era correcta)

| Hoja | Fila | Pregunta | Problema | Corrección |
|---|---|---|---|---|
| Test 1 | 16 | Almacenamiento a largo plazo y bajo costo de copias de seguridad | Opciones C y D son textos de otras preguntas: «Supervisar el rendimiento de instancias EC2» y «Crear redes privadas» | Se reemplazaron por Amazon EBS y Amazon EFS. Respuesta: Amazon Glacier (B). |
| Test 2 / Test 3 / Test 3 | 42 / 28 / 58 | Ayuda con facturación y reactivar una cuenta suspendida | Opciones A y B repetidas («the AWS Support forum») | La segunda se reemplazó por AWS Marketplace. Respuesta: AWS Support (D). |
| Test 3 | 35 | Documentación de seguridad y cumplimiento a pedido | Opciones C y D repetidas («AWS Trusted Advisor») | La última se reemplazó por Amazon Inspector. Respuesta: AWS Artifact (B). |
| Test 5 | 31 | Revisar grupos de seguridad con acceso sin restricciones | Error de escritura: «AWS Confied Advisor» | Se corrigió a AWS Trusted Advisor. Respuesta: B. |
| Test 6 / Test 8 / Test 9 | 45 / 45 / 11 | ¿Qué es un rol de IAM? | Opciones A y B repetidas («Un usuario asociado a un recurso de AWS») | La segunda se reemplazó por «Un grupo de usuarios de IAM». Respuesta: C. |
| Test 6 | 61 | Servicio que identifica grupos de seguridad sin restricciones | Opciones C y D repetidas («Amazon CloudWatch») | La última se reemplazó por AWS Config. Respuesta: AWS Trusted Advisor (B). |
| Test 7 | 6 | Comparar el costo local con el de AWS | Opción D es texto de otra pregunta: «Responder preguntas sobre casos de soporte técnico» | Se reemplazó por AWS Cost Explorer. Respuesta: TCO Calculator (C). |
| Test 7 | 19 | Conectividad entre AWS y los recursos locales (elija dos) | Opciones B y C repetidas («Amazon Connect») | La segunda se reemplazó por Amazon CloudFront. Respuesta: AWS VPN y AWS Direct Connect (AD). |
| Test 7 | 21 | Elemento formado por uno o más centros de datos discretos | Opción D es texto de otra pregunta: «establecer límites de recursos en las cuentas…» | Se reemplazó por Local Zones. Respuesta: Availability Zones (B). |
| Test Final | 64 | Certificados SSL/TLS | Nombre incorrecto: «Amazon Certificate Manager» | Se corrigió a AWS Certificate Manager (ACM). Respuesta: B. |

## Filas que no se habían importado

La hoja Test 1 tiene 5 preguntas solo en español (columna B vacía): filas 6, 15, 25, 29 y 31. El importador las omitía. Ahora se incluyen. Sus respuestas son correctas: fila 6 = AWS Artifact (B), fila 15 = administrar usuarios, roles y permisos (B), fila 25 = ubicación geográfica con varias zonas de disponibilidad (D), fila 29 = varias zonas de disponibilidad (A), fila 31 = tolerancia a errores (C).

## Duplicados eliminados

- «Una empresa ha distribuido su carga de trabajo tanto en la nube de AWS como en algunos servidores locales»: el mismo enunciado en español aparece con dos redacciones distintas en inglés. Se conserva uno.
- «Un arquitecto de soluciones está diseñando un nuevo servicio detrás de Amazon API Gateway…»: dos traducciones distintas de la misma pregunta. Se conserva una.
- Además, cada pregunta repetida entre hojas se cuenta una vez. Si una pregunta aparece con opciones distintas, se usa la versión que más se repite.
