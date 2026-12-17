from h import mq
Q = {}
M = {"ics": Q}

Q["i120"] = mq(["He was at Dartmouth; the year is in the mid-1950s.", "Turing wrote about thinking machines earlier but didn't coin the term."],
 [("Who", "John McCarthy coined \"artificial intelligence\"."), ("When", "**1955**: \"the science and engineering of making intelligent machines\".")],
 ["Turing proposed the imitation game (1950) but didn't coin the term.", "Wrong person and year.", "Hinton is linked to backpropagation (1986)."])
Q["i121"] = mq(["Each of these does one kind of task.", "Which kind of AI is the only one that exists today?"],
 [("Property", "Each system does one specific task."), ("Match", "**ANI** (narrow AI).")],
 ["AGI would do anything a human can.", "ASI would surpass humans.", "They are AI: narrow AI."])
Q["i122"] = mq(["Narrow, General, Super: which means \"as broad as a human\"?", "G = general."],
 [("Definitions", "ANI = one task; AGI = anything a human can; ASI = far beyond humans."), ("Match", "**AGI**.")],
 ["ANI is task-specific.", "ASI goes beyond humans.", "ML is a method, not a level of AI."])
Q["i123"] = mq(["Five games were played; Lee Sedol won one.", "100–0 was a different match."],
 [("Match", "AlphaGo vs Lee Sedol (2016): **4–1**."), ("Don't mix", "AlphaGo Zero later beat AlphaGo 100–0.")],
 ["That is AlphaGo Zero vs AlphaGo.", "Wrong score.", "Lee Sedol won one game."])
Q["i124"] = mq(["Three capabilities: learning, perception, cognition.", "Hearing speech is like a sense."],
 [("Definitions", "Perception = making sense of signals (sound, images); learning = improving from data; cognition = reasoning with knowledge."), ("Match", "Speech-to-text → **perception**.")],
 ["Learning means improving with experience.", "Cognition is reasoning with knowledge.", "Reinforcement is a learning type, not a capability."])
Q["i125"] = mq(["The real factors: data, computing power, algorithms.", "Which option has nothing to do with AI?"],
 [("The factors", "Data, hardware/computing power, algorithms (plus community, tools, investment)."), ("Odd one out", "**Cheaper keyboards**.")],
 ["Data is a factor.", "Computing power is a factor.", "Algorithms are a factor."])
Q["i126"] = mq(["The 7 steps: gather, prepare, choose model, train, evaluate, tune, predict.", "Which option is not on the list?"],
 [("The list", "Gather, prepare, choose model, train, evaluate, tune hyperparameters, predict."), ("Odd one out", "**Compiling the model to assembly**.")],
 ["Step 2.", "Step 6.", "Step 5."])
Q["i127"] = mq(["Labelled data = the answers are given.", "A teacher supervising with answers."],
 [("Clue", "Desired outputs are given."), ("Match", "**Supervised learning**.")],
 ["Unsupervised has no labels.", "Reinforcement learns from rewards.", "Not one of the three types in the course."])
Q["i128"] = mq(["Is a price a category or a number?", "Numbers → regression."],
 [("Output type", "A continuous number (dollars)."), ("Match", "**Regression**.")],
 ["Classification predicts a category.", "Clustering groups unlabelled data.", "Association finds items that go together."])
Q["i129"] = mq(["Its output is always between 0 and 1.", "Then compared with a threshold to classify."],
 [("Output", "**A probability**."), ("Use", "Classification: e.g. above 0.5 → spam.")],
 ["That is linear regression.", "That is clustering.", "That is reinforcement learning."])
Q["i130"] = mq(["No labels → unsupervised.", "Making groups of similar things."],
 [("Clue", "No labels, find groups."), ("Match", "**Clustering (unsupervised)**.")],
 ["Classification needs labels.", "Regression predicts numbers.", "Reinforcement uses rewards."])
