/* Introduction to Computer Science: Internet of Things (IoT lectures) and exam prep */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"T1", part:"Internet of Things", title:"What IoT is: definition, history, benefits, IoT vs WSN vs M2M",
  nutshell:"The **Internet of Things** is the network of **smart physical objects** — devices, vehicles, buildings — embedded with **sensors/actuators, a computation unit, memory, a power source and network connectivity**, so they can **collect and exchange data, analyse it and respond**. Its goal: **\"connect the unconnected\"**.",
  explain:[
    "Gartner's definition: the network of physical objects that contain embedded technology to communicate and sense or interact with their internal states or the external environment. IoT unifies many technologies: embedded systems, low-power networks, the Internet, big data and analytics, cloud and edge computing, software-defined networks, security.",
    {h:"History"},
    {table:{head:["When","Event"],rows:[["early 1980s","Carnegie Mellon students connect the campus **Coca-Cola machine** so it reports if it has cold drinks"],["1990","**John Romkey** (who wrote the first TCP/IP stack for the IBM PC, 1983) connects a **toaster** to the Internet"],["1991","Cambridge students point a webcam at the lab **coffee pot**"],["**1999**","**Kevin Ashton** (Procter & Gamble, later MIT's Auto-ID Center) coins \"Internet of Things\""],["early 2000s","LG introduces the first **Internet-connected refrigerator**"],["2010–2011","the term becomes popular; mass market around 2013–14"]]}},
    "Ashton's point: in the 20th century computers were \"brains without senses\" that only knew what we told them; now they sense things for themselves.",
    {h:"Benefits"},
    {ul:["**Automation**: machines assemble with more precision and speed; robots spot faults humans miss.","**Predictive maintenance** and **process/efficiency improvement**: continuous monitoring catches problems before downtime.","**Cost reduction**: more uptime, less waste, better decisions.","**Improved / new insights**: IoT is the eyes and ears on remote or spread-out equipment.","**Adaptability**: scale and adjust to new requirements."]},
    {h:"IoT vs WSN vs M2M"},
    "**WSN** (wireless sensor network): dedicated sensors with a communications infrastructure that monitor the environment (temperature, sound, pollution, humidity, wind). Sensors connect to a router or central node, **not directly to the Internet**. **IoT = WSN + Internet + apps + cloud computing + data analytics.**",
    {table:{head:["Basis","IoT","M2M (machine-to-machine)"],rows:[["Connection","via IP networks, many communication types","mainly point-to-point"],["Protocol","IP-based","often proprietary"],["Internet","required","not needed"],["Data sharing","shared with other applications if needed","only between the communicating parties"],["Open API","supported","not supported"],["Scalability","high (cloud-based)","limited"],["Example","smart home, wearables","sensor telemetry, bank ATMs"]]}},
    {h:"Applications and challenges"},
    "Applications: smart cities, smart homes, healthcare, industrial IoT, connected and self-driving cars, wearables, smart agriculture and livestock, smart utilities and energy, retail.",
    "Challenges: **limited sensors** (resources, types), **scale** (millions of devices), **low-power networks** (stay connected for years, high latency), **privacy**, **security**, **big data and analytics**, **interoperability** (many protocols and architectures, no single standard platform).",
    {note:"IoT vs M2M is a favourite comparison question. The deciding words: IoT is **IP-based, Internet-connected, open-API, cloud-scalable**; M2M is **point-to-point, proprietary, works without the Internet**."}
  ],
  example:[
    "A bank ATM reports to its bank over a private line: **M2M** (point-to-point, proprietary, no public Internet). A smart thermostat sends data to a cloud app you open on your phone, and shares it with your energy provider: **IoT**."
  ],
  exercises:[
    {q:"Define the Internet of Things and list the components a smart object contains.",a:["The network of smart physical objects embedded with sensors/actuators, a computation unit, memory, a power source and network connectivity, which lets them collect and exchange data, analyse it, and respond."]},
    {q:"Who coined the term IoT, when, and what did he mean by computers being \"brains without senses\"?",a:["Kevin Ashton, in 1999. Computers used to know only what people typed in; with sensors they can gather information about the world themselves."]},
    {q:"Compare IoT and M2M on at least four points.",a:["IoT uses IP networks, M2M is mainly point-to-point. IoT protocols are IP-based, M2M often proprietary. IoT needs the Internet, M2M does not. IoT supports open APIs and shares data with other apps; M2M shares only between the parties. IoT scales via the cloud; M2M is limited."]},
    {q:"How is a WSN different from IoT?",a:["A WSN is sensors plus a wireless network that gather data, connected to a central node, without a direct Internet connection. IoT adds the Internet, applications, cloud computing and data analytics on top."]},
    {q:"Name five challenges of IoT.",a:["Any five: limited sensor resources, scale, low-power networks, privacy, security, big data and analytics, interoperability."]},
    {q:"Give the four early \"things\" that were connected before the term IoT existed.",a:["The CMU Coca-Cola machine (early 1980s), Romkey's toaster (1990), the Cambridge coffee pot webcam (1991), and later LG's Internet refrigerator (early 2000s)."]}
  ],
  real:"VGU's own hackathon project idea — smart energy monitoring in offices — is a textbook IoT system: sensors, a network, cloud storage and a dashboard.",
  visual:[{blocks:{w:330,h:120,nodes:[{id:"w",label:"WSN\nsensors + network",x:4,y:36,w:100,h:50},{id:"i",label:"+ Internet\n+ apps",x:120,y:36,w:90,h:50},{id:"c",label:"+ cloud\n+ analytics",x:226,y:36,w:100,h:50,hi:1}],wires:[["w","i"],["i","c","= IoT"]],cap:"IoT = WSN + Internet + apps + cloud computing + data analytics."}}]
},

