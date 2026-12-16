/* Introduction to Computer Science: artificial intelligence, machine learning, deep learning (Weeks 5-8) */
window.TOPICS = window.TOPICS || [];
window.TOPICS.push(

{ id:"M1", part:"Artificial intelligence", title:"What AI is, why now, and the three kinds",
  nutshell:"**Artificial intelligence** is the simulation of human intelligence processes by machines; John **McCarthy** coined the term in **1955** as \"the science and engineering of making intelligent machines\". AI took off now because of **data, hardware (computing power) and algorithms** (plus community, tools and investment). By ability: **ANI** (narrow), **AGI** (general), **ASI** (superhuman). Everything that exists today is ANI.",
  explain:[
    {h:"How a machine becomes \"intelligent\""},
    "**Data + ML algorithm → model.** The algorithm learns from the data; the trained model then makes predictions. The three factors behind today's AI are the **ML algorithm, computing power and data**; the slides also list community, tools and investment.",
    "Scale of data: the slides quote **175 zettabytes** of data worldwide by 2025, and call China \"the Saudi Arabia of data\" because of how much it collects (for example from facial-recognition cameras).",
    {h:"Milestones in the slides"},
    {ul:["1955: McCarthy coins \"artificial intelligence\" (one of the founding fathers of AI).","2016: **AlphaGo beats Lee Sedol 4–1** at Go.","2017: **AlphaGo Zero beats AlphaGo 100–0**, learning only by playing itself.","Over 60 years of AI rising and falling, now in an \"AI first\" world."]},
    {h:"Three kinds of AI"},
    {table:{head:["Kind","Meaning","Examples"],rows:[["**ANI** Artificial Narrow Intelligence (weak AI)","does one task well","smart speaker, translator, self-driving car"],["**AGI** Artificial General Intelligence","could do anything a human can do","does not exist yet"],["**ASI** Artificial Superhuman Intelligence","far surpasses the brightest, most gifted human minds","hypothetical"]]}},
    {h:"What narrow AI can do"},
    {ul:["**Learning**: improve over time without being explicitly programmed.","**Perception**: understand an image, convert speech to text.","**Cognition**: acquire and process knowledge on top of data (reasoning, answering questions)."]},
    "Modern AI around you: **voice recognition, recommendation, machine translation, self-driving cars, chatbots**, facial recognition."
  ],
  example:[
    "A phone's photo app tags your friends' faces. Which kind of AI? **ANI**: it does one task. Which capability? **Perception** (understanding an image). What made it possible? Huge labelled photo **data**, fast GPU **hardware**, and deep-learning **algorithms**."
  ],
  exercises:[
    {q:"Give the lecture's definition of AI and say who coined the term and when.",a:["AI is the simulation of human intelligence processes by machines, especially computer systems. John McCarthy coined the term in 1955: \"the science and engineering of making intelligent machines\"."]},
    {q:"Name three factors that explain why AI is succeeding now.",a:["**Data** (huge amounts), **hardware/computing power** (GPUs, cloud), **algorithms** (deep learning). The slides add community, tools and investment."]},
    {q:"Explain ANI, AGI and ASI and say which ones exist today.",a:["ANI: narrow AI that does specific tasks (translator, smart speaker). AGI: could do anything a human can. ASI: far beyond the best human minds. Only **ANI** exists today."]},
    {q:"Name the three capabilities of narrow AI and give an example of each.",a:["Learning: a spam filter that improves as you mark emails. Perception: speech-to-text, image recognition. Cognition: a system that answers questions using knowledge from data."]},
    {q:"What happened in the AlphaGo Zero vs AlphaGo match, and why is it remarkable?",a:["AlphaGo Zero won **100–0**. It learned only by playing against itself (reinforcement learning), with no human games, and still beat the version that had beaten Lee Sedol."]}
  ],
  real:"The chat assistant helping you with this guide is narrow AI too: very capable at language, but not AGI.",
  visual:[{blocks:{w:320,h:110,nodes:[{id:"d",label:"data",x:6,y:10,w:80,h:36},{id:"a",label:"ML algorithm",x:6,y:62,w:80,h:36},{id:"t",label:"training",x:120,y:36,w:80,h:36,hi:1},{id:"m",label:"model\n→ predictions",x:230,y:30,w:84,h:48}],wires:[["d","t"],["a","t"],["t","m"]],cap:"How a machine is made \"intelligent\": data and an algorithm are trained into a model."}}]
},

{ id:"M2", part:"Artificial intelligence", title:"Machine learning: the 7 steps and the three types",
  nutshell:"**Machine learning** is the study of algorithms that **improve automatically through experience**: they build a **model** from **training data** to make predictions without being explicitly programmed. Three types: **supervised** (labelled data, desired outputs given), **unsupervised** (unlabelled data, find patterns) and **reinforcement** (an agent learns from **rewards and punishments**).",
  explain:[
    {h:"The 7 steps of machine learning"},
    {ol:["Gathering data","Preparing the data","Choosing a model","Training","Evaluation","Hyperparameter tuning","Prediction"]},
    "Training needs a lot of **storage and computing power**, so big data training uses the **cloud**: load data into cloud storage, keep compute and storage separate, and train with a distributed compute engine.",
    {h:"The three types"},
    {table:{head:["Type","Data","Tasks","Example"],rows:[["**Supervised**","labelled, with desired outputs","**classification** (which category?) and **regression** (which number?)","spam or not spam; house price"],["**Unsupervised**","unlabelled","**clustering** (group similar items: partitional or hierarchical) and **association** (find relationships between entities)","customer segments; \"people who buy bread also buy butter\""],["**Reinforcement**","none up front; feedback from the environment","learn a **policy** that maximises reward","game bots; optimising a house's power use"]]}},
    {h:"Classification vs regression"},
    {ul:["**Classification**: predict which **category** an item belongs to, from labelled examples.","**Regression**: predict a **continuous value**. Linear regression predicts a numeric value; **logistic regression predicts a probability** (and is then used to classify)."]},
    {h:"Reinforcement learning vocabulary (the cat example)"},
    {table:{head:["Term","In the cat example"],rows:[["**Agent**","your cat"],["**Environment**","your house"],["**State**","the cat sitting"],["**Action**","the cat starts walking (moves to a new state)"],["**Policy**","how the agent chooses an action in a state, expecting better outcomes"],["**Reward / penalty**","a treat, or no treat, after the action"]]}},
    {h:"Google Teachable Machine (the lab)"},
    {ol:["Open an **Image Project** at teachablemachine.withgoogle.com (Chrome works best).","Add classes with names, at least **30 samples per class**; add a \"background\" class for \"no object\".","Save the project to Google Drive.","**Train Model**, then test in Preview; add images and retrain if it is poor.","**Export** → TensorFlow → Keras → download `keras_model.h5` and `labels.txt`.","In Python: load the model, resize the image to **224 × 224**, normalise the pixels to about −1…1, call `model.predict`."]},
    {note:"The contents slide also lists transfer learning, GANs and data science, but your slides have no pages on them. One line each, in case: **transfer learning** reuses a model trained on one task as the start for another (Teachable Machine does this); a **GAN** (generative adversarial network) trains a generator against a discriminator to create realistic data; **data science** extracts knowledge from data."}
  ],
  example:[
    "Classify each task. Predict tomorrow's temperature in °C: **supervised, regression**. Decide if a tomato is ripe or raw from a photo: **supervised, classification**. Group shoppers by buying habits with no labels: **unsupervised, clustering**. Teach a robot to walk by rewarding forward progress: **reinforcement**."
  ],
  exercises:[
    {q:"Give the definition of machine learning from the lecture and list its components.",a:["The study of algorithms that improve automatically through experience; they build a model from sample (training) data to make predictions or decisions without being explicitly programmed. Components: **data, training, algorithm, model**."]},
    {q:"List the 7 steps of machine learning in order.",a:["Gathering data, preparing the data, choosing a model, training, evaluation, hyperparameter tuning, prediction."]},
    {q:"Explain the difference between supervised, unsupervised and reinforcement learning.",a:["Supervised: labelled data with the desired output. Unsupervised: unlabelled data; the algorithm finds patterns. Reinforcement: an agent acts in a dynamic environment and learns from rewards and punishments."]},
    {q:"Classify: (a) predict a student's exam score from study hours; (b) detect if an email is spam; (c) find groups of similar songs without labels; (d) find items often bought together.",a:["(a) supervised regression. (b) supervised classification. (c) unsupervised clustering. (d) unsupervised association."]},
    {q:"What does logistic regression predict, despite its name?",a:["A **probability** (between 0 and 1), which is then used for **classification**."]},
    {q:"Define agent, environment, state, action, policy and reward in reinforcement learning.",a:["Agent: the learner that acts. Environment: the world it acts in. State: its current situation. Action: what it does to move between states. Policy: the method of choosing an action in a state. Reward: the feedback (positive or a penalty) after an action."]},
    {q:"In Teachable Machine, how many samples per class are recommended, why add a background class, and what files does the Keras export give?",a:["At least **30 per class**. The background class lets the model say \"none of the objects\". The export gives `keras_model.h5` (the trained model) and `labels.txt` (class names)."]}
  ],
  real:"Netflix's suggestions combine supervised learning (predict your rating) with unsupervised clustering (groups of similar viewers).",
  visual:[{blocks:{w:330,h:150,nodes:[{id:"ml",label:"machine learning",x:105,y:6,w:120,h:34,hi:1},{id:"s",label:"supervised\nclassify · regress",x:4,y:84,w:100,h:50},{id:"u",label:"unsupervised\ncluster · associate",x:115,y:84,w:100,h:50},{id:"r",label:"reinforcement\nreward · policy",x:226,y:84,w:100,h:50}],wires:[["ml","s"],["ml","u"],["ml","r"]],cap:"The three types of machine learning and their typical tasks."}}]
},

{ id:"N1", part:"Deep learning", title:"Perceptrons and multi-layer networks",
  nutshell:"A **perceptron** multiplies each input by a **weight**, adds them with a **bias**, and passes the sum through an **activation function** (step, sigmoid, tanh, ReLU): ŷ = f(w·x + b). Connecting many perceptrons in an **input layer, hidden layer(s) and output layer** gives a **multi-layer perceptron (MLP)**, a neural network. **Deep learning = known algorithms + computing power + big data.**",
  explain:[
    {h:"Timeline from the slides"},
    {table:{head:["When","Era / event"],rows:[["1950s","age of the perceptron; **1957** the Perceptron (Rosenblatt)"],["1969","Perceptrons (book) (Minsky and Papert) shows single perceptrons' limits"],["1980s","age of the neural network; **1986** backpropagation (Hinton and colleagues)"],["1990s","age of the graphical model"],["2000s","age of the support vector machine"],["2010s","age of the **deep network**"]]}},
    {h:"Activation functions"},
    {table:{head:["Function","Formula","Output"],rows:[["step / sign","1 if z ≥ 0 else 0 (or −1)","0 or 1"],["sigmoid","σ(z) = 1 / (1 + e^{−z})","between 0 and 1"],["tanh","tanh(z)","between −1 and 1"],["ReLU","max(0, z)","0 or positive"]]}},
    {h:"Counting a network (the slide's questions)"},
    "For an MLP with layer sizes n₀ (inputs), n₁, …, n_{L} (output), every node in one layer connects to every node in the next:",
    {ul:["**Neurons (perceptrons)** = n₁ + … + n_{L} (input nodes only pass values in; they are not perceptrons).","**Weights (edges)** = n₀n₁ + n₁n₂ + … (product of each neighbouring pair).","**Biases** = one per neuron.","**Learnable parameters** = weights + biases."]},
    {note:"State your convention in an exam: some courses count the input nodes as neurons. The safe answer: \"6 neurons (hidden + output), 20 weights, 6 biases, 26 parameters\" for a 3–4–2 network."}
  ],
  example:[
    "Perceptron with x = (2, −1, 3), w = (0.5, 1, −0.5), b = 1, step activation. z = 2·0.5 + (−1)·1 + 3·(−0.5) + 1 = 1 − 1 − 1.5 + 1 = **−0.5** → step gives **0**. With sigmoid: σ(−0.5) = 1/(1 + e^{0.5}) ≈ **0.378**. With ReLU: max(0, −0.5) = **0**."
  ],
  exercises:[
    {q:"Write the formula of a perceptron and name each part.",a:["ŷ = f(Σ wᵢxᵢ + b): inputs xᵢ, weights wᵢ, weighted sum, bias b, activation function f, output ŷ."]},
    {q:"Network with 4 inputs, one hidden layer of 5 neurons and 3 outputs. How many neurons, weights, biases and learnable parameters?",a:["Neurons: 5 + 3 = **8**. Weights: 4·5 + 5·3 = **35**. Biases: **8**. Parameters: **43**."]},
    {q:"Network 3 → 4 → 4 → 1. Count weights and learnable parameters.",a:["Weights: 3·4 + 4·4 + 4·1 = 12 + 16 + 4 = **32**. Biases: 4 + 4 + 1 = 9. Parameters: **41**."]},
    {q:"A perceptron has inputs (1, 2), weights (0.4, −0.3), bias 0.1 and ReLU. Compute the output. What would sigmoid give?",a:["z = 0.4 − 0.6 + 0.1 = −0.1. ReLU: **0**. Sigmoid: 1/(1 + e^{0.1}) ≈ **0.475**."]},
    {q:"What does \"deep learning = known algorithms + computing power + big data\" mean?",a:["The core algorithms (perceptrons, backpropagation, gradient descent) existed since the 1980s. Deep learning took off in the 2010s because GPUs gave enough computing power and the internet gave enough data to train very large networks."]}
  ],
  real:"Large language models are neural networks of exactly this kind — stacks of layers of weighted sums and activations — with billions of learnable parameters.",
  visual:[{blocks:{w:330,h:200,nodes:[{id:"i1",label:"x1",x:10,y:20,w:40,h:40,shape:"circle"},{id:"i2",label:"x2",x:10,y:80,w:40,h:40,shape:"circle"},{id:"i3",label:"x3",x:10,y:140,w:40,h:40,shape:"circle"},{id:"h1",label:"h1",x:140,y:4,w:40,h:40,shape:"circle",hi:1},{id:"h2",label:"h2",x:140,y:56,w:40,h:40,shape:"circle",hi:1},{id:"h3",label:"h3",x:140,y:108,w:40,h:40,shape:"circle",hi:1},{id:"h4",label:"h4",x:140,y:156,w:40,h:40,shape:"circle",hi:1},{id:"o1",label:"y1",x:270,y:50,w:40,h:40,shape:"circle"},{id:"o2",label:"y2",x:270,y:112,w:40,h:40,shape:"circle"}],
    wires:[["i1","h1"],["i1","h2"],["i1","h3"],["i1","h4"],["i2","h1"],["i2","h2"],["i2","h3"],["i2","h4"],["i3","h1"],["i3","h2"],["i3","h3"],["i3","h4"],["h1","o1"],["h2","o1"],["h3","o1"],["h4","o1"],["h1","o2"],["h2","o2"],["h3","o2"],["h4","o2"]],cap:"A 3–4–2 MLP: 6 neurons, 3·4 + 4·2 = 20 weights, 6 biases, 26 parameters."}}]
},

{ id:"N2", part:"Deep learning", title:"Training: loss functions, gradient descent, backpropagation",
  nutshell:"Training finds the weights that make predictions close to the true labels. A **loss function** measures \"close\" (e.g. squared error L = (y − ŷ)²). **Gradient descent** moves each weight a small step **against the gradient**: w ← w − η·∂L/∂w, with **learning rate** η. **Backpropagation** computes those gradients layer by layer with the **chain rule**.",
  explain:[
    {h:"Loss functions (you choose one)"},
    {table:{head:["Loss","Formula","Note"],rows:[["**L2** (squared error)","(y − ŷ)²","popular; punishes big errors strongly; smooth to differentiate"],["**L1**","|y − ŷ|","less sensitive to outliers"],["**Zero-one**","0 if right, 1 if wrong","for classification; cannot be differentiated"],["**Hinge**","max(0, 1 − y·ŷ)","used by support vector machines"]]}},
    {h:"The training loop, for each sample"},
    {ol:["**Predict**: forward pass (compute ŷ), then compute the loss.","**Update**: backpropagation (compute ∂L/∂w for every parameter), then the gradient update w ← w − η·∂L/∂w."]},
    {h:"The world's smallest perceptron"},
    "ŷ = w·x (a line through the origin; linear activation). With L = (y − wx)², the derivative is **∂L/∂w = −2x(y − ŷ)**, so the update is **w ← w + 2ηx(y − ŷ)**. The slide's data (10, 10.1), (2, 1.9), (3.5, 3.4), (1, 1.1) suggests w ≈ 1.",
    "The \"second smallest\" perceptron ŷ = wx + b has two parameters: ∂L/∂w = −2x(y − ŷ) and **∂L/∂b = −2(y − ŷ)**.",
    {h:"Backpropagation"},
    "In a deep network the whole thing is one long equation. The **chain rule** gives each partial derivative by multiplying local derivatives backwards from the loss: ∂L/∂w₁ = ∂L/∂ŷ · ∂ŷ/∂h · ∂h/∂w₁. That backward sweep is backpropagation.",
    {note:"Sign trap: the gradient points uphill (where loss grows), so we **subtract** it. If ŷ is too small (y − ŷ > 0) and x > 0, the gradient is negative and w goes **up**."}
  ],
  example:[
    "One gradient-descent step: w = 0.5, sample (x, y) = (2, 1.9), η = 0.05. Forward: ŷ = 0.5·2 = 1.0, loss = 0.9² = 0.81. Gradient: −2·2·0.9 = −3.6. Update: w = 0.5 − 0.05·(−3.6) = **0.68**. New prediction 1.36, new loss 0.29 — closer."
  ],
  exercises:[
    {q:"Write the gradient-descent update rule and explain each symbol.",a:["w ← w − η·∂L/∂w. w: a parameter. η: learning rate (step size). ∂L/∂w: how fast the loss changes per unit change of w. We move against the gradient to reduce the loss."]},
    {q:"ŷ = wx, L = (y − ŷ)². With w = 1.2, x = 3, y = 3.3, η = 0.01, compute one update.",a:["ŷ = 3.6, y − ŷ = −0.3. ∂L/∂w = −2·3·(−0.3) = 1.8. w = 1.2 − 0.01·1.8 = **1.182**."]},
    {q:"ŷ = wx + b with w = 0, b = 0, sample (x, y) = (1, 2), η = 0.1. Update both parameters.",a:["ŷ = 0, y − ŷ = 2. ∂L/∂w = −2·1·2 = −4 → w = 0 + 0.4 = **0.4**. ∂L/∂b = −2·2 = −4 → b = 0 + 0.4 = **0.4**."]},
    {q:"Name four loss functions and say which is the popular choice for regression.",a:["L1, **L2 (squared error, the popular one)**, zero-one, hinge."]},
    {q:"What are the two phases of each training step, and what happens in each?",a:["Predict: forward pass to compute ŷ, then the loss. Update: backpropagation to compute all partial derivatives, then the gradient update of every parameter."]},
    {q:"What goes wrong if the learning rate is far too large? Too small?",a:["Too large: the steps overshoot the minimum, the loss jumps around or grows. Too small: training is extremely slow and may stall."]}
  ],
  real:"Training a modern network repeats exactly this predict–update loop, billions of times, on GPUs; the maths per step is the same as the one-weight example.",
  visual:[{plane:{range:4,lines:[{p:[-2,4],q:[0,0]},{p:[0,0],q:[2,4],label:"loss L(w)",at:[2.2,3.6],anchor:"start"}],points:[[1.5,3,"w now"],[0.75,1.5,"after step"]],cap:"Gradient descent walks downhill on the loss curve: each step moves w against the slope."}}]
},

{ id:"N3", part:"Deep learning", title:"Convolutional neural networks: stride, padding, pooling",
  nutshell:"A **convolutional neural network (ConvNet, CNN)** is a neural network with **3-D activations and weight sharing**: small **filters** slide over the image, so the same weights detect a pattern anywhere. Key settings: **stride** (step size), **padding** (zeros around the border), **pooling** (shrink, e.g. max pooling). Output size: **(W − F + 2P) / S + 1**.",
  explain:[
    "Before deep learning: hand-made features from pixels, then a classifier such as an SVM. A CNN learns everything **end to end**; its last layer is just a linear classifier, and the layers before it make the classes linearly separable.",
    {h:"The output-size formula"},
    "Input width W, filter size F, padding P, stride S: **output = (W − F + 2P) / S + 1**. Same for the height.",
    {table:{head:["Padding type","Meaning"],rows:[["**No padding** (valid)","output shrinks: W − F + 1 for stride 1"],["**Same padding**","P = (F − 1)/2 for stride 1, so the output is the same size as the input"],["**Full padding**","P = F − 1, output grows to W + F − 1"]]}},
    {h:"Pooling"},
    "**Max pooling** takes the largest value in each window (e.g. 2 × 2, stride 2 halves the width and height). It shrinks the data and keeps the strongest signals. No weights to learn.",
    {h:"Training a ConvNet"},
    {ol:["**Mini-batch gradient descent**: update on small batches of samples.","**Data pre-processing**: e.g. subtract the mean, normalise; **data augmentation** (flips, crops) — AlexNet needed it to avoid overfitting.","**Initialise** the weights sensibly (small random values).","**Find a learning rate** that makes the loss fall steadily.","**Dropout**: randomly switch neurons off during training; a dropped neuron takes part in neither the forward nor the backward pass, so the network cannot rely on any single neuron and **overfits less**."]},
    {note:"If (W − F + 2P) / S is not a whole number the settings do not fit; check that before writing the answer."}
  ],
  example:[
    "A 32 × 32 image, 5 × 5 filter, no padding, stride 1: (32 − 5 + 0)/1 + 1 = **28 × 28**. With padding 2: (32 − 5 + 4)/1 + 1 = **32 × 32** (same padding). Then 2 × 2 max pooling with stride 2: **16 × 16**.",
    {table:{head:["Window","Values","Max"],rows:[["top-left","1, 3, 2, 8","**8**"],["top-right","0, 4, 6, 1","**6**"]]}}
  ],
  exercises:[
    {q:"Input 7 × 7, filter 3 × 3, stride 2, no padding. What is the output size?",a:["(7 − 3 + 0)/2 + 1 = 2 + 1 = **3 × 3**."]},
    {q:"Input 28 × 28, filter 3 × 3, stride 1. What padding gives a 28 × 28 output?",a:["P = (F − 1)/2 = **1**. Check: (28 − 3 + 2)/1 + 1 = 28."]},
    {q:"Input 64 × 64 → conv 3 × 3, stride 1, padding 1 → max pool 2 × 2 stride 2 → conv 5 × 5, stride 1, no padding. Give the size after each step.",a:["Conv: (64 − 3 + 2)/1 + 1 = 64. Pool: 32. Conv: (32 − 5)/1 + 1 = **28 × 28**."]},
    {q:"Explain stride, padding and pooling in one sentence each.",a:["Stride: how many pixels the filter moves each step. Padding: extra zeros around the border so the filter can cover the edges (and control the output size). Pooling: shrink each window to one value (max pooling keeps the largest)."]},
    {q:"What is dropout and why does it help?",a:["During training, neurons are randomly dropped: they take part in neither the forward nor the backward pass. Each input meets a slightly different network, so the learned weights are more robust and **overfit less**."]},
    {q:"What do \"weight sharing\" and \"3-D activations\" mean for a ConvNet?",a:["Weight sharing: one filter's weights are reused at every position of the image, so far fewer parameters than a fully connected layer. 3-D activations: each layer's output has width × height × depth (channels / number of filters)."]}
  ],
  real:"Phone cameras run small CNNs to find faces, blur backgrounds in portrait mode and read QR codes, all in real time.",
  visual:[{blocks:{w:330,h:120,nodes:[{id:"in",label:"32×32\nimage",x:4,y:30,w:64,h:54},{id:"c",label:"conv 5×5\n→ 28×28",x:88,y:30,w:72,h:54,hi:1},{id:"p",label:"max pool\n→ 14×14",x:178,y:30,w:68,h:54},{id:"fc",label:"linear\nclassifier",x:262,y:30,w:64,h:54}],wires:[["in","c"],["c","p"],["p","fc"]],cap:"A tiny ConvNet: convolution, pooling, then a linear classifier at the end."}}]
}
);
