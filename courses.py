# courses.py - lesson content
COURSES = [{'id': 'ai-fundamentals',
  'title': 'AI Fundamentals',
  'description': 'Understand AI, ML, deep learning and real-world applications.',
  'lessons': [{'id': 'ai-intro',
               'title': 'What is Artificial Intelligence?',
               'body': 'Artificial Intelligence is the field of building systems that perform '
                       'tasks associated with human intelligence, such as perception, reasoning '
                       'and language. Narrow AI is designed for a specific task; AGI remains a '
                       'research goal.'},
              {'id': 'ai-vs-ml',
               'title': 'AI vs ML vs Deep Learning',
               'body': 'AI is the broad field. Machine Learning is a subset where systems learn '
                       'patterns from data. Deep Learning is a subset of ML based on multi-layer '
                       'neural networks.'}]},
 {'id': 'machine-learning',
  'title': 'Machine Learning Lab',
  'description': 'Explore supervised and unsupervised learning algorithms.',
  'lessons': [{'id': 'ml-supervised',
               'title': 'Supervised Learning',
               'body': 'Supervised learning learns a mapping from input features to known target '
                       'labels. Regression predicts continuous values; classification predicts '
                       'categories.'},
              {'id': 'ml-unsupervised',
               'title': 'Unsupervised Learning',
               'body': 'Unsupervised learning discovers structure without target labels. '
                       'Clustering groups similar samples; dimensionality reduction compresses '
                       'feature representations.'}]},
 {'id': 'deep-learning',
  'title': 'Deep Learning Studio',
  'description': 'Learn neural networks, gradients and model training.',
  'lessons': [{'id': 'dl-neurons',
               'title': 'Neurons and Layers',
               'body': 'A neuron computes a weighted sum plus bias, then applies an activation '
                       'function. Layers compose these operations into a neural network.'}]},
 {'id': 'nlp',
  'title': 'NLP Explorer',
  'description': 'Explore tokenization, sentiment and text processing.',
  'lessons': [{'id': 'nlp-intro',
               'title': 'Natural Language Processing',
               'body': 'NLP builds computational methods for working with human language. Typical '
                       'steps include normalization, tokenization, feature extraction and '
                       'task-specific modeling.'}]},
 {'id': 'transformers',
  'title': 'Transformer Explorer',
  'description': 'Learn attention, tokens, encoders and decoders.',
  'lessons': [{'id': 'tr-attention',
               'title': 'Self-Attention',
               'body': 'Self-attention creates context-aware token representations by comparing '
                       'queries with keys and combining values. Scaled dot-product attention is '
                       'softmax(QKᵀ/√dₖ)V.'}]},
 {'id': 'embeddings',
  'title': 'Embedding Explorer',
  'description': 'Represent text as vectors and compare semantic similarity.',
  'lessons': [{'id': 'emb-vector',
               'title': 'Vector Embeddings',
               'body': 'An embedding maps an item such as a word or sentence to a dense numeric '
                       'vector. Similarity can be estimated using cosine similarity, though model '
                       'choice matters.'}]}]
