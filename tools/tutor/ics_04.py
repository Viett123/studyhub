from h import w, code, table
C = {}
W = {"ics": C}

# ---------------- T1 IoT
C[("T1", 0)] = w(
 ["Start with what the network connects: everyday physical objects made smart.",
  "A smart object needs to sense or act, compute, remember, be powered and communicate.",
  "End with what they do: collect, exchange, analyse, respond."],
 [("Definition", "The network of smart physical objects (devices, vehicles, buildings) that collect and exchange data, analyse it and respond."),
  ("Components", "Sensors/actuators, a computation unit, memory, a power source, network connectivity.")],
 check="Five components; the same list appears again as the five characteristics in T2.",
 trap="Defining IoT as \"devices on Wi-Fi\".")

C[("T1", 1)] = w(
 ["The term is from 1999; the person worked on RFID.",
  "Before sensors, where did computers get their information?",
  "\"Brains without senses\": brains = computers, senses = sensors."],
 [("Who and when", "Kevin **Ashton**, **1999**."),
  ("Meaning", "Computers knew only what people typed in; with sensors they can gather information about the world themselves.")],
 check="IoT gives the brains their senses.",
 trap="Naming Tim Berners-Lee.")

C[("T1", 2)] = w(
 ["Compare them on: network type, protocols, need for the Internet, openness, scaling.",
  "IoT is built on IP and the Internet; M2M is usually direct between machines.",
  "Give at least four contrasts."],
 [("Network", "IoT: IP networks. M2M: mainly point-to-point."),
  ("Protocols", "IoT: IP-based. M2M: often proprietary."),
  ("Internet", "IoT needs it; M2M does not."),
  ("Openness", "IoT: open APIs, data shared with other apps. M2M: shared only between the parties."),
  ("Scale", "IoT scales via the cloud; M2M is limited.")],
 check="M2M is a direct machine conversation; IoT is machines on the open Internet.",
 trap="Saying M2M is wireless and IoT is wired.")

C[("T1", 3)] = w(
 ["What does a WSN consist of, and where does its data go?",
  "Does a WSN need a direct Internet connection?",
  "What does IoT add on top?"],
 [("WSN", "Sensors + a wireless network, reporting to a central node, without a direct Internet connection."),
  ("IoT adds", "The Internet, applications, cloud computing and data analytics.")],
 check="A WSN can be one part of an IoT system.",
 trap="Treating them as the same thing.")

C[("T1", 4)] = w(
 ["Think about the devices (small, battery-powered), the numbers (billions), and the data (huge, personal).",
  "Also: can devices from different makers talk to each other?",
  "Pick any five."],
 [("Devices", "Limited sensor resources; low-power networks."),
  ("Numbers", "Scale."),
  ("Data", "Privacy, security, big data and analytics."),
  ("Compatibility", "Interoperability.")],
 check="Seven are listed; any five count.",
 trap="Listing only security problems.")

C[("T1", 5)] = w(
 ["They are funny household items connected long before \"IoT\" existed.",
  "A drinks machine, a kitchen appliance, a coffee pot with a camera, and a fridge.",
  "Put them in date order."],
 [("Early 1980s", "The CMU Coca-Cola machine."),
  ("1990", "Romkey's toaster."),
  ("1991", "The Cambridge coffee-pot webcam."),
  ("Early 2000s", "LG's Internet refrigerator.")],
 check="All four came before or around Ashton's 1999 term.",
 trap="Swapping the toaster and the coffee pot.")

# ---------------- T2 ecosystem
C[("T2", 0)] = w(
 ["One turns the world into a signal; the other turns a signal into an effect in the world.",
  "Sensor: measures. Actuator: acts.",
  "Give two examples of each."],
 [("Sensor", "Measures a physical quantity and converts it to an analog or digital signal: DHT11 temperature sensor, PIR motion sensor."),
  ("Actuator", "Receives a control signal and produces a physical effect (motion, force): servo motor, relay, solenoid valve.")],
 check="A thermostat uses both: a sensor reads the temperature, an actuator switches the heater.",
 trap="Calling a relay a sensor.")