Q["i131"] = mq(["Which items go together?", "Not groups of customers, but links between products."],
 [("Clue", "A relationship between items (bread → butter)."), ("Match", "**Association**.")],
 ["Clustering groups similar items.", "Regression predicts numbers.", "Classification predicts categories."])
Q["i132"] = mq(["The rule for picking an action.", "Agent acts, environment responds, reward is feedback, policy is…"],
 [("Definitions", "Agent = learner; environment = world; reward = feedback; policy = how to choose an action in a state."), ("Match", "**Policy**.")],
 ["Reward is the feedback.", "Environment is the world.", "Agent is the learner."])
Q["i133"] = mq(["Who acts and learns in the example?", "The house is the environment."],
 [("Map", "The cat acts and learns; the house is the environment."), ("Match", "**Agent**.")],
 ["The house is the environment.", "Policy is the cat's way of choosing.", "State is the cat's situation."])
Q["i134"] = mq(["The lab gave a minimum per class.", "Dozens, not thousands."],
 [("Recommendation", "At least **30** samples per class."), ("Plus", "A background class for \"no object\".")],
 ["Too few.", "More than needed as a minimum.", "Far more than needed."])
Q["i135"] = mq(["Two files: the trained model and the class names.", "Keras models use the .h5 format."],
 [("What you need", "The trained network and the names of your classes."), ("Files", "**keras_model.h5** (model) and **labels.txt** (class names).")],
 ["Not a Keras export.", "Not a Keras export.", "The export includes labels too."])
Q["i136"] = mq(["1957, a psychologist at Cornell.", "Minsky later wrote about its limits."],
 [("Answer", "**Rosenblatt**."), ("Context", "Minsky and Papert (1969) showed its limits.")],
 ["Showed its limits in 1969.", "Known for backpropagation (1986).", "Coined \"AI\" (1955)."])
Q["i137"] = mq(["Rumelhart, Hinton and Williams.", "Mid-1980s."],
 [("Answer", "**1986**.")] + [("Context", "The algorithm made multi-layer networks trainable.")],
 ["That is the perceptron.", "That is Minsky and Papert's book.", "That is AlexNet."])
Q["i138"] = mq(["Algorithms were old; data became big; what else changed?", "GPUs."],
 [("Formula", "Deep learning = known algorithms + **computing power** + big data.")] + [("Why", "GPUs let old algorithms run at scale.")],
 ["The maths was mostly known.", "Not used.", "Expert rules are a different approach."])
Q["i139"] = mq(["ReLU(z) = max(0, z).", "Which is bigger: 0 or −2?"],
 [("Apply", "max(0, −2) = **0**.")] + [("Rule", "ReLU zeroes every negative input.")],
 ["ReLU removes negatives.", "That is |z|.", "Not ReLU."])
Q["i140"] = mq(["Sigmoid squashes any number into a range.", "Its output is a probability."],
 [("Range", "**(0, 1)**."), ("Contrast", "tanh gives (−1, 1); ReLU gives [0, ∞).")],
 ["That is tanh.", "That is ReLU.", "That is a step function."])
Q["i141"] = mq(["Weights between layers = size × next size.", "Two gaps: 4→5 and 5→3."],
 [("4 → 5", "20."), ("5 → 3", "15."), ("Total", "**35**.")],
 ["4 + 5 + 3.", "Only the first gap.", "That includes the 8 biases."])
Q["i142"] = mq(["Weights: 35.", "One bias per non-input neuron: 5 + 3."],
 [("Weights", "35."), ("Biases", "8."), ("Total", "**43**.")],
 ["Weights only.", "Added biases for the inputs too.", "Not a valid count."])
Q["i143"] = mq(["z = w₁x₁ + w₂x₂ + b.", "Step: 1 if z ≥ 0."],
 [("Compute", "0.5·2 + (−1)·1 + 0.2 = 0.2."), ("Activate", "0.2 ≥ 0 → **1**.")],
 ["z is positive."])
