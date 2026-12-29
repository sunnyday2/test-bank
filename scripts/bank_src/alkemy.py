import sys,os
sys.path.insert(0,os.path.dirname(__file__))
from common import q,o,build
# Carpeta Drive/kiro-acceso/prueba Alkemy: 5 capturas (instrucciones de la evaluación de Talento Digital / Alkemy, lista de los 9 tests,
# permisos de cámara y pantalla, y pantalla final de «RNV25 Certificación Fund. de Ciberseguridad») y tiposPreguntas.txt con los temas
# que aparecieron. Las capturas NO contienen preguntas ni respuestas, solo los temas.
# Todas las preguntas de este banco están escritas para este banco a partir de esos temas y se marcan como tales en la explicación.
# Los 9 temas del banco son los 9 tests de la captura 2.
CR=" (Pregunta creada para este banco a partir de los temas de tiposPreguntas.txt.)"
WIN="Fundamentos de Sistemas Operativos Windows"
LIN="Fundamentos de Sistemas Operativos Linux"
RED="Fundamentos en Redes de Datos"
CLD="Fundamentos en Tecnología Cloud"
SEG="Fundamentos de Seguridad de la Información"
SSO="Fundamentos de Seguridad en Sistemas Operativos"
SRE="Fundamentos de Seguridad en Redes"
SCL="Fundamentos de Seguridad en Cloud"
HAC="Fundamentos en Hacking Ético"
def Q(t,text,good,bad,n): return q(t,text,good,bad,n+CR)
QS=[
# ---------- Windows ----------
Q(WIN,"¿Qué acciones se pueden realizar de forma centralizada mediante una directiva de grupo (GPO) de Active Directory? (Seleccione todas las que correspondan.)",
  ["Bloquear la cuenta tras tres intentos fallidos de inicio de sesión","Instalar o actualizar software de forma centralizada en los equipos del dominio","Cambiar el fondo de pantalla de los equipos del dominio"],
  ["Reemplazar la placa base de los equipos","Ampliar físicamente la memoria RAM de los servidores"],
  "Las GPO aplican configuración a usuarios y equipos del dominio: directivas de bloqueo de cuenta, distribución de software y configuración del escritorio. No pueden modificar hardware."),
Q(WIN,"En una GPO, ¿qué nivel jerárquico tiene la mayor precedencia cuando hay configuraciones en conflicto?","El GPO vinculado a la unidad organizativa (OU) más cercana al objeto",
  ["La directiva local del equipo","El GPO vinculado al sitio","El GPO vinculado a la raíz del bosque"],
  "Las GPO se procesan en el orden LSDOU: Local, Sitio, Dominio y Unidad organizativa. La última que se aplica gana, así que la de la OU tiene la mayor precedencia y la local la menor (salvo que se use «Exigido» o «Bloquear herencia»)."),
Q(WIN,"¿Qué comando fuerza la aplicación inmediata de las directivas de grupo en un equipo Windows?","gpupdate /force",["gpresult /r","ipconfig /renew","sfc /scannow"],
  "gpupdate /force vuelve a aplicar todas las directivas sin esperar al ciclo de actualización (90 minutos aprox.). gpresult solo muestra las directivas aplicadas."),
Q(WIN,"Una carpeta compartida tiene permiso de recurso compartido «Lectura» y permiso NTFS «Control total» para el mismo usuario que accede por red. ¿Cuál es su permiso efectivo?","Lectura, porque se aplica el más restrictivo de los dos",
  ["Control total, porque se aplica el más permisivo","Control total, porque NTFS siempre tiene prioridad","Ninguno, porque los permisos se anulan entre sí"],
  "Al acceder por red se combinan los permisos del recurso compartido y NTFS, y el resultado es el más restrictivo de ambos."),
Q(WIN,"En el Visor de eventos de Windows, ¿qué indica el evento de seguridad con ID 4625?","Un inicio de sesión fallido",
  ["Un inicio de sesión correcto","El borrado del registro de auditoría","La creación de una cuenta de usuario"],
  "El 4625 registra un intento de inicio de sesión fallido, útil para detectar fuerza bruta. El 4624 es un inicio correcto, el 1102 es el borrado del registro de auditoría y el 4720 es la creación de una cuenta."),
# ---------- Linux ----------
Q(LIN,"¿Cuál es la diferencia entre un enlace duro (hard link) y un enlace simbólico en Linux?",
  "El duro es otra entrada de directorio que apunta al mismo inodo, y sigue funcionando si se borra el nombre original; el simbólico guarda la ruta del destino y se rompe si este se borra",
  ["El duro guarda la ruta del archivo original y el simbólico apunta al mismo inodo","Ambos se rompen al borrar el archivo original","El simbólico no puede apuntar a directorios, pero el duro sí"],
  "Un enlace duro comparte el inodo (los datos solo se liberan cuando se borra el último enlace) y no puede cruzar sistemas de archivos ni apuntar a directorios. Un enlace simbólico es un archivo pequeño con una ruta: puede apuntar a directorios y a otros sistemas de archivos, pero queda «colgado» si el destino desaparece."),
Q(LIN,"¿Qué comando agrega un usuario existente a un grupo adicional sin quitarlo de sus otros grupos?","usermod -aG grupo usuario",["usermod -G grupo usuario","groupadd usuario grupo","chgrp grupo usuario"],
  "-a (append) junto con -G agrega el grupo a la lista. Sin -a, usermod -G reemplaza todos los grupos suplementarios. groupadd crea grupos y chgrp cambia el grupo de un archivo."),
Q(LIN,"¿Para qué sirve el comando crontab -e?","Para editar las tareas programadas (cron) del usuario actual",
  ["Para ejecutar una tarea una sola vez en una fecha concreta","Para listar los procesos en ejecución","Para editar el archivo de montajes del sistema"],
  "crontab -e abre el archivo de tareas periódicas del usuario. crontab -l las lista. Una ejecución única se programa con at."),
Q(LIN,"¿Qué hace la señal SIGKILL (kill -9)?","Termina el proceso de inmediato, y el proceso no puede capturarla ni ignorarla",
  ["Pide al proceso que termine de forma ordenada y puede ignorarla","Pausa el proceso para reanudarlo después","Vuelve a leer la configuración del proceso"],
  "SIGKILL (9) la ejecuta el kernel y no deja al proceso limpiar recursos. SIGTERM (15) es la petición ordenada, SIGSTOP/SIGCONT pausan y reanudan, y SIGHUP suele recargar la configuración."),
Q(LIN,"¿Qué muestra el comando fdisk -l?","Las particiones de los discos del sistema",
  ["El espacio libre de los sistemas de archivos montados","Los procesos que usan el disco","Los usuarios conectados"],
  "fdisk -l lista los discos y sus tablas de particiones (requiere privilegios de administrador). El espacio libre por sistema de archivos lo muestra df -h."),
Q(LIN,"¿En qué archivo se definen los puntos de montaje persistentes, que se montan en cada arranque?","/etc/fstab",["/etc/passwd","/etc/mtab","/etc/hosts"],
  "/etc/fstab describe qué dispositivos se montan, dónde y con qué opciones al iniciar. /etc/mtab (o /proc/mounts) muestra lo montado ahora, pero no es persistente."),
Q(LIN,"¿Qué permisos tiene un archivo con modo 640 (chmod 640)?","Lectura y escritura para el dueño, lectura para el grupo y ninguno para el resto",
  ["Lectura y escritura para todos","Lectura, escritura y ejecución para el dueño y lectura para el resto","Solo lectura para el dueño y escritura para el grupo"],
  "Cada dígito es la suma de lectura (4), escritura (2) y ejecución (1) para dueño, grupo y otros: 6 = rw, 4 = r, 0 = nada."),
# ---------- Redes ----------
Q(RED,"¿Para qué sirve el protocolo DHCP?","Para asignar automáticamente a los equipos su dirección IP, máscara, puerta de enlace y servidores DNS",
  ["Para traducir nombres de dominio a direcciones IP","Para traducir direcciones IP a direcciones MAC","Para sincronizar la hora de los equipos"],
  "DHCP entrega la configuración de red mediante un proceso de cuatro pasos (Discover, Offer, Request, Acknowledge). DNS resuelve nombres, ARP resuelve IP a MAC y NTP sincroniza la hora."),
Q(RED,"¿Qué modelo de referencia tiene 7 capas?","OSI",["TCP/IP","Modelo de Von Neumann","Modelo cliente-servidor"],
  "El modelo OSI tiene 7 capas: física, enlace, red, transporte, sesión, presentación y aplicación. El modelo TCP/IP tiene 4 capas (o 5 en algunas versiones)."),
Q(RED,"¿Qué protocolo resuelve nombres de dominio a direcciones IP?","DNS",["ICMP","SMTP","DHCP"],
  "DNS traduce nombres como ejemplo.com a direcciones IP. ICMP sirve para diagnóstico (ping), SMTP para enviar correo y DHCP para asignar configuración IP."),
Q(RED,"¿Cuántos hosts utilizables permite una máscara /26?","62",["64","30","126"],
  "/26 deja 6 bits para hosts: 2^6 = 64 direcciones, menos la de red y la de difusión (broadcast) = 62 utilizables."),
Q(RED,"¿En qué se diferencia una red definida por software (SDN) de una red tradicional?","En SDN se separa el plano de control del plano de datos, y el control está centralizado y es programable",
  ["En SDN cada equipo decide por separado cómo reenviar el tráfico","SDN solo funciona con cables de fibra óptica","SDN elimina la necesidad de direcciones IP"],
  "En una red tradicional cada dispositivo combina control y reenvío. En SDN un controlador central define las reglas, normalmente mediante APIs (por ejemplo, OpenFlow), y los dispositivos solo reenvían."),
Q(RED,"¿Qué protocolo se usa para obtener la dirección MAC a partir de una dirección IP en una red local?","ARP",["DNS","NAT","RIP"],
  "ARP pregunta por difusión «¿quién tiene esta IP?» y el dueño responde con su MAC. NAT traduce direcciones y RIP es un protocolo de enrutamiento."),
# ---------- Cloud ----------
Q(CLD,"¿Qué diferencia hay entre el almacenamiento en bloques y el almacenamiento de objetos?",
  "El de bloques se presenta como un disco para el sistema operativo, con baja latencia y para bases de datos o sistemas de archivos; el de objetos guarda datos con metadatos, accesibles por API HTTP, y escala horizontalmente con facilidad",
  ["El de objetos solo permite archivos de menos de 1 GB","El de bloques es el que escala horizontalmente con menos configuración y mantenimiento","El de objetos se monta como un disco local y el de bloques se accede por HTTP"],
  "Ejemplos en AWS: EBS (bloques) y S3 (objetos). Los objetos admiten tamaños muy grandes (hasta 5 TB por objeto en S3) y se acceden por API, mientras que el bloque necesita estar asociado a una máquina."),
Q(CLD,"En un servicio SaaS, ¿de qué es responsable el cliente según el modelo de responsabilidad compartida?","De sus datos, las cuentas y la configuración de acceso",
  ["Del sistema operativo y la infraestructura física","Del hardware y la red del centro de datos","De nada, todo es responsabilidad del proveedor"],
  "Cuanto más administra el proveedor (IaaS < PaaS < SaaS), menos gestiona el cliente. Pero los datos, las identidades y los accesos son siempre del cliente."),
Q(CLD,"¿Qué característica de la nube permite aumentar o reducir los recursos automáticamente según la demanda?","Elasticidad",["Alta disponibilidad","Redundancia geográfica","Virtualización"],
  "La elasticidad ajusta los recursos a la carga (por ejemplo, con autoscaling) y se paga solo por lo usado. La alta disponibilidad busca evitar caídas y la virtualización es una tecnología de base."),
# ---------- Seguridad de la información ----------
Q(SEG,"En seguridad de la información, ¿qué significa la tríada CID (CIA)?","Confidencialidad, integridad y disponibilidad",
  ["Control, identidad y dominio","Cifrado, integridad y detección","Confidencialidad, identificación y disponibilidad"],
  "Confidencialidad: solo accede quien debe. Integridad: los datos no se alteran sin autorización. Disponibilidad: los datos y servicios están accesibles cuando se necesitan."),
Q(SEG,"¿Qué define el modelo AAA?","Autenticación, autorización y contabilidad (accounting)",
  ["Acceso, auditoría y antivirus","Autenticación, administración y acceso","Autorización, alerta y auditoría"],
  "Autenticación: quién eres. Autorización: qué puedes hacer. Contabilidad (accounting): qué hiciste, mediante registros."),
Q(SEG,"En el modelo AAA, ¿qué papel cumple Accounting (contabilidad)?","Registrar qué hizo cada usuario y cuándo, por ejemplo con fines de auditoría o facturación",
  ["Verificar la identidad del usuario","Decidir a qué recursos puede acceder el usuario","Cifrar el tráfico entre cliente y servidor"],
  "Accounting guarda los eventos de uso (inicios de sesión, comandos, duración, datos transferidos), que permiten auditar y rastrear."),
Q(SEG,"¿Cuál es la diferencia entre un hash y una firma digital?",
  "El hash genera un resumen de longitud fija y no usa claves; la firma digital cifra ese resumen con la clave privada del firmante y así prueba autoría e integridad",
  ["El hash se puede revertir para recuperar el dato y la firma no","La firma digital no usa criptografía asimétrica","Ambos prueban la autoría del emisor por igual"],
  "Un hash por sí solo no identifica al autor: cualquiera puede calcularlo. La firma se verifica con la clave pública del firmante, y por eso da autenticidad y no repudio, además de integridad."),
o(SEG,"Ordene las fases de respuesta a un incidente de seguridad.",
  ["Detectar el incidente","Analizarlo para entender su alcance","Contener su propagación","Erradicar la causa","Recuperar los sistemas","Documentar y extraer lecciones aprendidas"],
  "Sigue el ciclo de NIST SP 800-61: detección y análisis, contención, erradicación y recuperación, y actividad posterior al incidente. Algunas guías mencionan detectar y contener antes de analizar a fondo, porque ante un riesgo inmediato se contiene primero."+CR),
Q(SEG,"¿Qué diferencia hay entre el cifrado simétrico y el asimétrico?","El simétrico usa la misma clave para cifrar y descifrar; el asimétrico usa un par de claves, pública y privada",
  ["El simétrico usa dos claves y el asimétrico una sola","El asimétrico no necesita ninguna clave","El simétrico solo sirve para firmar documentos"],
  "El simétrico (AES) es rápido y se usa para grandes volúmenes de datos, pero requiere compartir la clave de forma segura. El asimétrico (RSA) resuelve el intercambio de claves y permite firmas, pero es más lento."),
# ---------- Seguridad en SO ----------
Q(SSO,"¿Qué comando de GPG cifra el archivo doc.txt de forma simétrica con una contraseña?","gpg -c doc.txt",["gpg --sign doc.txt","gpg --verify doc.txt","gpg --gen-key doc.txt"],
  "gpg -c (--symmetric) pide una contraseña y genera doc.txt.gpg. gpg --sign (o -s) firma el archivo, --verify comprueba una firma y --gen-key crea un par de claves."),
Q(SSO,"¿Qué medida ayuda a prevenir la escalada de privilegios mediante binarios con el bit SUID?","Auditar los binarios con permiso SUID (por ejemplo, find / -perm -4000) y minimizar su uso",
  ["Dar el bit SUID a todos los binarios para que funcionen sin errores","Ejecutar todos los servicios como root","Deshabilitar el registro de eventos"],
  "Un binario SUID se ejecuta con los privilegios de su dueño (a menudo root). Si es vulnerable o está mal configurado, permite escalar privilegios, así que se revisan y se quitan los que no hacen falta."),
Q(SSO,"¿Qué principio recomienda dar a cada usuario y proceso solo los permisos imprescindibles?","Mínimo privilegio",["Defensa en profundidad","Seguridad por oscuridad","Separación de funciones"],
  "Reduce el daño si una cuenta se compromete. Se aplica, por ejemplo, con sudo para tareas concretas en lugar de usar root siempre."),
# ---------- Seguridad en redes ----------
Q(SRE,"Una VPN que conecta dos redes de oficinas de forma permanente a través de Internet es un ejemplo de VPN…","Site-to-site",["De acceso remoto (client-to-site)","De doble NAT","Punto a punto sobre cable serie"],
  "Una VPN site-to-site une redes completas mediante túneles entre gateways (por ejemplo, IPsec). La de acceso remoto conecta a un usuario individual con la red."),
Q(SRE,"¿Cuál es una ventaja de TACACS+ frente a RADIUS?","Separa la autenticación de la autorización y cifra todo el contenido del paquete",
  ["Usa UDP, así que es más fiable","Combina autenticación y autorización en un solo paso","Solo se usa en redes inalámbricas"],
  "TACACS+ (TCP) trata AAA por separado y cifra todo el cuerpo del paquete, por lo que se usa para administrar dispositivos de red. RADIUS (UDP) combina autenticación y autorización y solo cifra la contraseña."),
Q(SRE,"¿Qué riesgo supone usar NTP sin autenticación?","Un atacante puede falsear la hora, lo que rompe la autenticación Kerberos y desordena los registros de eventos",
  ["Se cifra todo el tráfico de la red","Se pierde el direccionamiento IP","Se deshabilitan los firewalls"],
  "Sin autenticación, un atacante puede enviar respuestas NTP falsas. Una hora errónea invalida los tickets de Kerberos y los certificados, y dificulta correlacionar eventos en investigaciones."),
Q(SRE,"¿Qué hace un firewall con estado (stateful)?","Sigue el estado de las conexiones y permite automáticamente el tráfico de respuesta a conexiones iniciadas desde dentro",
  ["Analiza cada paquete de forma aislada, sin recordar nada","Cifra el tráfico entre sedes","Solo filtra por nombres de dominio"],
  "El firewall mantiene una tabla de conexiones activas: si un equipo interno inicia una conexión, la respuesta se permite sin una regla adicional. El filtrado sin estado evalúa cada paquete por separado."),
# ---------- Seguridad en cloud ----------
Q(SCL,"En AWS IAM, ¿qué diferencia hay entre una política gestionada y una política en línea (inline)?",
  "La gestionada es independiente y se puede adjuntar a varios usuarios, grupos o roles; la en línea está incrustada en una única identidad",
  ["La política en línea se puede reutilizar en varias identidades y la gestionada no","Las políticas gestionadas siempre se pueden editar","Las políticas en línea se guardan en el servidor y las gestionadas en el equipo del usuario"],
  "Las gestionadas (de AWS o del cliente) se reutilizan y tienen versiones. Las políticas administradas por AWS no se pueden editar, pero las administradas por el cliente sí. Las en línea se eliminan junto con la identidad a la que pertenecen."),
Q(SCL,"¿Cuál es la mejor práctica para evitar la exposición pública de datos en un bucket de almacenamiento en la nube?","Bloquear el acceso público a nivel de cuenta y de bucket, y dar acceso solo con políticas explícitas",
  ["Hacer público el bucket y confiar en que nadie conoce la URL","Compartir las claves de acceso por correo","Desactivar el cifrado para mejorar el rendimiento"],
  "Las filtraciones por buckets públicos son una de las causas más comunes de incidentes en la nube. Se usan políticas de mínimo privilegio, bloqueo de acceso público y cifrado."),
Q(SCL,"¿Qué medida protege mejor la cuenta de administrador raíz de un proveedor cloud?","Activar la autenticación multifactor y no usar la cuenta raíz para el trabajo diario",
  ["Compartir la contraseña con el equipo para tener respaldo","Crear claves de acceso para la cuenta raíz y guardarlas en el código","Usar una contraseña corta fácil de recordar"],
  "La cuenta raíz tiene permisos ilimitados. Se protege con MFA y se reserva para tareas que solo ella puede hacer; el trabajo diario se hace con usuarios o roles de menor privilegio."),
# ---------- Hacking ético ----------
Q(HAC,"¿Qué caracteriza a un escaneo SYN (half-open, por ejemplo nmap -sS)?","Envía un SYN y, si recibe SYN/ACK, no completa el handshake de TCP, para detectar puertos abiertos",
  ["Completa siempre el handshake de tres pasos y cierra la conexión con normalidad","Solo funciona con UDP","Intenta autenticarse en cada servicio"],
  "Si el puerto está abierto responde SYN/ACK y el escáner envía RST sin completar la conexión, lo que es más rápido y deja menos rastro en los registros de la aplicación. El que completa la conexión es el escaneo connect (-sT)."),
Q(HAC,"¿Qué estrategias puede usar un pentester para pasar más desapercibido ante los sistemas de detección? (Seleccione todas las que correspondan.)",
  ["Fragmentar los paquetes","Escanear de forma lenta y evitar los puertos más conocidos"],
  ["Escanear todos los puertos a máxima velocidad desde una sola IP","Avisar a la víctima antes de cada prueba"],
  "Fragmentar paquetes, bajar el ritmo y no limitarse a los puertos habituales reducen las alertas del IDS. Un escaneo rápido y masivo genera muchas alertas. Todo esto se hace solo con autorización escrita del dueño del sistema."),
Q(HAC,"¿Qué ataques son típicos contra redes WiFi? (Seleccione todas las que correspondan.)",
  ["Ataque de desautenticación","Suplantación (spoofing) de direcciones MAC"],
  ["Desbordamiento de buffer en el router a través del puerto serie","Ataque de inyección SQL contra el punto de acceso"],
  "La desautenticación expulsa a los clientes del punto de acceso (se usa para capturar el handshake de WPA2) y el spoofing de MAC permite saltarse filtros por dirección. Las otras opciones no son ataques típicos de la capa WiFi."),
o(HAC,"Ordene las fases habituales de una prueba de penetración.",
  ["Reconocimiento","Escaneo y enumeración","Explotación","Post-explotación","Informe de resultados"],
  "Se empieza recopilando información, luego se identifican servicios y vulnerabilidades, se explotan, se evalúa el alcance obtenido y, al final, se documentan los hallazgos y las recomendaciones."+CR),
]
if __name__=='__main__':
    build('ALKEMY','data-alkemy.js','Fundamentos de ciberseguridad e infraestructura (prueba Alkemy / Talento Digital). Preguntas creadas a partir de los temas de Drive/kiro-acceso/prueba Alkemy. Generado por scripts/bank_src/alkemy.py',QS)