C[("T2", 1)] = w(
 ["Same five as the components of a smart object in T1.",
  "It must sense/act, think, remember, talk and be powered.",
  "Name each one."],
 [("1", "Sensor(s) and/or actuator(s)."),
  ("2", "Processing unit."),
  ("3", "Memory."),
  ("4", "Communication unit."),
  ("5", "Power source.")],
 check="Remove any one and the object stops being \"smart\".",
 trap="Listing the Internet as a characteristic.")

C[("T2", 2)] = w(
 ["Bottom to top: things that touch the world, the small computers controlling them, the connection, and the platform that manages it all.",
  "Say what each one does.",
  "The platform also handles data, analytics and security."],
 [("Sensors and actuators", "Gather data and act."),
  ("Microcontrollers", "Control the sensors and actuators, making them smart."),
  ("Internet connectivity", "Share data and commands."),
  ("Service platform", "Deploy and manage devices and applications, data, analytics and security.")],
 check="Four components, each with one job.",
 trap="Leaving out the service platform.")

C[("T2", 3)] = w(
 ["For each situation, name what physical quantity is measured, then a device that measures it.",
  "A still person: presence. Wind: a flow. Breath alcohol: a chemical. Rotation: motion.",
  "Use the slides' examples."],
 [("(a) Person standing still", "Occupancy → **radar sensor** (motion sensors miss still people)."),
  ("(b) Wind speed", "Flow → **anemometer**."),
  ("(c) Breath alcohol", "Chemical → **breathalyser**."),
  ("(d) Phone rotation", "Velocity/acceleration → **gyroscope**.")],
 check="PIR would fail in (a): it only detects movement.",
 trap="Using a PIR sensor for (a).")

C[("T2", 4)] = w(
 ["Ask what energy each actuator uses to move: electricity + motion, heat, a magnetic field, or fluid pressure.",
  "A bimetallic strip bends when heated.",
  "A solenoid is a coil producing a magnetic field."],
 [("DC motor", "**Electromechanical**."),
  ("Bimetallic strip", "**Smart material** (thermal)."),
  ("Linear solenoid", "**Electromagnetic**."),
  ("Pneumatic cylinder", "**Hydraulic/pneumatic**.")],
 check="Four different energy types for four actuators.",
 trap="Calling the solenoid electromechanical.")

C[("T2", 5)] = w(
 ["Think about where smart objects are heading: smaller or bigger? more or less power?",
  "Also processing and communication.",
  "Five trends."],
 [("Size", "Decreasing."),
  ("Power consumption", "Decreasing."),
  ("Processing power", "Increasing."),
  ("Communication capabilities", "Improving."),
  ("Communication standards", "Increasingly standardised.")],
 check="Smaller, more frugal, smarter, better connected, more standard.",
 trap="Saying cost per device increases.")

# ---------------- T3 architectures
C[("T3", 0)] = w(
 ["Bottom: where data is sensed. Middle: how it travels. Top: what users get.",
  "Name each layer.",
  "Give one sentence on each."],
 [("Perception", "Sensors gather data from the environment."),
  ("Network", "Connects things, devices and servers; transmits and processes data."),
  ("Application", "Delivers services to users: smart home, smart city…")],
 check="Data flows up from perception to application.",
 trap="Calling the bottom layer \"physical\" (that is the 7-layer model).")

C[("T3", 1)] = w(
 ["Bottom: the devices. Top: people and business processes.",
  "In between: connecting, processing at the edge, storing, abstracting, applications.",
  "Number them 1 to 7."],
 [("1", "Physical devices and controllers."),
  ("2", "Connectivity."),
  ("3", "Edge (fog) computing."),
  ("4", "Data accumulation."),
  ("5", "Data abstraction."),
  ("6", "Application."),
  ("7", "Collaboration and processes.")],
 check="Layer 3 (fog) processes before storage (layer 4).",
 trap="Swapping accumulation and abstraction.")