Q["i144"] = mq(["M L P.", "Layers of perceptrons."],
 [("Expand", "**Multi-layer perceptron**: input, hidden and output layers.")] + [("Link", "Each neuron is a perceptron.")],
 ["Not the meaning.", "Not the meaning.", "Not the meaning."])
Q["i145"] = mq(["The gradient points uphill. Which way do you move?", "Subtract a small step."],
 [("Rule", "**w ← w − η·∂L/∂w**."), ("Why", "Moving against the gradient lowers the loss.")],
 ["Moves uphill.", "Forgets the old w.", "Not gradient descent."])
Q["i146"] = mq(["L2 = squared.", "Error y − ŷ, then square."],
 [("Formula", "**(y − ŷ)²**.")] + [("Others", "L1 = |y − ŷ|; hinge = max(0, 1 − yŷ); zero-one = 0/1.")],
 ["That is L1.", "That is hinge.", "That is zero-one."])
Q["i147"] = mq(["Chain rule: derivative of the square, times the derivative of the inside.", "d(y − wx)/dw = −x."],
 [("Outer", "2(y − ŷ)."), ("Inner", "∂(y − wx)/∂w = −x."), ("Product", "**−2x(y − ŷ)**.")],
 ["Missing −x.", "Missing x.", "Not a derivative."])
Q["i148"] = mq(["Predict ŷ = wx first.", "Gradient = −2x(y − ŷ); then w − η·gradient."],
 [("Predict", "ŷ = 0.5 × 2 = 1.0; error 0.9."), ("Gradient", "−2 × 2 × 0.9 = −3.6."), ("Update", "0.5 − 0.05 × (−3.6) = 0.5 + 0.18 = **0.68**.")],
 ["Sign of the gradient flipped.", "No update made.", "Learning rate doubled."])
Q["i149"] = mq(["Derivatives multiplied layer by layer backwards.", "Which rule of calculus multiplies derivatives?"],
 [("Answer", "**The chain rule**.")] + [("How", "Multiply local derivatives from the loss back to each weight.")],
 ["Not how gradients are computed.", "A numerical integration method.", "Not used."])
Q["i150"] = mq(["Huge steps downhill.", "Do you land at the bottom?"],
 [("Effect", "Steps jump past the minimum."), ("Answer", "**Overshoot and diverge**.")],
 ["It keeps going.", "Less accurate.", "No effect on memory."])
Q["i151"] = mq(["Start with W − F, adjust for padding on both sides.", "Divide by stride, then + 1."],
 [("Formula", "**(W − F + 2P)/S + 1**.")] + [("Check", "7, 3, 0, 2 → 3.")],
 ["Signs flipped.", "Not the formula.", "Not the formula."])
Q["i152"] = mq(["(W − F + 2P)/S + 1.", "W = 32, F = 5, P = 0, S = 1."],
 [("Compute", "(32 − 5)/1 + 1 = **28**.")] + [("Answer", "28 × 28.")],
 ["Forgot the + 1.", "That needs padding 2.", "Wrong arithmetic."])
Q["i153"] = mq(["(W − F + 2P)/S + 1.", "W = 7, F = 3, S = 2."],
 [("Compute", "(7 − 3)/2 + 1 = **3**.")] + [("Answer", "3 × 3.")],
 ["That is stride 1.", "Forgot the + 1.", "Wrong arithmetic."])
Q["i154"] = mq(["Same size with stride 1: P = (F − 1)/2.", "F = 5."],
 [("Compute", "(5 − 1)/2 = **2**.")] + [("Check", "(W − 5 + 4)/1 + 1 = W.")],
 ["Equal to the filter size.", "That is for a 3 × 3 filter.", "No padding shrinks the output."])
Q["i155"] = mq(["Max pooling keeps one value per window.", "Which one?"],
 [("Rule", "Keep the largest."), ("Answer", "**8**.")],
 ["That is average pooling.", "That is the smallest.", "That is the sum."])