{ id:"T2", part:"Internet of Things", title:"The IoT ecosystem: sensors, actuators and smart objects",
  nutshell:"IoT is an **ecosystem**: frameworks, architectures, the **IoT core** (sensors and actuators, microcontrollers, Internet connectivity, service platform), gateways, cloud, analytics and user interfaces. A **sensor senses** (measures a physical quantity and converts it to an analog or digital signal); an **actuator acts** (turns a control signal into motion or force). A **smart object** has five parts: **sensor(s)/actuator(s), processing unit, memory, communication unit, power source**.",
  explain:[
    {h:"Ecosystem components"},
    {table:{head:["Component","Role"],rows:[["IoT frameworks","tools and environment to design and build IoT products (Amazon AWS IoT, Microsoft Azure IoT, IBM Watson IoT, Google, Eclipse IoT, Kaa, PTC ThingWorx, GE Predix, Cisco, Salesforce)"],["IoT architectures","the graphical structure of the solution"],["IoT core","sensors and actuators, microcontrollers, Internet connectivity, service platform including security"],["IoT gateway","two-way communication between IoT protocols and other networks"],["Cloud","accepts, stores and processes data in real time"],["Analytics","turns data into recommendations and decisions"],["User interface","sleek, appealing, interactive, easy to use"]]}},
    {h:"Ways to classify sensors"},
    {ul:["external energy needed: **active / passive**","placement: **invasive / non-invasive**","distance: **contact / no-contact**","application industry, measuring scale (absolute / relative), sensing mechanism, and sensing **parameter**"]},
    {table:{head:["Sensor type (parameter)","Examples"],rows:[["position","proximity sensor, potentiometer, inclinometer"],["occupancy (presence, even if still)","radar sensor"],["motion","PIR (passive infrared) sensor"],["velocity / acceleration","gyroscope, accelerometer"],["force","tactile sensor, viscometer"],["pressure","barometer, piezometer"],["flow","water meter, anemometer"],["humidity","hygrometer, soil-moisture sensor"],["light","LDR, photodetector, flame sensor"],["radiation","neutron detector, Geiger–Müller counter"],["temperature","thermometer, temperature gauge, calorimeter"],["acoustic","microphone, hydrophone"],["chemical","smoke detector, breathalyser"],["biosensor","pulse oximeter, ECG, blood-glucose sensor"]]}},
    "Lab sensors from the slides: MQ135 air quality, DHT11 temperature and humidity, PIR motion, LDR light, ultrasonic distance, IR, pulse, sound. Lab actuators: relay, servo motor, DC motor, linear actuator, LED, solenoid valve, LCD.",
    {h:"Actuators"},
    "Classified by type of motion (linear, rotary, axes), power output, **binary or continuous** output, application area, and **energy type**:",
    {table:{head:["Energy type","Examples"],rows:[["mechanical","lever, screw jack, hand crank"],["electrical","thyristor, bipolar transistor, diode"],["electromechanical","AC motor, DC motor, stepper motor"],["electromagnetic","electromagnet, linear solenoid"],["hydraulic / pneumatic","hydraulic cylinder, pneumatic cylinder, piston, pressure-control valve, air motor"],["smart material","magnetostrictive material, bimetallic strip, piezoelectric bimorph"]]}},
    {h:"Smart objects"},
    "Five characteristics: sensors and/or actuators; a **processing unit** (acquires and analyses data, coordinates actuators, controls the other units); **memory** (mostly on-chip flash: user memory and program memory); a **communication unit** (wired or wireless links to other objects and the outside world); a **power source**. Example: the TelosB mote. Trends: **smaller, less power, more processing power, better and more standardised communication**."
  ],
  example:[
    "A smart irrigation system: a **soil-moisture sensor** (humidity type, contact) measures the soil; the **microcontroller** decides it is too dry; a **solenoid valve** (electromagnetic actuator, binary output: open/closed) lets water through; the **Wi-Fi module** reports to the cloud app."
  ],
  exercises:[
    {q:"What is the difference between a sensor and an actuator? Give two examples of each.",a:["A sensor measures a physical quantity and converts it into an analog or digital signal (DHT11 temperature sensor, PIR motion sensor). An actuator receives a control signal and produces a physical effect such as motion or force (servo motor, relay, solenoid valve)."]},
    {q:"List the five characteristics of a smart object.",a:["Sensor(s) and/or actuator(s), processing unit, memory, communication unit, power source."]},
    {q:"Name the four core components of IoT and the job of each.",a:["Sensors and actuators: gather data and act. Microcontrollers: control the sensors and actuators, making them smart. Internet connectivity: share data and commands. Service platform: deploy and manage devices and applications, data, analytics and security."]},
    {q:"Which sensor type and example fits: (a) detecting a person standing still in a room; (b) measuring wind speed; (c) checking alcohol in breath; (d) phone rotation?",a:["(a) occupancy, radar sensor. (b) flow, anemometer. (c) chemical, breathalyser. (d) velocity/acceleration, gyroscope."]},
    {q:"Classify these actuators by energy type: DC motor, bimetallic strip, linear solenoid, pneumatic cylinder.",a:["DC motor: electromechanical. Bimetallic strip: smart material (thermal). Linear solenoid: electromagnetic. Pneumatic cylinder: hydraulic/pneumatic."]},
    {q:"Give the five present trends in smart objects.",a:["Size decreasing, power consumption decreasing, processing power increasing, communication capabilities improving, communication increasingly standardised."]}
  ],
  real:"A smartphone is a pocket full of sensors: accelerometer, gyroscope, magnetometer, light, proximity, barometer, microphones, GPS — and a vibration motor as its actuator.",
  visual:[{blocks:{w:330,h:170,nodes:[{id:"s",label:"sensor(s) /\nactuator(s)",x:6,y:10,w:96,h:48},{id:"p",label:"processing\nunit",x:120,y:60,w:90,h:48,hi:1},{id:"m",label:"memory",x:6,y:112,w:96,h:40},{id:"c",label:"communication\nunit",x:228,y:10,w:96,h:48},{id:"pw",label:"power\nsource",x:228,y:112,w:96,h:44}],wires:[["s","p"],["p","s"],["m","p"],["p","c"],["pw","p"]],cap:"The five parts of a smart object around its processing unit."}}]
},

