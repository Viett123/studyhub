from h import w, code, table
C = {}
W = {"ics": C}

# ---------------- M1 AI
C[("M1", 0)] = w(
 ["The definition is about machines copying a human ability. Which ability?",
  "The person is a computer scientist at Dartmouth; the year is in the mid-1950s.",
  "Give his own short phrase too: \"the science and engineering of…\"."],
 [("Definition", "AI is the simulation of human intelligence processes by machines, especially computer systems."),
  ("Who and when", "John **McCarthy**, **1955**."),
  ("His phrase", "\"The science and engineering of making intelligent machines.\"")],
 check="1955 is the proposal; the famous Dartmouth workshop was in 1956.",
 trap="Naming Alan Turing.")

C[("M1", 1)] = w(
 ["Think of what a learning system needs: something to learn from, something to compute with, and a method.",
  "Learn from → data. Compute with → hardware. Method → algorithms.",
  "The slides add three softer factors."],
 [("Data", "Huge amounts to learn from."),
  ("Hardware", "Computing power: GPUs, the cloud."),
  ("Algorithms", "Better methods, especially deep learning."),
  ("Extras", "Community, tools and investment.")],
 check="Remove any one of the three and modern AI stalls.",
 trap="Listing only \"computers got faster\".")

C[("M1", 2)] = w(
 ["The three letters in the middle: Narrow, General, Super.",
  "Narrow = one task. General = anything a human can do. Super = beyond the best humans.",
  "Which of these exists today?"],
 [("ANI", "Narrow AI for specific tasks: a translator, a smart speaker."),
  ("AGI", "Could do anything a human can."),
  ("ASI", "Far beyond the best human minds."),
  ("Today", "Only **ANI** exists.")],
 check="Even very capable systems today are narrow in this classification.",
 trap="Saying AGI already exists.")

C[("M1", 3)] = w(
 ["Three capabilities: learning, perception, cognition.",
  "Learning improves with feedback; perception turns signals into meaning; cognition reasons with knowledge.",
  "Give one everyday example of each."],
 [("Learning", "A spam filter that improves as you mark emails."),
  ("Perception", "Speech-to-text, image recognition."),
  ("Cognition", "A system that answers questions using knowledge from data.")],
 check="Perception is about senses (sound, images); cognition is about thinking.",
 trap="Giving two perception examples.")

C[("M1", 4)] = w(
 ["Two versions of AlphaGo played each other. What was the score?",
  "How did AlphaGo Zero learn: from human games or another way?",
  "Why is the opponent it beat important?"],
 [("Score", "AlphaGo Zero won **100–0**."),
  ("How it learned", "Only by playing against itself (reinforcement learning), no human games."),
  ("Why remarkable", "It beat the version that had beaten world champion Lee Sedol.")],
 check="No human data, yet stronger than the human-trained version.",
 trap="Saying it learned from expert games.")

# ---------------- M2 machine learning
C[("M2", 0)] = w(
 ["The key phrase is \"improve automatically through experience\".",
  "What do the algorithms build, from what, and for what?",
  "Then list the four components."],
 [("Definition", "The study of algorithms that improve automatically through experience: they build a model from training data to make predictions or decisions without being explicitly programmed."),
  ("Components", "**Data, training, algorithm, model**.")],
 check="\"Not explicitly programmed\" is the part that separates ML from ordinary programming.",
 trap="Leaving out \"model\".")

C[("M2", 1)] = w(
 ["Follow a project from start to finish: get data, then clean it.",
  "Then pick a model and train it; then check how good it is.",
  "Then adjust settings, and finally use it."],
 [("1", "Gathering data."),
  ("2", "Preparing the data."),
  ("3", "Choosing a model."),
  ("4", "Training."),
  ("5", "Evaluation."),
  ("6", "Hyperparameter tuning."),
  ("7", "Prediction.")],
 check="Evaluation comes before tuning: you need a score to tune against.",
 trap="Putting training before choosing a model.")