Q["i156"] = mq(["Neurons randomly skipped during training.", "Stops the network relying on particular neurons."],
 [("Purpose", "**Reduce overfitting**.")] + [("How", "Each input meets a slightly different network.")],
 ["Not its purpose (it is off at inference).", "No effect on image size.", "Not related to the loss."])
Q["i157"] = mq(["Activations have width, height and depth.", "Filters reuse the same weights everywhere."],
 [("Answer", "**3-D activations and weight sharing**.")] + [("Why", "Far fewer parameters than fully connected layers.")],
 ["They have weights.", "They have many layers.", "That describes recurrent networks."])
Q["i158"] = mq(["More training images made from the existing ones.", "Flips, crops, colour changes."],
 [("Answer", "**Data augmentation**.")] + [("Why", "More varied data → less overfitting.")],
 ["That would make it a different network.", "Nothing would be learned.", "One image is not enough."])
Q["i159"] = mq(["1999, an RFID researcher.", "Romkey's toaster was 1990, but he didn't coin the term."],
 [("Answer", "**Kevin Ashton, 1999**.")] + [("Meaning", "Giving computers senses.")],
 ["He connected the toaster in 1990.", "He coined \"AI\".", "He created the Web."])
Q["i160"] = mq(["Objects that were never meant to be online.", "Three words starting with \"connect\"."],
 [("Answer", "**Connect the unconnected**.")] + [("Meaning", "Bring everyday objects onto the network.")],
 ["Not the goal.", "IoT needs the Internet.", "The opposite."])
Q["i161"] = mq(["M2M = direct machine to machine.", "Does it need the Internet?"],
 [("M2M", "**Mainly point-to-point, no Internet needed**."), ("IoT", "IP, Internet, open APIs, cloud scalability.")],
 ["That is IoT.", "That is IoT.", "That is IoT."])
Q["i162"] = mq(["One machine reporting directly to one system.", "Not a smart home or a wearable."],
 [("Answer", "**M2M**.")] + [("IoT examples", "Smart home, wearables.")],
 ["IoT examples are smart homes and wearables.", "A WSN is a sensor network.", "Edge computing processes near devices."])
Q["i163"] = mq(["Start from a wireless sensor network.", "Add Internet, apps, cloud, analytics."],
 [("Formula", "**WSN + Internet + apps + cloud computing + data analytics**.")] + [("Contrast", "A WSN alone reports to a central node.")],
 ["Sensors are essential.", "IoT needs the Internet.", "IoT needs devices."])
Q["i164"] = mq(["Students checking whether drinks were cold.", "Early 1980s, a drinks machine."],
 [("Answer", "**A Coca-Cola vending machine**.")] + [("Timeline", "Toaster 1990, coffee pot 1991, fridge early 2000s.")],
 ["Romkey, 1990.", "Cambridge, 1991.", "LG, early 2000s."])
Q["i165"] = mq(["The real challenges: sensors, scale, power, privacy, security, data, interoperability.", "Which option is not a technical challenge at all?"],
 [("Odd one out", "**Too few people using smartphones** is not on the list.")] + [("Real ones", "Interoperability, security, low-power networks…")],
 ["A listed challenge.", "A listed challenge.", "A listed challenge."])
Q["i166"] = mq(["Five: sense/act, process, remember, communicate, power.", "Which option is missing from that list?"],
 [("The five", "Sensors/actuators, processing unit, memory, communication unit, power source."), ("Odd one out", "**A display screen**.")],
 ["One of the five.", "One of the five.", "One of the five."])
Q["i167"] = mq(["PIR = passive infrared.", "It reacts to warm bodies moving."],
 [("Answer", "**Motion**.")] + [("Limit", "A person standing still is missed.")],
 ["Humidity sensors (e.g. DHT11).", "Pressure sensors.", "Radiation sensors."])
Q["i168"] = mq(["Motion sensors need movement.", "Which type senses presence?"],
 [("Answer", "**Occupancy sensor** (e.g. radar).")] + [("Contrast", "A PIR motion sensor misses a still person.")],
 ["Needs movement.", "Senses sound.", "Senses fluid flow."])