{ id:"T3", part:"Internet of Things", title:"IoT architectures: 3-layer, oneM2M, IoT World Forum 7 layers, fog",
  nutshell:"An **architecture** is how an IoT system is designed: how data is **transported, collected, analysed and acted upon**. The basic **3-layer** model is **perception, network, application**. Two standard architectures: **oneM2M** (ETSI; a common services layer) and the **IoT World Forum 7-layer** model (Cisco, IBM, Rockwell), whose **Layer 3 is edge / fog computing**.",
  explain:[
    "Driving forces behind IoT architecture: **scale, security, constrained devices, massive data, data analysis, support for legacy devices**. Single-purpose \"vertical\" apps create isolated **silos** without interoperability; standard architectures fix that.",
    {h:"Basic 3-layer architecture"},
    {table:{head:["Layer","Job"],rows:[["**Perception**","the physical layer: sensors gather information about the environment"],["**Network**","connects smart things, network devices and servers; transmits and processes sensor data"],["**Application**","delivers application-specific services to the user: smart home, smart city, smart health"]]}},
    {h:"oneM2M (ETSI)"},
    "Goal: a **common services layer** that can be embedded in field devices so they talk to application servers despite heterogeneous devices, software and access methods. Three domains: the **application** layer, the **services** layer, and the **network** layer (IoT devices and the communication network such as 802.15.4, LoRa, Wi-Fi). Use case: a security app sees the building is empty, so lights switch off and the air conditioning goes to a reduced setting.",
    {h:"IoT World Forum reference model (7 layers)"},
    {table:{head:["Layer","Name","Job"],rows:[["7","Collaboration and processes","people and business processes use and share the information"],["6","Application","software interprets data: monitor, control, report"],["5","Data abstraction","reconcile data formats, consistent semantics, check completeness"],["4","Data accumulation","capture and store data; turn event-based data into query-based processing"],["3","**Edge (fog) computing**","process data as early and as close to the edge as possible: filter and clean, reformat and compress, first processing (alerts, validation)"],["2","Connectivity","reliable, timely transmission"],["1","Physical devices and controllers","the \"things\", from tiny sensors to factory machines; generate data, can be queried and controlled"]]}},
    "Its advantages: splits the problem into smaller parts, different vendors can supply different layers, interfaces give interoperability, and a **tiered security** model is enforced at the transitions between layers. Control flows from the center to the edge.",
    {h:"Simplified IoT architecture"},
    "Two parallel stacks: the **core IoT functional stack** and the **IoT data management and compute stack** — the building blocks common to most IoT systems.",
    {note:"Memory hook for the 7 layers from the bottom: **P**lease **C**ome **E**at **A**ll **A**vailable **A**pple **C**ake — Physical, Connectivity, Edge, Accumulation, Abstraction, Application, Collaboration."}
  ],
  example:[
    "A factory temperature sensor (Layer 1) sends readings over Wi-Fi (Layer 2). A gateway drops duplicate readings and raises an alert above 80 °C (Layer 3, fog). The cloud database stores the history (Layer 4), merges it with data from another vendor's sensors (Layer 5), a dashboard shows it (Layer 6), and the maintenance team plans repairs from it (Layer 7)."
  ],
  exercises:[
    {q:"Name and describe the three layers of the basic IoT architecture.",a:["Perception: sensors gather data from the environment. Network: connects things, devices and servers and transmits/processes data. Application: delivers services to users (smart home, smart city…)."]},
    {q:"List the seven layers of the IoT World Forum model from bottom to top.",a:["1 Physical devices and controllers, 2 Connectivity, 3 Edge (fog) computing, 4 Data accumulation, 5 Data abstraction, 6 Application, 7 Collaboration and processes."]},
    {q:"What is fog (edge) computing and what three things does it do with data?",a:["Processing data as early and as close to the edge of the network as possible (IoTWF Layer 3). It reduces data by filtering and cleaning, reformats and compresses it, and does initial processing such as alerts and validation."]},
    {q:"Why was the basic 3-layer architecture not enough, and what problem do standard architectures solve?",a:["It did not address compatibility, security, reusability or heterogeneity. Vendor-specific vertical applications became isolated silos without interoperability; standards such as oneM2M and IoTWF define common layers and interfaces."]},
    {q:"Who proposed oneM2M and what is its main goal?",a:["ETSI (European Telecommunications Standards Institute). A **common services layer** embedded in field devices so they can communicate with application servers regardless of device, software or access method."]}
  ],
  real:"Smart home hubs do fog computing: they decide \"motion at night → light on\" locally instead of sending every motion event to the cloud and waiting.",
  visual:[{blocks:{w:300,h:304,nodes:[{id:"l7",label:"7 Collaboration & processes",x:30,y:4,w:240,h:34},{id:"l6",label:"6 Application",x:30,y:46,w:240,h:34},{id:"l5",label:"5 Data abstraction",x:30,y:88,w:240,h:34},{id:"l4",label:"4 Data accumulation",x:30,y:130,w:240,h:34},{id:"l3",label:"3 Edge (fog) computing",x:30,y:172,w:240,h:34,hi:1},{id:"l2",label:"2 Connectivity",x:30,y:214,w:240,h:34},{id:"l1",label:"1 Physical devices & controllers",x:30,y:256,w:240,h:34}],wires:[],cap:"The IoT World Forum reference model. Layer 3 is where fog computing happens."}}]
},