C[("M2", 2)] = w(
 ["Ask for each type: does the data come with the right answers?",
  "Labelled → supervised; unlabelled → unsupervised.",
  "Reinforcement has no dataset: an agent learns from rewards."],
 [("Supervised", "Labelled data, the desired output is given."),
  ("Unsupervised", "Unlabelled data; the algorithm finds patterns itself."),
  ("Reinforcement", "An agent acts in an environment and learns from rewards and penalties.")],
 check="Spam filter (labelled) = supervised; grouping customers = unsupervised; game-playing = reinforcement.",
 trap="Calling reinforcement learning unsupervised.")

C[("M2", 3)] = w(
 ["First: are there labels (known answers)? Then: is the output a number or a category, or is the task finding groups or links?",
  "Number → regression; category → classification.",
  "Unlabelled: groups → clustering; things that go together → association."],
 [("(a) exam score", "Labelled, a number → **supervised regression**."),
  ("(b) spam or not", "Labelled, a category → **supervised classification**."),
  ("(c) similar songs, no labels", "**Unsupervised clustering**."),
  ("(d) bought together", "**Unsupervised association**.")],
 check="Only (a) predicts a number.",
 trap="Calling (b) regression because of logistic regression.")

C[("M2", 4)] = w(
 ["The name says regression, but what kind of value comes out?",
  "It is always between 0 and 1.",
  "What is that value then used for?"],
 [("Output", "A **probability** between 0 and 1."),
  ("Use", "Compared with a threshold to choose a class: **classification**.")],
 check="Probability 0.9 of spam → classify as spam.",
 trap="Saying it predicts a continuous value like a price.")

C[("M2", 5)] = w(
 ["Picture a robot in a maze.",
  "Who learns, where it is, what it can do, how it decides, and what tells it it did well.",
  "Map each word to that picture."],
 [("Agent", "The learner that acts (the robot)."),
  ("Environment", "The world it acts in (the maze)."),
  ("State", "Its current situation (its position)."),
  ("Action", "What it does to move between states."),
  ("Policy", "Its method of choosing an action in a state."),
  ("Reward", "Feedback after an action: positive or a penalty.")],
 check="Learning means improving the policy to collect more reward.",
 trap="Mixing up policy (the rule) and action (one move).")

C[("M2", 6)] = w(
 ["How many samples per class did the lab recommend?",
  "What should the model say when none of your objects is in view?",
  "The Keras export gives two files: the model and the list of class names."],
 [("Samples", "At least **30 per class**."),
  ("Background class", "Lets the model answer \"none of the objects\"."),
  ("Export", "`keras_model.h5` (trained model) and `labels.txt` (class names).")],
 check="Without a background class the model must always pick one of your objects.",
 trap="Naming a .py file as the export.")

# ---------------- N1 perceptrons
C[("N1", 0)] = w(
 ["Each input is multiplied by something, then everything is added up with one extra number.",
  "The sum then goes through a function.",
  "Name each symbol."],
 [("Formula", "ŷ = f(Σ wᵢxᵢ + b)."),
  ("Parts", "Inputs xᵢ; weights wᵢ; weighted sum Σ wᵢxᵢ; bias b; activation function f; output ŷ.")],
 terms=[("activation function", "a function applied to the weighted sum, e.g. step, sigmoid, ReLU")],
 check="With one input: ŷ = f(w·x + b).",
 trap="Forgetting the bias.")

C[("N1", 1)] = w(
 ["Inputs are not neurons; count only hidden and output neurons.",
  "Weights connect every neuron in one layer to every neuron in the next: multiply the layer sizes.",
  "Each neuron (not input) has one bias. Parameters = weights + biases."],
 [("Neurons", "5 + 3 = **8**."),
  ("Weights", "4 × 5 + 5 × 3 = 20 + 15 = **35**."),
  ("Biases", "One per neuron: **8**."),
  ("Parameters", "35 + 8 = **43**.")],
 terms=[("learnable parameters", "all the weights and biases that training adjusts")],
 check="Weights layer by layer: input→hidden 20, hidden→output 15.",
 trap="Counting the 4 inputs as neurons.")

C[("N1", 2)] = w(
 ["Weights between two layers = size of one × size of the next.",
  "There are three gaps here: 3→4, 4→4, 4→1.",
  "Biases: one per non-input neuron."],
 [("Weights", "3·4 + 4·4 + 4·1 = 12 + 16 + 4 = **32**."),
  ("Biases", "4 + 4 + 1 = 9."),
  ("Parameters", "32 + 9 = **41**.")],
 check="9 neurons (not counting inputs) → 9 biases.",
 trap="Adding a bias for the inputs.")