Q["i169"] = mq(["Anemometer measures wind speed.", "Wind = moving air."],
 [("Answer", "**Flow** sensor.")] + [("Why", "It measures air flow.")],
 ["Pressure sensors measure force per area.", "Humidity measures moisture.", "Light sensors measure light."])
Q["i170"] = mq(["Electricity makes it spin: electrical + mechanical.", "A solenoid is the electromagnetic example."],
 [("Answer", "**Electromechanical**.")] + [("Contrast", "Linear solenoid = electromagnetic.")],
 ["That is the solenoid.", "Uses fluid pressure.", "Uses a material property."])
Q["i171"] = mq(["It bends when heated.", "The material itself does the work."],
 [("Answer", "**Smart-material (thermal) actuator**.")] + [("Mechanism", "Two metals expand differently.")],
 ["No motor or linkage.", "No air pressure.", "No electric drive."])
Q["i172"] = mq(["Sensors sense, actuators…", "Signal in, physical effect out."],
 [("Answer", "**Turns a control signal into a physical effect such as motion**.")] + [("Example", "Servo, relay, solenoid valve.")],
 ["That is a sensor.", "That is memory.", "That is a router."])
Q["i173"] = mq(["Smart objects are getting smaller and more frugal.", "Which option matches?"],
 [("Trends", "Size ↓, power ↓, processing ↑, communication better and more standard."), ("Match", "**Power consumption is decreasing**.")],
 ["Size is decreasing.", "Processing power is increasing.", "It is becoming more standardised."])
Q["i174"] = mq(["A gateway sits between two kinds of network.", "e.g. Zigbee on one side, Ethernet on the other."],
 [("Answer", "**Two-way communication between IoT protocols and other networks**.")] + [("Extras", "It can also do edge processing and security.")],
 ["Not manufacturing.", "That is an application.", "That is a cloud task."])
Q["i175"] = mq(["Sensors at the bottom, users at the top.", "Something in between carries data."],
 [("Answer", "**Perception, network, application**.")] + [("Perception", "= the sensors.")],
 ["Those are OSI layers.", "Not the model's names.", "Those are computing locations."])
Q["i176"] = mq(["Count from the bottom: devices, connectivity, …", "Edge processing comes right after connecting."],
 [("Layers", "1 devices, 2 connectivity, **3 edge (fog)**, 4 accumulation…")] + [("Answer", "Layer 3.")],
 ["Connectivity.", "Data accumulation.", "Physical devices."])
Q["i177"] = mq(["Layer 4 stores; layer 5 makes the data consistent.", "\"Abstraction\" hides format differences."],
 [("Answer", "**Layer 5: Data abstraction**.")] + [("Contrast", "Layer 4 captures and stores.")],
 ["Stores the data.", "Uses the data.", "Moves the data."])
Q["i178"] = mq(["A European telecommunications standards body.", "Four letters starting with E."],
 [("Answer", "**ETSI**.")] + [("Name", "European Telecommunications Standards Institute.")],
 ["IEEE writes 802.x standards.", "Not alone.", "ITU is international telecoms."])
Q["i179"] = mq(["One layer shared by all devices.", "So different devices can talk to servers."],
 [("Answer", "**A common services layer embedded in field devices**.")] + [("Why", "Heterogeneous devices can reach application servers.")],
 ["Not a Wi-Fi standard.", "Not a language.", "It builds on IP."])
Q["i180"] = mq(["Processing close to the sensors.", "IoTWF layer 3."],
 [("Answer", "**Fog (edge) computing**.")] + [("Jobs", "Filter, clean, compress, first alerts.")],
 ["That is layer 5.", "That is layer 7.", "That is the sensor layer."])
Q["i181"] = mq(["The top is about people and business.", "Above applications."],
 [("Answer", "**Collaboration and processes**.")] + [("Order", "6 application, 7 collaboration and processes.")],
 ["Layer 6.", "Layer 4.", "Layer 1."])