{ id:"T4", part:"Internet of Things", title:"IoT access technologies: range, bands, power, topology",
  nutshell:"Choosing how a thing connects depends on **range** (short: tens of metres; medium: tens to hundreds; long: over 1.6 km), **frequency band** (**licensed**: cellular, NB-IoT; **unlicensed ISM**: 2.4 GHz, 5 GHz, 915/868 MHz), **power consumption** (grid or battery), **topology** (star, mesh, peer-to-peer) and whether the nodes and network are **constrained** (low-power and lossy networks).",
  explain:[
    {h:"Range classes"},
    {table:{head:["Range","Distance","Examples"],rows:[["Short","tens of metres (a cable replacement)","Bluetooth (IEEE 802.15.1), visible light communication (802.15.7)"],["Medium","tens to hundreds of metres","Wi-Fi (802.11), 802.15.4 low-rate WPAN (Zigbee, Thread), 802.15.4g; wired: Ethernet (802.3), narrowband power-line (1901.2)"],["Long","over 1 mile (1.6 km)","2G/3G/4G, 802.11ah, LPWA (LoRaWAN, Sigfox, NB-IoT); wired: Ethernet over fibre, broadband PLC"]]}},
    {h:"Comparison from the slides"},
    {table:{head:["","Wi-Fi","BLE","Thread","Zigbee","LoRa","Sigfox"],rows:[["Max data rate","72 Mbps","2 Mbps","250 kbps","250 kbps","50 kbps","100 bps"],["Range","100 m","750 m","100 m","130 m","10 km","25 km"],["Topology","star","P2P / mesh","mesh / star","mesh / star","star of stars","star"],["Frequency","2.4 GHz","2.4 GHz","2.4 GHz","2.4 GHz","sub-1 GHz","sub-GHz"],["IP at the node","yes","no","yes","no","no","no"]]}},
    "The pattern to remember: **lower frequency and lower data rate → longer range and lower power**. Wi-Fi is fast but short and hungry; LoRa and Sigfox are slow but reach kilometres on a battery.",
    {h:"Frequency bands"},
    {ul:["**Licensed**: long-range, users subscribe to a service, interference protection. IoT examples: cellular (900–2100 MHz), NB-IoT (700–900 MHz).","**Unlicensed**: no guarantees or interference protection; the **ISM** (industrial, scientific, medical) bands: 2.4 GHz and 5 GHz (Wi-Fi, BLE, Zigbee), 915 MHz, 868 MHz (LoRa in Europe)."]},
    {h:"Power"},
    "Grid-powered nodes are not limited by power but are hard to place and move. **Battery-powered** nodes are flexible, so the technology must sleep most of the time. Current draw in the slides: sleeping, LoRaWAN **0.1 µA**, NB-IoT 3 µA, Bluetooth 9 µA, Zigbee 12 µA, Wi-Fi 30 µA; transmitting, Bluetooth 39 mA, Zigbee 52 mA, LoRaWAN 44 mA, NB-IoT 220 mA, Wi-Fi **251 mA**.",
    {h:"Topology"},
    "Three schemes: **star**, **mesh**, **peer-to-peer (cluster tree)**. Long- and short-range technologies are mostly **star**; medium-range uses star, peer-to-peer or mesh. IEEE 802.15.4, 802.15.4g and wired 1901.2a PLC are usually **mesh**; indoor Wi-Fi is mostly **star**. **FFD** (full-function device) implements all network functions; **RFD** (reduced-function device) only talks to its coordinator.",
    {h:"Constrained-node networks (LLNs)"},
    {ul:["Data rate from 100 bps to tens of Mbps, and the real **throughput** is lower than the data rate.","Latency and determinism: when latency matters, use **TSCH** (time-slotted channel hopping, 802.15.4e).","Overhead and payload: IPv6 needs a minimum **MTU of 1280 bytes**, but an 802.15.4 frame is at most **127 bytes** (leaving about 102 bytes for IPv6), and LoRaWAN payloads are 19–250 bytes. So the link layer must **fragment and compress** IPv6 — that is what **6LoWPAN** (IPv6 over low-power WPAN) does."]}
  ],
  example:[
    "Pick a technology. A soil sensor in a rice field 5 km from the farmhouse, running on a battery for years, sending one reading an hour: **LoRaWAN** (long range, star of stars, 0.1 µA sleep, sub-GHz). A security camera streaming video inside a house: **Wi-Fi** (72 Mbps, star, grid-powered)."
  ],
  exercises:[
    {q:"Give the three range classes with their distances and one technology each.",a:["Short: tens of metres, Bluetooth. Medium: tens to hundreds of metres, Wi-Fi or Zigbee. Long: over 1.6 km (1 mile), LoRaWAN, NB-IoT or 4G."]},
    {q:"What is the difference between licensed and unlicensed frequency bands? Name two unlicensed ISM bands.",a:["Licensed: regulated and paid for, users subscribe, interference protection, used for long-range cellular/NB-IoT. Unlicensed: free, no interference guarantees. ISM bands: 2.4 GHz, 5 GHz, 915 MHz, 868 MHz."]},
    {q:"Why does IPv6 need adapting for IEEE 802.15.4 networks? Give the numbers.",a:["IPv6 requires a minimum MTU of 1280 bytes, but an 802.15.4 frame is at most 127 bytes (about 102 bytes left for the IPv6 packet). The link layer must fragment and compress packets (6LoWPAN)."]},
    {q:"Which technology from the comparison table has the longest range, and which the highest data rate? What does this show?",a:["Longest range: **Sigfox**, 25 km (at only 100 bps). Highest data rate: **Wi-Fi**, 72 Mbps (only 100 m). Range and data rate trade off against each other."]},
    {q:"What are FFD and RFD?",a:["FFD (full-function device): implements the full network functions and can coordinate. RFD (reduced-function device): implements only a subset, just enough to talk to its coordinator."]},
    {q:"Using the slide's numbers, why is Wi-Fi a poor choice for a coin-cell sensor?",a:["Wi-Fi draws about 245–251 mA when awake or transmitting and 30 µA asleep, far more than Zigbee, BLE or LoRaWAN (0.1 µA asleep). A coin cell would die quickly."]}
  ],
  real:"Apple AirTags combine BLE (short range, to nearby phones) with the phones' own Internet connection: a low-power thing borrowing someone else's long-range link.",
  visual:[{blocks:{w:330,h:250,nodes:[{id:"w",label:"Wi-Fi\n72 Mbps · 100 m",x:4,y:4,w:118,h:40},{id:"b",label:"BLE\n2 Mbps · 750 m",x:56,y:54,w:118,h:40},{id:"z",label:"Zigbee\n250 kbps · 130 m",x:108,y:104,w:118,h:40},{id:"l",label:"LoRa\n50 kbps · 10 km",x:160,y:154,w:118,h:40,hi:1},{id:"s",label:"Sigfox\n100 bps · 25 km",x:208,y:204,w:118,h:40}],wires:[],cap:"Down the staircase the data rate falls. The kilometre-range, battery-friendly technologies (LoRa, Sigfox) are the slowest. Numbers from the slide's table."}}]
},