C[("T3", 2)] = w(
 ["Where is the data processed in fog computing: in a far-away cloud, or close to the devices?",
  "Which IoTWF layer is it?",
  "Three jobs: reduce, reformat, first processing."],
 [("Definition", "Processing data as early and as close to the network edge as possible (IoTWF layer 3)."),
  ("1", "Reduces data: filtering and cleaning."),
  ("2", "Reformats and compresses it."),
  ("3", "Initial processing: alerts and validation.")],
 terms=[("fog / edge computing", "computing done near the devices instead of in a distant cloud")],
 check="Less data sent upstream, faster reactions.",
 trap="Saying fog stores everything long-term.")

C[("T3", 3)] = w(
 ["What did the 3-layer model leave out?",
  "What happened when every vendor built its own vertical system?",
  "What do standard architectures define to fix that?"],
 [("Missing", "Compatibility, security, reusability, heterogeneity."),
  ("Result", "Vendor-specific vertical apps became isolated silos without interoperability."),
  ("Standards", "oneM2M and IoTWF define common layers and interfaces.")],
 check="Interoperability is the key word.",
 trap="Saying the 3-layer model was too slow.")

C[("T3", 4)] = w(
 ["oneM2M came from a European standards body for telecommunications.",
  "Its main idea is one layer that all devices share.",
  "What does that layer let devices do?"],
 [("Who", "**ETSI** (European Telecommunications Standards Institute)."),
  ("Goal", "A **common services layer** embedded in field devices, so they can talk to application servers regardless of device, software or access method.")],
 check="Common layer → any device, any server.",
 trap="Naming IEEE.")

# ---------------- T4 access technologies
C[("T4", 0)] = w(
 ["Short: a room. Medium: a building or campus. Long: across a town.",
  "Give the slides' distances.",
  "One technology for each."],
 [("Short", "Tens of metres: **Bluetooth**."),
  ("Medium", "Tens to hundreds of metres: **Wi-Fi** or **Zigbee**."),
  ("Long", "Over 1.6 km (1 mile): **LoRaWAN**, **NB-IoT** or **4G**.")],
 check="Range grows, data rate usually falls.",
 trap="Putting Zigbee in long range.")

C[("T4", 1)] = w(
 ["Licensed: you need permission and usually pay. Unlicensed: free to use.",
  "What do licensed users get in return?",
  "ISM = industrial, scientific and medical bands. Name two."],
 [("Licensed", "Regulated and paid; users subscribe; protected from interference; used for cellular/NB-IoT."),
  ("Unlicensed", "Free; no protection from interference."),
  ("ISM bands", "2.4 GHz, 5 GHz, 915 MHz, 868 MHz.")],
 check="Wi-Fi and Bluetooth live in the 2.4 GHz ISM band.",
 trap="Saying unlicensed bands are illegal.")

C[("T4", 2)] = w(
 ["Compare the smallest packet IPv6 must handle with the largest 802.15.4 frame.",
  "IPv6 minimum MTU: 1280 bytes. 802.15.4 frame: at most 127 bytes.",
  "What must the link layer do about the difference?"],
 [("IPv6 needs", "A minimum MTU of **1280 bytes**."),
  ("802.15.4 offers", "At most **127 bytes** per frame (about 102 left for the IPv6 packet)."),
  ("Fix", "Fragment and compress the packets: **6LoWPAN**.")],
 terms=[("MTU", "maximum transmission unit: the largest packet a link carries in one piece")],
 check="1280 / 102 ≈ 13 frames for one full-size packet without compression.",
 trap="Saying 802.15.4 frames are bigger.")