C[("N1", 3)] = w(
 ["First compute z = w₁x₁ + w₂x₂ + b.",
  "ReLU(z) = max(0, z).",
  "Sigmoid(z) = 1 / (1 + e^(−z))."],
 [("Weighted sum", "0.4·1 + (−0.3)·2 + 0.1 = 0.4 − 0.6 + 0.1 = **−0.1**."),
  ("ReLU", "max(0, −0.1) = **0**."),
  ("Sigmoid", "1 / (1 + e^0.1) ≈ 1 / 2.105 ≈ **0.475**.")],
 check="A slightly negative z gives sigmoid just under 0.5.",
 trap="Forgetting the bias (z = −0.2).")

C[("N1", 4)] = w(
 ["Were the algorithms new in the 2010s?",
  "What changed: the hardware and the amount of data.",
  "Explain each of the three parts of the slogan."],
 [("Known algorithms", "Perceptrons, backpropagation and gradient descent existed since the 1980s."),
  ("Computing power", "GPUs made training huge networks practical."),
  ("Big data", "The internet supplied enough examples."),
  ("So", "Deep learning took off when all three came together in the 2010s.")],
 check="The methods were old; the resources were new.",
 trap="Saying deep learning was invented in the 2010s.")

# ---------------- N2 training
C[("N2", 0)] = w(
 ["You want the loss to go down. Which way should a weight move?",
  "The gradient points uphill (the loss grows); move the other way.",
  "The learning rate sets the step size."],
 [("Rule", "w ← w − η·∂L/∂w."),
  ("w", "A parameter."),
  ("η", "Learning rate: step size."),
  ("∂L/∂w", "How fast the loss changes when w changes."),
  ("Minus sign", "Move against the gradient to reduce the loss.")],
 terms=[("gradient", "the slope of the loss with respect to a parameter")],
 check="Positive gradient → w decreases; negative → w increases.",
 trap="Writing a plus sign.")

C[("N2", 1)] = w(
 ["Compute the prediction ŷ = wx first.",
  "For L = (y − ŷ)², ∂L/∂w = −2x(y − ŷ).",
  "Then w ← w − η·∂L/∂w."],
 [("Predict", "ŷ = 1.2 × 3 = 3.6."),
  ("Error", "y − ŷ = 3.3 − 3.6 = −0.3."),
  ("Gradient", "−2 × 3 × (−0.3) = **1.8**."),
  ("Update", "1.2 − 0.01 × 1.8 = **1.182**.")],
 check="The prediction was too big, so w went down. ✓",
 trap="Getting the sign wrong and increasing w.")

C[("N2", 2)] = w(
 ["Predict first: ŷ = wx + b.",
  "∂L/∂w = −2x(y − ŷ) and ∂L/∂b = −2(y − ŷ).",
  "Update both with the same learning rate."],
 [("Predict", "ŷ = 0·1 + 0 = 0; error y − ŷ = 2."),
  ("∂L/∂w", "−2 × 1 × 2 = −4 → w = 0 − 0.1 × (−4) = **0.4**."),
  ("∂L/∂b", "−2 × 2 = −4 → b = 0 + 0.4 = **0.4**.")],
 check="New prediction 0.4 + 0.4 = 0.8: closer to 2. ✓",
 trap="Updating b with the x factor.")

C[("N2", 3)] = w(
 ["Two of them are named after letters and numbers (L-something).",
  "One counts mistakes; one is used by support vector machines.",
  "Which is the squared error?"],
 [("Four", "L1, L2, zero-one, hinge."),
  ("Popular for regression", "**L2**, the squared error.")],
 check="L2 = (y − ŷ)², the one used in N2's exercises.",
 trap="Saying zero-one is used for regression.")

C[("N2", 4)] = w(
 ["One phase goes forward through the network, the other backward.",
  "Forward: compute the prediction and the loss.",
  "Backward: compute the derivatives, then change the weights."],
 [("Predict (forward pass)", "Compute ŷ, then the loss."),
  ("Update (backward pass)", "Backpropagation computes every partial derivative; gradient descent updates every parameter.")],
 check="One training step = one forward + one backward pass.",
 trap="Saying backpropagation updates the weights by itself (it computes the gradients).")