{ id:"T5", part:"Internet of Things", title:"Serial communication: UART and I²C (and the ESP8266 lab)",
  nutshell:"**Serial** communication sends **one bit at a time**. **Asynchronous** protocols (UART, RS-232, USB) have **no shared clock**, so both sides agree on a **baud rate** and use **start and stop bits**. **Synchronous** protocols (**I²C**, SPI) share a **clock line**. UART uses two wires (**TX, RX**); I²C uses two wires (**SDA** data, **SCL** clock) and **addresses** to talk to many devices.",
  explain:[
    {h:"UART: Universal Asynchronous Receiver Transmitter"},
    "One of the oldest computer interfaces (1960s). \"Universal\" because speed, data size and so on are **configurable**, but both sides must agree. **Baud rate** = symbols per second; bit rate = baud rate × bits per symbol (for UART usually equal). Common rates: 4800, **9600**, 19200, 38400.",
    {table:{head:["Frame part","Bits","Purpose"],rows:[["idle line","—","held **high** when nothing is sent"],["**start bit**","1 (low)","high → low transition says \"listen up\" and synchronises the receiver"],["**data bits**","5–9 (5–8 if parity is used)","the information, usually 8, **least significant bit first**"],["**parity bit**","0 or 1 (optional)","even or odd parity, detects single-bit errors"],["**stop bit(s)**","1 or 2 (high)","returns the line to idle; gives the receiver time before the next start bit"]]}},
    "Duplex modes: **simplex** (one direction only), **half duplex** (take turns), **full duplex** (both at once). The two baud rates may differ by **at most 10%**.",
    {h:"The 9600 8N1 example"},
    "9600 baud, **8** data bits, **N**o parity, **1** stop bit. One bit lasts 1/9600 s ≈ **104 µs**. Each byte travels as **10 bits** (start + 8 data + stop), so the useful rate is 9600 / 10 = **960 bytes per second**. Sending \"OK\" ('O' = 79 = 01001111, 'K' = 75 = 01001011) takes two frames.",
    {table:{head:["UART advantages","UART disadvantages"],rows:[["only two wires","data frame at most 9 bits"],["no clock signal needed","no multiple master–slave systems"],["parity bit for error checking","baud rates must be within 10%"],["frame structure can change if both sides agree; well documented",""]]}},
    "Used in GPS receivers, Bluetooth modules, GSM/GPRS modems, RFID. The first serial standard was **RS-232** (1962); faster modern serial standards include USB, HDMI, Ethernet, PCI Express, SATA, Thunderbolt.",
    {h:"I²C: Inter-Integrated Circuit"},
    {ul:["Created by **Philips Semiconductor in 1982** (now NXP); no licence needed since 2006.","**Synchronous**, two wires: **SDA** (serial data) and **SCL** (serial clock); one master can talk to many slaves by **address**.","Speeds: standard **100 kbps**, fast 400 kbps, fast-mode plus 1 Mbps, high speed 3.4 Mbps, ultra-fast 5 Mbps.","**START**: SDA goes high → low while SCL is high. **STOP**: SDA goes **low → high while SCL is high**; then the bus is idle.","A **7-bit address** plus a read/write bit. After each byte the receiver sends **ACK** (or **NACK**) in the 9th clock period. A NACK after the address means **no slave has that address**, so the master sends STOP.","Writing: master sends data, slave ACKs. Reading: slave sends data, **master** ACKs. Several data bytes can go in one message.","Arduino's **Wire** library uses 7-bit addresses; addresses 0–7 are reserved, so the first usable one is **8**."]},
    {h:"The ESP8266 smart-home lab"},
    "Five ESP8266 (NodeMCU) boards in a **star**: one local **server**, four clients with a light sensor, pulse sensor, vibration sensor and **DHT11** temperature–humidity sensor. Data goes to a **ThingSpeak** cloud channel using its **Write API key** and **Channel ID**. Programmed in the **Arduino IDE** (board \"NodeMCU 1.0 (ESP-12E Module)\", Adafruit DHT and Unified Sensor libraries; a USB-to-UART driver if the COM port is not found)."
  ],
  example:[
    "How long does it take to send 1 200 bytes at 19200 baud, 8N1? Each byte = 10 bits → 12 000 bits. 12 000 / 19 200 = **0.625 s**. With 8E1 (one parity bit) each byte is 11 bits: 13 200 / 19 200 = **0.6875 s**."
  ],
  exercises:[
    {q:"Explain the difference between synchronous and asynchronous serial communication, with two examples of each.",a:["Asynchronous: no shared clock; sender and receiver keep their own clocks at an agreed baud rate and synchronise on start bits (UART, RS-232, USB). Synchronous: a shared clock line times every bit (I²C, SPI)."]},
    {q:"Draw (describe) a UART frame for 8E1 and say what each part does.",a:["Idle high → start bit (low, signals a new frame) → 8 data bits, LSB first → even parity bit (makes the number of 1s even) → 1 stop bit (high, back to idle, gives the receiver time)."]},
    {q:"At 9600 baud with 8N1, how long is one bit, and how many bytes per second are transferred?",a:["1/9600 s ≈ **104 µs** per bit. 10 bits per byte → **960 bytes/s**."]},
    {q:"At 115200 baud, 8N1, how long does it take to send a 4 KB (4096-byte) file?",a:["4096 × 10 = 40 960 bits. 40 960 / 115 200 ≈ **0.356 s**."]},
    {q:"Why does UART need start and stop bits?",a:["With no clock, the receiver needs a transition to know a frame begins (start bit: high → low). The stop bit returns the line to idle so the next start bit is a visible transition, and gives the receiver time to handle the byte. They synchronise; they do not define the data length."]},
    {q:"Name I²C's two lines and describe the START and STOP conditions.",a:["SDA (data) and SCL (clock). START: SDA falls from high to low while SCL is high. STOP: SDA rises from low to high while SCL is high."]},
    {q:"In I²C, what does a NACK right after the address byte mean? Who sends the ACK when the master reads data?",a:["No slave exists with that address, so the master generates STOP. When the master reads, the slave sends the data and the **master** produces the ACK/NACK."]},
    {q:"List the five I²C speed modes.",a:["Standard 100 kbps, Fast 400 kbps, Fast-mode Plus 1 Mbps, High Speed 3.4 Mbps, Ultra-Fast 5 Mbps."]}
  ],
  real:"When you open the Serial Monitor in the Arduino IDE and pick 9600 baud, you are setting exactly this UART speed; a mismatched rate shows garbage characters.",
  visual:[{bitfield:{fields:[{name:"idle",w:1,val:"1"},{name:"start",w:1,val:"0"},{name:"'O' = 01001111, LSB first",w:8,val:"11110010"},{name:"stop",w:1,val:"1"}],cap:"9600 8N1: 10 bits per byte, each about 104 µs, so 960 bytes per second."}}]
},