C[("T4", 3)] = w(
 ["Find the largest range in the table, and the largest data rate.",
  "Look at each winner's other number.",
  "What general rule does that show?"],
 [("Longest range", "**Sigfox**: 25 km, but only 100 bps."),
  ("Highest data rate", "**Wi-Fi**: 72 Mbps, but only 100 m."),
  ("Lesson", "Range and data rate trade off against each other.")],
 check="You can't have both: choose based on what the device sends.",
 trap="Saying Wi-Fi has the longest range.")

C[("T4", 4)] = w(
 ["F = full, R = reduced. Both are 802.15.4 device types.",
  "Which one can coordinate the network?",
  "What is the other one just able to do?"],
 [("FFD", "Full-function device: implements all network functions and can coordinate."),
  ("RFD", "Reduced-function device: only enough to talk to its coordinator.")],
 check="A battery sensor is usually an RFD.",
 trap="Saying an RFD can route for others.")

C[("T4", 5)] = w(
 ["Compare Wi-Fi's current with the others', awake and asleep.",
  "A coin cell holds very little energy.",
  "Use the slide's numbers."],
 [("Wi-Fi", "About 245–251 mA awake/transmitting, 30 µA asleep."),
  ("Others", "Zigbee, BLE, LoRaWAN: far less; e.g. 0.1 µA asleep."),
  ("Conclusion", "A coin cell running Wi-Fi would die quickly.")],
 check="30 µA asleep is 300 × the 0.1 µA of the low-power options.",
 trap="Only mentioning range.")

# ---------------- T5 serial communication
C[("T5", 0)] = w(
 ["The difference is whether there is a shared clock wire.",
  "Without a clock, both sides must agree on a speed and use start bits.",
  "Give two examples of each."],
 [("Asynchronous", "No shared clock: each side keeps its own at an agreed baud rate and syncs on start bits. Examples: **UART, RS-232, USB**."),
  ("Synchronous", "A shared clock line times every bit. Examples: **I²C, SPI**.")],
 check="I²C has an SCL (clock) wire; UART has only TX and RX.",
 trap="Calling USB synchronous.")

C[("T5", 1)] = w(
 ["8E1 = 8 data bits, Even parity, 1 stop bit.",
  "The line idles high; a frame starts with a drop to low.",
  "Data is sent least significant bit first."],
 [("Idle", "Line high."),
  ("Start bit", "Low: signals a new frame."),
  ("Data", "8 bits, LSB first."),
  ("Parity", "Even parity bit: makes the number of 1s even."),
  ("Stop bit", "High: back to idle, gives the receiver time.")],
 check="Total 11 bits per character for 8E1.",
 trap="Sending the MSB first.")

C[("T5", 2)] = w(
 ["Baud = bits per second, so one bit lasts 1/baud seconds.",
  "8N1 sends 1 start + 8 data + 1 stop = 10 bits per byte.",
  "Bytes per second = baud / 10."],
 [("Bit time", "1 / 9600 s ≈ **104 µs**."),
  ("Bits per byte", "10."),
  ("Bytes per second", "9600 / 10 = **960**.")],
 check="Only 80% of the bits are data (8 of 10).",
 trap="Dividing by 8 and getting 1200.")

C[("T5", 3)] = w(
 ["How many bits does one byte cost in 8N1?",
  "Total bits = bytes × 10.",
  "Time = total bits / baud."],
 [("Bits", "4096 × 10 = 40 960."),
  ("Time", "40 960 / 115 200 ≈ **0.356 s**.")],
 check="115 200 baud ≈ 11 520 bytes/s; 4096 / 11 520 ≈ 0.356. ✓",
 trap="Using 8 bits per byte (0.284 s).")

C[("T5", 4)] = w(
 ["UART has no clock. How does the receiver know a byte is starting?",
  "The line idles high. What does a start bit do?",
  "What would happen without a stop bit returning the line high?"],
 [("Start bit", "A high → low transition tells the receiver a frame begins."),
  ("Stop bit", "Returns the line to idle (high) so the next start bit is a visible edge, and gives time to handle the byte."),
  ("Not for length", "They synchronise; they do not define the data length.")],
 check="Two bytes in a row without a stop bit could hide the next start edge.",
 trap="Saying they mark how many data bits follow.")

