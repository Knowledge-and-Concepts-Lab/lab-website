---
title: Continuous-time recurrent networks
linkTitle: Continuous-time recurrence
url: /resources/tensorflow/continuous-recurrent/
build:
  publishResources: false  # only files the page links to are published (not figures/)
weight: 3
notebook: Continuous_demo_FULL.ipynb
exercise: Continuous_demo_skeleton.ipynb
---

This notebook builds a network whose activations change gradually over time, using the
[connectionist](https://pypi.org/project/connectionist/) library from the lab's
[CONNECT](https://github.com/Knowledge-and-Concepts-Lab/CONNECT) project. The model learns to spell three-letter words:
given a static input for a word, it must produce the word's letters in the right order over time.