{ id:"E1", part:"Exam prep", title:"Formula and fact sheet: everything to have in your head",
  nutshell:"The exam format is not announced yet, so prepare for **definitions, comparisons, short explanations and calculations**. This page collects every formula and the facts that are easiest to mix up. Cover the right column and recall it before each practice exam.",
  explain:[
    {h:"Calculations"},
    {table:{head:["Topic","Formula / method"],rows:[
      ["Cycle time","T = 1 / f (1 GHz ↔ 1 ns, 1 MHz ↔ 1 µs)"],
      ["Prefixes","memory: K = 2^{10}, M = 2^{20}, G = 2^{30}; speeds and disks: 10³, 10⁶, 10⁹"],
      ["Moore / Rock","N = N₀ · 2^{t/1.5} (transistors, t in years); fab cost doubles every 4 years"],
      ["Integer → base r","divide by r, remainders read **bottom to top**"],
      ["Fraction → base r","multiply by r, integer parts read **top to bottom**"],
      ["Binary ↔ hex / octal","groups of 4 / 3 bits, pad on the left"],
      ["Two's complement","flip all bits, add 1; range −2^{n−1} … 2^{n−1} − 1"],
      ["One's complement add","add, then carry the end carry around"],
      ["Overflow","carry into sign bit ≠ carry out"],
      ["IEEE 754 single","1 | 8 (bias 127) | 23, value = (−1)^{s} · 1.f · 2^{e−127}"],
      ["Parity","even: total number of 1s even"],
      ["Decoder / MUX","n inputs → 2ⁿ outputs; n data inputs need log₂ n select lines"],
      ["Perceptron","ŷ = f(Σ wᵢxᵢ + b)"],
      ["MLP counting","weights = Σ nᵢnᵢ₊₁, biases = number of neurons, parameters = weights + biases"],
      ["Gradient descent","w ← w − η ∂L/∂w; for ŷ = wx, L = (y − ŷ)²: ∂L/∂w = −2x(y − ŷ)"],
      ["CNN output","(W − F + 2P) / S + 1; same padding P = (F − 1)/2"],
      ["UART","bit time = 1 / baud; bits per byte = 1 start + data + parity + stop; bytes/s = baud / bits per byte"]]}},
    {h:"The most-confused pairs"},
    {table:{head:["Pair","The difference in one line"],rows:[
      ["IT vs IS","technology first vs business information first"],
      ["organisation vs architecture","how the hardware does it vs what the programmer sees"],
      ["microprogrammed vs hardwired","stored microprogram (flexible) vs circuits (fast)"],
      ["pre-test vs post-test loop","0 or more runs vs at least 1 run"],
      ["combinational vs sequential","no memory vs state + clock"],
      ["SR vs JK at 11","undefined vs toggle"],
      ["decoder vs MUX","bits → one active line vs select lines pick one input"],
      ["classification vs regression","category vs continuous value"],
      ["clustering vs association","group items vs find relationships"],
      ["IoT vs M2M","IP, Internet, open API, cloud vs point-to-point, proprietary"],
      ["IoT vs WSN","WSN + Internet + apps + cloud + analytics"],
      ["licensed vs unlicensed","paid, protected vs free ISM, no guarantees"],
      ["UART vs I²C","async, 2 wires TX/RX, point to point vs sync, SDA/SCL, addressed, many devices"]]}},
    {h:"How to answer"},
    {ul:["**Define, then example.** \"An algorithm is… For example…\" earns the definition point and the understanding point.","**Comparisons as a table** with 3–4 rows, even on paper.","**Calculations**: write the formula first, then numbers with units, then the answer underlined. A wrong final number with a correct method still earns method points.","**Lists from the slides** (7 steps of ML, 5 smart-object parts, 7 IoTWF layers, 4 flowchart structures) are easy points; drill them with the question bank."]}
  ],
  example:[
    "A typical mixed question: \"A 3.2 GHz CPU. (a) Cycle time? (b) Is it a von Neumann machine? Explain the bottleneck.\" Answer: (a) 1/(3.2 × 10⁹) = 0.3125 ns. (b) Yes if program and data share one memory and one CPU–memory path; that single path limits how fast instructions and data arrive (the von Neumann bottleneck), which caches reduce."
  ],
  exercises:[
    {q:"Without looking: write the output-size formula for a convolution, the IEEE 754 single fields with the bias, and the UART bytes-per-second formula.",a:["(W − F + 2P)/S + 1. 1 sign, 8 exponent (bias 127), 23 significand. Bytes/s = baud ÷ (1 start + data bits + parity bits + stop bits)."]},
    {q:"List from memory: the 7 steps of machine learning, the 5 parts of a smart object, the 4 flowchart structures, the 7 IoTWF layers.",a:["ML: gather data, prepare, choose model, train, evaluate, tune hyperparameters, predict. Smart object: sensors/actuators, processing unit, memory, communication unit, power source. Flowchart: sequence, decision, repetition, case. IoTWF: physical devices, connectivity, edge/fog, data accumulation, data abstraction, application, collaboration and processes."]},
    {q:"Explain in two lines each: pre-test vs post-test loop; combinational vs sequential circuit; IoT vs M2M.",a:["Pre-test checks before the body (may run 0 times); post-test checks after (runs at least once). Combinational output depends only on current inputs; sequential also on stored state and changes with the clock. IoT is IP-based, Internet-connected, open and cloud-scalable; M2M is point-to-point, often proprietary, works without the Internet."]}
  ],
  real:"Spend the last two days before the exam on the timed question bank and one written mock exam a day; recall beats re-reading for exam scores."
}
);