Q["i182"] = mq(["Short = tens of metres, medium = up to hundreds.", "Long is about a mile."],
 [("Answer", "More than **1.6 km (1 mile)**.")] + [("Examples", "LoRaWAN, NB-IoT, 4G.")],
 ["Medium range.", "Short range.", "Still medium."])
Q["i183"] = mq(["Range and data rate trade off.", "The slowest technology reaches furthest."],
 [("Answer", "**Sigfox (25 km)**, at only 100 bps.")] + [("Lesson", "Range costs data rate.")],
 ["10 km.", "100 m.", "130 m."])
Q["i184"] = mq(["Short range, high speed.", "The one in your home."],
 [("Answer", "**Wi-Fi (72 Mbps)**, only about 100 m.")] + [("Lesson", "Speed costs range and power.")],
 ["2 Mbps.", "250 kbps.", "50 kbps."])
Q["i185"] = mq(["ISM bands are free to use.", "Wi-Fi and Bluetooth use one."],
 [("Answer", "**2.4 GHz**.")] + [("Others", "868 MHz, 915 MHz and 5 GHz are ISM too.")],
 ["Licensed cellular.", "Licensed NB-IoT.", "Licensed bands are not ISM."])
Q["i186"] = mq(["Europe's sub-GHz ISM band.", "Other regions use 915 MHz."],
 [("Answer", "**868 MHz**.")] + [("Elsewhere", "915 MHz.")],
 ["Wi-Fi/BLE band.", "Wi-Fi band.", "Not LoRa."])
Q["i187"] = mq(["The frame is tiny compared with 1280.", "Just over 100 bytes."],
 [("Answer", "**127 bytes**.")] + [("Consequence", "6LoWPAN fragments and compresses IPv6.")],
 ["That is Ethernet.", "Not 802.15.4.", "Not 802.15.4."])
Q["i188"] = mq(["Which technology is designed for years on a battery?", "A fraction of a microamp asleep."],
 [("Answer", "**LoRaWAN (0.1 µA)**.")] + [("Contrast", "Wi-Fi sleeps at 30 µA.")],
 ["Much higher.", "Higher.", "Higher."])
Q["i189"] = mq(["Indoor Wi-Fi: every device talks to one access point.", "One centre, many spokes."],
 [("Answer", "**Star**.")] + [("Contrast", "802.15.4 networks are usually mesh.")],
 ["Usual for 802.15.4.", "Not typical for Wi-Fi.", "Not used here."])
Q["i190"] = mq(["R = reduced.", "Only enough to talk to its coordinator."],
 [("Answer", "**RFD** (reduced-function device).")] + [("Contrast", "FFD = full-function device.")],
 ["Full-function device.", "A type of network.", "A packet size limit."])
Q["i191"] = mq(["Low power, lossy links.", "Three letters, starting with L."],
 [("Answer", "**Low-power and lossy networks (LLNs)**.")] + [("Traits", "Low data rates, latency, small payloads.")],
 ["A LAN is not defined by constraints.", "Not related.", "Not related."])
Q["i192"] = mq(["UART has only TX and RX.", "Is there a clock wire?"],
 [("Answer", "**Asynchronous serial, no shared clock**.")] + [("Sync", "Both sides agree on the baud rate.")],
 ["That is I²C/SPI.", "It is serial.", "It is wired."])
Q["i193"] = mq(["A start bit is a transition from idle.", "The start bit pulls the line low."],
 [("Answer", "**High**.")] + [("Why", "So the start bit is a visible high → low edge.")],
 ["The start bit is low.", "Not a UART level.", "Not defined."])
Q["i194"] = mq(["Bit time = 1 / baud.", "1 / 9600 s in µs."],
 [("Compute", "1 / 9600 ≈ 0.000104 s = **104 µs**.")] + [("Check", "9600 × 104 µs ≈ 1 s.")],
 ["Off by about 100.", "Off by 100.", "Off by about 10."])