C[("T5", 5)] = w(
 ["One line carries data, the other the clock.",
  "START and STOP both happen while the clock line is high.",
  "Which way does SDA move for each?"],
 [("Lines", "**SDA** (data) and **SCL** (clock)."),
  ("START", "SDA falls high → low while SCL is high."),
  ("STOP", "SDA rises low → high while SCL is high.")],
 check="Normal data bits only change while SCL is low, so these are unmistakable.",
 trap="Swapping START and STOP.")

C[("T5", 6)] = w(
 ["After the address byte, the addressed slave should acknowledge.",
  "No acknowledgement means…?",
  "When the master reads, who receives the data, and so who acknowledges?"],
 [("NACK after address", "No slave has that address; the master generates STOP."),
  ("Master reading", "The slave sends the data, so the **master** produces the ACK/NACK.")],
 check="The receiver of each byte always sends the ACK.",
 trap="Saying the slave always sends the ACK.")

C[("T5", 7)] = w(
 ["Start at 100 kbps and go up.",
  "Two \"fast\" modes, then a high-speed one, then the fastest.",
  "Five modes."],
 [("Standard", "100 kbps."),
  ("Fast", "400 kbps."),
  ("Fast-mode Plus", "1 Mbps."),
  ("High Speed", "3.4 Mbps."),
  ("Ultra-Fast", "5 Mbps.")],
 check="Each mode is faster than the one before.",
 trap="Putting High Speed above Ultra-Fast.")

# ---------------- E1 recall sheet
C[("E1", 0)] = w(
 ["Convolution output: input width minus filter size, plus padding on both sides, divided by stride, plus one.",
  "IEEE single: 1 + 8 + 23 bits; the bias is 2⁷ − 1.",
  "UART: count all the bits that make up one byte's frame."],
 [("Convolution", "(W − F + 2P) / S + 1."),
  ("IEEE 754 single", "1 sign, 8 exponent (bias 127), 23 significand."),
  ("UART", "Bytes/s = baud ÷ (1 start + data bits + parity bits + stop bits).")],
 check="8N1 at 9600 baud: 9600 / 10 = 960 bytes/s.",
 trap="Forgetting the + 1 in the convolution formula.")

C[("E1", 1)] = w(
 ["ML: from data to prediction, 7 steps. Smart object: 5 parts. Flowcharts: 4 structures. IoTWF: 7 layers.",
  "Say each list aloud in order before checking.",
  "Look up only the ones you missed."],
 [("ML", "Gather data, prepare, choose model, train, evaluate, tune hyperparameters, predict."),
  ("Smart object", "Sensors/actuators, processing unit, memory, communication unit, power source."),
  ("Flowchart", "Sequence, decision, repetition, case."),
  ("IoTWF", "Physical devices, connectivity, edge/fog, data accumulation, data abstraction, application, collaboration and processes.")],
 check="Count: 7, 5, 4, 7.",
 trap="Mixing the IoTWF layers with the 3-layer model.")

C[("E1", 2)] = w(
 ["For each pair, say where the key difference lies.",
  "Loops: where is the test? Circuits: is there memory? IoT vs M2M: Internet and openness.",
  "Two lines each."],
 [("Loops", "Pre-test checks before the body (may run 0 times); post-test checks after (runs at least once)."),
  ("Circuits", "Combinational: output from current inputs only. Sequential: also from stored state, changes with the clock."),
  ("IoT vs M2M", "IoT: IP-based, Internet-connected, open, cloud-scalable. M2M: point-to-point, often proprietary, works without the Internet.")],
 check="Each answer names the one feature that separates the two.",
 trap="Listing features without contrasting them.")
