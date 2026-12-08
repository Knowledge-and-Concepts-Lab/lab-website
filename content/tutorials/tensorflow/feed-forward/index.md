---
title: "The Rumelhart network: a feed-forward model of semantic cognition"
linkTitle: The Rumelhart network (feed-forward)
url: /resources/tensorflow/feed-forward/
build:
  publishResources: false  # only files the page links to are published (not figures/)
weight: 1
aliases:
  - /resources/keras-feed-forward/
  - /building-a-classic-feed-forward-model-in-kerastensorflow/
  - /index.php/building-a-classic-feed-forward-model-in-kerastensorflow/
notebook: rumelhartnet_with_narrative.ipynb
exercise: RumClass.ipynb
downloads:
  - file: rumpats.csv
    label: the model's target output patterns (downloaded automatically when you run the notebook)
  - file: rumnet_trained_7k.h5
    label: a trained copy of the model, for loading with `load_model`
  - file: NNTemplate.ipynb
    label: a blank template for building your own model, using the XOR problem as the example
---

This notebook builds and trains the Rumelhart model of semantic cognition, which forms the basis for an influential
theory of human knowledge representation in the mind and brain. The model was analysed at length in the 2004 book
*Semantic Cognition* by Tim Rogers and Jay McClelland. A
[précis of the book](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/precis-of-semantic-cognition-a-parallel-distributed-processing-approach/F3157F4E1DFF90DA60B0542E80586468)
appeared in *Behavioral and Brain Sciences*, a [brief overview of the central ideas](https://stanford.edu/~jlmcc/papers/McCRogers03.pdf)
in *Nature Reviews Neuroscience*, and a [more recent *Nature Reviews* article](https://www.nature.com/articles/nrn.2016.150)
shows how the model informs current views of the cortical networks that support conceptual knowledge.
[The LENS version of this tutorial](/resources/building-feed-forward-networks-in-lens/) explains what the model does and
builds it with an older simulator.