Q["i195"] = mq(["8N1 = 1 start + 8 data + 1 stop.", "Bytes/s = baud / 10."],
 [("Bits per byte", "10."), ("Compute", "9600 / 10 = **960**.")],
 ["Used 8 bits per byte.", "That is bits per second.", "Used 9 bits."])
Q["i196"] = mq(["8E1: 8 data, Even parity, 1 stop.", "Plus the start bit."],
 [("Count", "1 + 8 + 1 + 1 = **11**.")] + [("Baud irrelevant", "The baud rate doesn't change the count.")],
 ["Forgot the parity bit.", "Forgot the start and stop bits.", "Counted two stop bits."])
Q["i197"] = mq(["No shared clock, so the two clocks must be close.", "The slides give a tolerance."],
 [("Answer", "**10%**.")] + [("Note", "A disadvantage of UART.")],
 ["Stricter than the slides.", "Far too loose.", "Some difference is tolerated."])
Q["i198"] = mq(["Both directions at the same time.", "Half = take turns; simplex = one way."],
 [("Answer", "**Full duplex**.")] + [("Contrast", "Half duplex takes turns.")],
 ["Take turns.", "One way only.", "About the clock, not direction."])
Q["i199"] = mq(["'O' = 01001111 goes out as 1,1,1,1,0,0,1,0.", "Which end of the byte goes first?"],
 [("Answer", "**Least significant bit first**.")] + [("Check", "01001111 read from the right: 1111 0010.")],
 ["The other way round.", "Order is fixed.", "Serial is one bit at a time."])
Q["i200"] = mq(["One data line, one clock line.", "S = serial."],
 [("Answer", "**SDA and SCL**.")] + [("Meaning", "Serial data, serial clock.")],
 ["UART lines.", "SPI lines.", "USB lines."])
Q["i201"] = mq(["A Dutch company, early 1980s.", "Now called NXP."],
 [("Answer", "**Philips Semiconductor, 1982**.")] + [("Later", "Licence-free since 2006.")],
 ["Intel made the 4004 in 1971.", "IBM made EBCDIC in 1964.", "Arduino came much later."])
Q["i202"] = mq(["The basic, slowest mode.", "100 of something per second."],
 [("Answer", "**100 kbps**.")] + [("Ladder", "Fast 400 kbps, Fast-mode Plus 1 Mbps, High Speed 3.4 Mbps, Ultra-Fast 5 Mbps.")],
 ["Fast mode.", "High Speed mode.", "A UART speed."])
Q["i203"] = mq(["Both START and STOP happen while SCL is high.", "STOP: SDA returns to its idle level."],
 [("Answer", "**SDA goes low → high while SCL is high**.")] + [("Contrast", "START: SDA high → low.")],
 ["That is START.", "Not the definition.", "Not the definition."])
Q["i204"] = mq(["After the address, the addressed slave should acknowledge.", "No acknowledgement means…"],
 [("Answer", "**No slave has that address**; the master sends STOP.")] + [("Contrast", "ACK would mean a slave answered.")],
 ["That would be an ACK.", "The clock continues.", "Not what NACK means."])
Q["i205"] = mq(["Addresses 0–7 are reserved.", "The first free one is…"],
 [("Reserved", "0–7."), ("Answer", "**8**.")],
 ["Reserved.", "Reserved.", "The last address."])
Q["i206"] = mq(["Synchronous = shared clock line.", "Which option has an SCL line?"],
 [("Answer", "**I²C**.")] + [("Also synchronous", "SPI.")],
 ["Asynchronous.", "Asynchronous.", "Asynchronous."])
Q["i207"] = mq(["An IoT cloud platform with channels and a Write API key.", "Its name starts with \"Thing\"."],
 [("Answer", "**ThingSpeak**.")] + [("Used with", "The channel's Write API key and Channel ID.")],
 ["File storage, not used in the lab.", "Not used in the lab.", "Not used in the lab."])