C[("N2", 5)] = w(
 ["Picture walking downhill in steps.",
  "Huge steps: do you land at the bottom?",
  "Tiny steps: how long does it take?"],
 [("Too large", "Steps overshoot the minimum; the loss jumps around or grows."),
  ("Too small", "Training is very slow and may stall.")],
 check="A good learning rate makes the loss fall steadily.",
 trap="Saying a larger rate is always faster.")

# ---------------- N3 CNNs
C[("N3", 0)] = w(
 ["Output size = (W − F + 2P) / S + 1.",
  "W = 7, F = 3, P = 0, S = 2.",
  "Compute inside the brackets first."],
 [("Fill in", "(7 − 3 + 0) / 2 + 1."),
  ("Compute", "4 / 2 + 1 = 3."),
  ("Answer", "**3 × 3**.")],
 terms=[("stride", "how many pixels the filter moves each step"), ("padding", "zeros added around the border")],
 check="Positions 0, 2, 4 fit a 3-wide filter in 7 pixels: 3 positions.",
 trap="Forgetting the + 1.")

C[("N3", 1)] = w(
 ["You want output = input, so set (W − F + 2P)/S + 1 = W.",
  "With S = 1, that gives 2P = F − 1.",
  "Solve for P with F = 3."],
 [("Rule", "Same size with stride 1: P = (F − 1) / 2."),
  ("Compute", "(3 − 1) / 2 = **1**."),
  ("Check", "(28 − 3 + 2) / 1 + 1 = 28. ✓")],
 check="A 5 × 5 filter would need padding 2.",
 trap="Answering 2 or 3.")

C[("N3", 2)] = w(
 ["Apply the formula one layer at a time.",
  "A 2 × 2 max pool with stride 2 halves each side.",
  "Use the output of each step as the input of the next."],
 [("Conv 3×3, S 1, P 1", "(64 − 3 + 2) / 1 + 1 = **64**."),
  ("Pool 2×2, S 2", "64 / 2 = **32**."),
  ("Conv 5×5, S 1, P 0", "(32 − 5) / 1 + 1 = **28 × 28**.")],
 check="Pooling uses the same formula: (64 − 2)/2 + 1 = 32.",
 trap="Applying the second conv to 64 instead of 32.")

C[("N3", 3)] = w(
 ["Stride: how the filter moves. Padding: what happens at the border. Pooling: how the map shrinks.",
  "One sentence each.",
  "For pooling, say which value max pooling keeps."],
 [("Stride", "How many pixels the filter moves each step."),
  ("Padding", "Extra zeros around the border so the filter covers the edges and the output size can be controlled."),
  ("Pooling", "Shrink each window to one value; max pooling keeps the largest.")],
 check="Larger stride → smaller output; more padding → larger output.",
 trap="Saying pooling has learnable weights.")

C[("N3", 4)] = w(
 ["During training, some neurons are switched off at random.",
  "Does each example then see the same network?",
  "What does that do to over-reliance on particular neurons?"],
 [("What", "During training, randomly chosen neurons are dropped: they take part in neither the forward nor the backward pass."),
  ("Effect", "Each input meets a slightly different network."),
  ("Why it helps", "The weights become more robust, so the network **overfits less**.")],
 terms=[("overfitting", "learning the training data so closely that new data is handled badly")],
 check="Dropout is used only in training, not when predicting.",
 trap="Saying dropout removes neurons permanently.")

C[("N3", 5)] = w(
 ["Weight sharing: is a filter's set of weights different at each position, or the same?",
  "What does that do to the number of parameters?",
  "3-D activations: besides width and height, what is the third dimension?"],
 [("Weight sharing", "One filter's weights are reused at every position: far fewer parameters than a fully connected layer."),
  ("3-D activations", "Each layer's output is width × height × depth, where depth = number of channels or filters.")],
 check="A 3 × 3 filter on an RGB image has 3 × 3 × 3 = 27 weights, used everywhere.",
 trap="Saying weight sharing means layers share weights.")
