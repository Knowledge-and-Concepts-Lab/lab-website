# Publications without abstracts

These 61 entries are placed on the publication map by title alone. To add an abstract, paste it on the
line after `Abstract:` (any length, line breaks are fine) and leave everything else as it is. Then ask Claude to
run `scripts/pubmap/import_manual_abstracts.py`, which copies filled-in abstracts into the map's data and rebuilds it.
Entries left blank are simply skipped.

Sorted newest first. Counts by type: conference abstract 23, conference paper 27, journal article 8, chapter 1, book 1, thesis 1.

## Zimnicki2026motifs

**Motifs in mental representations of low-level perceptual features**  
Zimnicki, Rogers (2026). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Prior work has demonstrated structured individual differences in mental representations of colors. Do similar differences exist in other low-level domains? We investigated representations of line orientation using triadic comparisons of Gabor patches varying in orientation angle (0-360–é). When we embedded similarity judgments into personalized 2D spaces, own embeddings predicted judgments better than others' embeddings (p<.001), but no better than orientation (p=0.69), suggesting participants represented similarity by orientation, with some variation. When Gabor patches also varied in contrast (high vs. low), own embeddings predicted judgments better than others' (p<.001) and orientation (p<.001), but not better than contrast (p=.08). When instructed to judge similarity by orientation, participants clustered based on similarity judgments made by orientation angle (n = 13) or by contrast (n = 21). This evidence suggests individual differences in mental representations of line orientation; participants may differ in their ability to make judgments based on one stimulus dimension versus another.

## Li2026faces

**Are Faces, Places, and Objects Encoded in the Same Locations across Individual Brains?**  
Li, Colón, Mukherjee, Rogers (2026). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Whole-brain decoding can test whether semantic category information is localized and shared across people or distributed and individualized. We evaluated Iterated LASSO (iLASSO), a two-stage procedure that iteratively selects predictive voxels with L1-regularized multinomial classifiers and estimates category-wise contributions with ridge-regularized fitting. Using nested cross-validation, we applied iLASSO to two independently collected face/place/object fMRI datasets. In both datasets, iLASSO achieved above-chance held-out accuracy (JLP: N=8, M=83.5%, SD=6.0%, p<.001; Neural Fingerprints: N=35 scans, M=60.7%, SD=13.4%, p<.001), comparable to standard LASSO (JLP: M=86.4%, SD=8.0%, p=.11; Neural Fingerprints: M=60.9%, SD=13.5%, p=.85) while selecting more voxels. Decoded coefficient maps revealed face, place, and object information distributed across all four cortical lobes, extending beyond classical category-selective regions. Many selected voxels showed graded multi-category coefficient profiles rather than category-exclusive selectivity, with substantial variation across subjects.

## Colon2026idiosyncratic

**Idiosyncratic codes in distributed minds**  
Colón, Rogers (2026). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Debates about the neural organization of semantic knowledge have long contrasted modular accounts, which posit anatomically specialized regions, with distributed accounts, which emphasize patterns of activity spanning many neural populations. Although multivariate neuroimaging has provided strong evidence for distributed representations, both perspectives often presume that the representational solutions supporting cognition are largely shared across individuals. Here, we challenge that premise by asking whether semantic representations are not only distributed, but also stable within individuals and meaningfully idiosyncratic across people. Using individualized multivariate fMRI decoding across two scanning sessions, we show that representations distinguishing faces, places, and objects are widely distributed across cortex, stable within individuals over time, and heterogeneous across participants. We then use these individualized representational profiles to guide transcranial magnetic stimulation (TMS), showing that stimulating non-canonical, decoding-defined sites selectively disrupts face similarity judgments in a manner comparable to stimulation of a canonical face-selective region. Together, these findings provide causal evidence that semantic representations arise from distributed neural systems whose organization is both stable and person-specific, calling for theories of cognition that make room not only for shared structure, but for the idiosyncratic ways meaning is represented across brains.

## Zimnicki2025triadic

**Triadic comparisons reveal representational motifs in human color perception.**  
Zimnicki, Rogers (2025). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
While individual differences have been found in many aspects of color perception, it is unclear whether mental representations of color vary between individuals in a structured way. To test for structured variability, we collected perceptual similarity judgments for 58 colors in a triadic-comparisons procedure, and from each participant's judgments, embedded the colors into a personalized three-dimensional space. The personalized embedding predicted a participant's similarity judgments on held-out items significantly better than did (a) embeddings from other participants, suggesting reliable individual differences in perceived color similarity (p < 0.0001), and (b) color coordinates in a standardized perceptual color space (CIELAB; p < 0.0005). Across individuals, embedding structure did not vary randomly but fell into two clusters, one encompassing more distinct color categories and the other a more continuous perceptual space. The results suggest the existence of previously unrecognized "motifs" in how people represent colors.



## Liknow

**How Do You Know It’s Real? Controlling False Positives in Whole-Brain Neural Decoding**  
Li, Rogers (2025). Conference paper: Conference on Cognitive Computational Neuroscience (CCN)  

Abstract:
Whole-brain neural decoding can reveal distributed neuro-cognitive representations, but high-dimensional fMRI data make feature selection vulnerable to false positives. We introduce Knockoff-Max (KO-Max), a resampling-based false-positive control framework, and evaluate it with Iterated LASSO (iLASSO), a whole-brain decoding method designed to recover distributed informative voxels. In simulations with controlled ground-truth signals, KO-Max maintained false-positive rates below 0.05 across multiple noise levels. Applied to an existing fMRI dataset decoding visual stimulus category (face, place, or object), KO-Max yielded a sparser but still spatially distributed set of selected voxels after FPR control. These results suggest that distributed neural representations can remain detectable after explicit feature-level false-positive control.

## Li2025iterated

**Iterated LASSO reveals highly distributed and variable representations of faces, places, and objects.**  
Li, Col—n, Mukherjee, Rogers (2025). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Recent studies have used complex regularization procedures for whole-cortex neural decoding, with results suggesting that neural representations may be much more widely distributed and variable than previously suspected. Such work typically requires extensive parallel compute infrastructure, bespoke regularizers, and complicated workflows. We considered whether comparable results can be obtained from the iterated LASSO, a simple algorithm using standard L1 regularization to conduct an iterative voxel-selection scheme. We applied the procedure to decode stimulus class (face, place, or object) from whole-brain 3T-fMRI data individually in each of 8 participants, achieving a remarkable 98% classification accuracy on held-out images. The algorithm found signals in about 8% of voxels across cortex, many appearing outside the traditional occipito-temporal regions thought to support visual object representation. Moreover, the model weights revealed wide variation across participants in how and where stimulus information is neurally encodedâ€”results consistent with prior work that deployed much more complex workflows.

## Colon2025finding

**Finding motifs in mental representations of faces, places, and objects**  
Colon, Rogers (2025). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Cognitive science has long relied on the assumption that mental representations are universal across healthy adults, treating individual differences as random noise. We challenge this assumption by proposing that representations instead conform to a limited set of organizational motifsâ€”systematic patterns shared across subgroups of individuals. Using triadic comparisons and embedding analysis, we examine how people conceptually organize a set of DallE-generated faces, places, and objects that systematically vary in five attributes of interest per domain. We show that individuals cluster into distinct ``representational motifs" when organizing faces, places, and objects. Logistic regression analyses show that these motifs differ in the relative use of image attributes to form mental representations. Our findings demonstrate that variability in conceptual organization is not merely noise, but rather reflects meaningful patterns of shared representational frameworks that emerge naturally.

## Suresh2024categories

**Categories vs Semantic Features: What shape the similarities people discern in photographs of objects?**  
Suresh, Huang, Mukherjee, Rogers (2024). Conference paper: ICLR 2024 Workshop on Representational Alignment  

Abstract:
In visual cognitive neuroscience, there are two main theories about the function of the ventral visual. One suggests that it serves to classify objects (classification hypothesis); the other suggests that it generates intermediate representations from which people can generate verbal descriptions, actions, and other kinds of information (distributed semantic hypothesis). To adjudicate these, we trained two deep convolutional AlexNet models on 330,000 images belonging to 86 categories, representing the intersection of Ecoset images and the semantic norms collected by the Leuven group. One model was trained to produce category labels (classification hypothesis), the other to generate all of an item’s semantic features (distributed semantic hypothesis). The two models learned very different representational geometries throughout the network. We also estimated the human semantic structure of the 86 classes by using a triadic comparison task. The representations acquired by the feature-generating model aligned better with human-perceived similarities amongst images, and better predicted human judgments in a triadic comparison task. The results thus support (distributed semantic hypothesis).

## Mukherjee2024estimating

**Estimating human color-concept associations from multimodal language models**  
Mukherjee, Rogers, Schloss (2024). Conference abstract: Journal of Vision 24 (10), 946-946  

Abstract:
Color-concept associations are important for many facets of visual cognition from object recognition to interpretation of information visualizations. Thus, a key goal in vision science is developing efficient methods for estimating color-concept association distributions over color space. Such methods may also inform how people form associations between colors and abstract concepts despite these color-concept pairs never co-occurring in the natural world. To this end, we investigated the extent to which GPT-4, a multimodal large language model (LLM), could estimate human-like color-concept associations without any additional training. We first collected human association ratings between 70 concepts and a set of 71 colors spanning perceptual color space (UW-71 colors). We then queried GPT-4 to generate analogous ratings when given concepts as words and colors as hexadecimal codes, and compared these association ratings to the human data. Color-concept association ratings generated by GPT-4 were correlated with human ratings (mean r across concepts=. 67) at a level comparable to state-of-the-art methods for automatically estimating such associations from images. The correlations between GPT-4 and human ratings varied across concepts (range: r=. 08–. 93), with the correlation strength itself predicted by the specificity (inverse entropy) of the color-concept concept association distributions (r=. 57, p<. 001). Although GPT-4’s performance was also predicted by concept abstractness (r=-. 42, p<. 001), this effect was dominated by specificity when both factors were entered into a model together (specificity: p<. 001, abstractness: p=. 25). These results suggest that GPT-4 can be used as a tool for estimating associations between concepts and perceptual properties, like color, with better accuracy for high-specificity concepts. They also suggest that learning both word-to-percept structure and word-to-word structure, as multimodal LLMs do, might be one way to acquire associations between colors and abstract concept words.

## Jensen2024unfolding

**Unfolding Structure in the Drawings of Cubes**  
Jensen, Rogers, Travers, Kirkorian et al. (2024). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Capturing a three-dimensional object in drawing on a two-dimensional surface is a challenging task for both children and many adults. Prior research has investigated several factors that influence this ability, including age, gender, and various spatial abilities. The current study investigates whether contemporary data science tools, including deep neural network models of vision and crowd-based similarity ratings, capture systematic latent structure in children’s and adults’ drawings of cubes. We then consider whether the novel metrics predict characteristics of the drawer including both the previously studied demographics age and gender, as well as children’s motor skill as measured by performance on paper-folding task. Further, we examined whether predictive relationships differed as a function of the drawing medium (marker on paper, stylus on a tablet, finger on a tablet). Results varied across the three drawing tasks, with drawing with marker and paper resulting in highest predictions of motor function from the measures (59% of variance for offset, 62% of the variance for angle, ps < .01). Interestingly, girls overall scored better on the paper folding metrics, but higher-quality drawing scores for boys predicted better paper folding in boys, whereas the reverse was true for girls. These and other results will be discussed in terms of the potential value of this novel approach for using drawings to characterize cognitive, behavioral, and motor characteristics of children.



## Colon2024semanticb

**Semantic distance organizes social knowledge: Insights from semantic dementia and cross-modal conceptual space**  
Colón, Rogers, Lambon Ralph (2024). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Our interaction with others largely hinges on how we semantically organize the social world. The organization of such conceptual information is not static‚Äîas we age, our experiences and ever-changing anatomy alter how we represent and arrange semantic information. How does semantic distance between concepts affect this organization, particularly for those with pathological deficits in semantic knowledge? Using triplet judgment responses collected from healthy participants, we compute an ordinal similarity embedding for a set of social words and images that vary in the dimensions of age and gender. We compare semantic distances between items in the space to patterns of error in a word-picture matching task performed by patients with semantic dementia (SD). Error patterns reveal that SD patients retain gender information more robustly than age information, and that age-related errors are a function of linear distance in age from a concept word. The distances between probed and exemplar items in the resulting conceptual map reflect error patterns in SD patient responses such that items semantically closer to a probed concept‚Äîin gender category or in linear age‚Äîare more likely to be erroneously chosen by patients in a word-picture matching task. To our knowledge, this is the first triplet embedding work to embed representations of words and images in a unified space, and to use this space to explain patterns of behavior in patients with impaired social semantic cognition.

## Suresh2023deep

**Can deep convolutional networks explain the semantic structure that humans see in photographs?**  
Suresh, Mukherjee, Rogers (2023). Conference abstract: Journal of Vision 23 (9), 5634-5634  

Abstract:
Deep convolutional networks (DCN) have been proposed as useful models of the ventral visual processing stream. This study evaluates whether such models can capture the rich semantic similarities that people discern amongst photographs of familiar objects. We first created a new dataset that merges representative images of everyday concepts (taken from the Ecoset) with the large semantic feature set collected by the Leuven group. The resulting set includes~ 300,000 images depicting items in 86 different semantic categories including 46 animate items (reptiles, insects and mammals) and 40 inanimate (vehicles, instruments, tools, and kitchen items). Each category is also associated with values on a set of~ 2000 semantic features, generated by human raters in a prior study. We then trained two variants of the AlexNet architecture on these items: one that learned to activate just the corresponding category label, and a second that learned to generate all of an item’s semantic features. Finally, we evaluated how accurately the learned representations in each model could predict human decisions in a triplet-judgment task conducted using photographs from the training set. Both models predicted some human triplet judgments better than chance, but the model trained to output semantic feature vectors performed better and captured more levels of semantic similarity. Neither model, however, performed as well as an embedding computed directly from the semantic feature norms themselves. The results suggest that deep convolutional image classifiers alone do a poor job capturing the semantic similarity structure that drives human judgments, but that alterations in the training task–in particular, training on output vectors that express richer semantic structure–can greatly overcome this limitation.

## Frigo2023evidence

**Evidence for heuristic evidence weighting in real-world beliefs**  
Frigo, Rogers (2023). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Cognitive models of learning often propose that belief formation is rational: new experience is combined with prior belief to support statistically optimal inferences. Why then are false beliefs so ubiquitous and difficult to correct? Prior work using a novel category-learning paradigm suggests that false beliefs may arise from the way that learners, when presented with contradictory information, choose to weight different information sources. When at least one source provides evidence highly consistent with the learner’s current belief, other sources are strongly discounted and little belief change is observed; but when evidence from the most agreeable source is more discrepant with the learner, other sources receive proportionally more weight and effect larger belief change. The current work assesses whether a similar model explains patterns of belief change, not in a novel lab-based task, but for propositional real-world beliefs held by participants prior to coming into the lab. In a paradigm analogous to the previous category-learning study, participants known to hold a polarized opinion on a controversial topic read arguments varying in agreement and/or opposition to that opinion. The discrepancy between the participant’s existing belief and that expressed by the arguments was experimentally varied. The pattern of belief change was remarkably similar to that observed in the novel category-learning task, suggesting that a similar underlying model can explain belief elasticity even for existing real-world beliefs.

## Colon2023yours

**Yours and ours: Individual and group differences in semantic organization from triplet judgements of faces**  
Colon, Rogers (2023). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
How are our conceptual representations organized, and how does this semantic structure differ in individuals or groups? We included 36 faces from the Chicago Face Database (Ma et al., 2015) varying in race, gender, and facial expression in a triplet judgement task, where participants were showed a target face and asked which of two other faces is most similar to the target face expression. Each of our 71 participants completed 1,012 triplet judgements. Using their judgements, we fit individualized embeddings capturing distances between faces in semantic space, resulting in 71 embeddings. We calculated the Procrustes similarity between all pairs of embeddings and clustered similarities, revealing four clusters of respondents. Each cluster organized faces differently, indicating group-wide differences in semantic organization of expression. At the individual level, we find that each participant’s responses for held-out items are better predicted by their own embedding than by other participants’ embeddings, p < .00001.

## Mukherjee2022images

**From images to symbols: Drawing as a window into the mind**  
Mukherjee, Huey, Rogers, Fan (2022). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Drawing is a powerful cognitive technology for creating external representations of thought.
While drawings have long provided inspiration to researchers in many areas of cognitive science, including psychology, machine learning, and neuroscience, these communities have not generally had opportunities to interact and share insights.
The goal of this workshop is to bring together perspectives from multiple disciplines to explore the question of how humans use drawings to communicate knowledge, catalyzing new opportunities for multidisciplinary collaboration.
We are introducing a novel ``flipped'' format wherein we will hold three virtual seminars in the weeks leading up to CogSci 2022, each highlighting insights from Machine Learning, Neuroscience, and Developmental Science, respectively.
Holding these thematic seminars in advance will enable us to attract a broader audience for our event and focus on promoting informal interaction among workshop attendees at the on-site event.

## Mukherjee2022colorconcept

**Color-concept associations reveal an abstract conceptual space**  
Mukherjee, Schloss, Lessard, Gleicher et al. (2022). Conference abstract: Journal of Vision 22 (14), 4408-4408  

Abstract: 
People have systematic associations between concepts and colors, and concepts can be represented as distributions of association strengths across color space (Schloss et al., 2018; Rathore et al., 2018). These patterns of color-concept associations are highly structured, which may be critical in explaining how people flexibly draw conceptual inferences about colors across contexts (Mukherjee et al., 2021). Here we consider the structure of the semantic space defined by color-concept associations, evaluating three hypotheses. First, the structure may be arbitrary, so that items evoking similar color associations are conceptually unrelated. Second, it may be redundant with the conceptual structure apparent in natural language, as estimated via word-embeddings computed from large corpora. Third, it may express a representational space important to human cognition but distinct from those latent in natural language. To adjudicate these possibilities, we selected 30 concepts spanning 6 semantic domains (clothes, emotions, scenes, fruits, directions, times-of-day) and collected association ratings between each concept and 58 colors sampled across CIELAB color space. Pairwise dissimilarities between concepts in this color-concept association space could be well captured by embedding them in a reduced 3-dimensional space, where concepts with similar color-concept associations were embedded near each other. A comparison of these embeddings to those extracted from natural-language corpora revealed highly distinct conceptual spaces. To determine whether the color-concept space is reflected in mental representations of word meanings, we used a triadic comparison task to embed the same items based on direct judgments of semantic similarity. These correlated more strongly with color-concept similarities, suggesting that the color-concept associations express aspects of semantic knowledge beyond color that elude word-embeddings derived from language corpora, supporting our third hypothesis. The results provide an initial basis for understanding abstract conceptual relations in human cognition through the lens of visual properties of concepts—in this case, color-concept associations.


## Mukherjee2021mapping

**Mapping a low-dimensional space of color-concept associations**  
Mukherjee, Rogers, Lessard, Gleicher et al. (2021). Conference abstract: Journal of Vision 21 (9), 2788-2788  

Abstract:
People systematically associate colors and concepts, a phenomenon that can either help or hinder the interpretation of color in information visualizations. For instance, by applying optimization algorithms on color-concept association ratings, one can create palettes that are easily interpretable without legends (Schloss et al, 2018). Yet such optimization requires the designer to quantify associations between each concept and a large range of colors, to avoid the conflicts that arise when multiple concepts evoke the same strongest associates. Collecting association ratings for all possible colors and concepts is prohibitively costly and time-consuming. We therefore considered whether the space of color-concept associations can be expressed using low-dimensional representations. If so, that would mitigate the need for exhaustive human ratings and enable extrapolation of a limited set of ratings to new concepts and colors. To test this possibility, we collected color-concept association ratings for 30 concepts (spanning diverse concrete and abstract conceptual domains) and 58 colors (sampled uniformly over CIELAB space). Using principal components analysis (PCA) on the mean color-concept association ratings, we determined 8 ‘color profiles’ that strongly captured the structure of color-concept associations (90% variance explained). From these profiles, we fit regression models to estimate association ratings between new, unobserved concepts and colors. These models predicted both how sensitive each profile was to hue, lightness, and chroma and what blend of the 8 profiles best captured the color associations for a given concept. Using a leave-one-out approach and querying a subset of colors, we strongly predicted ratings for held-out concepts (mean correlation of 0.82 between true and predicted ratings). Our method can be used to automatically generate easily-interpretable color palettes for visual communication. Moreover, our results indicate that the mental representations underlying color-concept associations are highly structured, opening the way for a more principled understanding of color semantics.

## Jackson2021reverseengineering

**Reverse-engineering the cortical architecture for controlled semantic cognition**  
Jackson, Rogers, Lambon Ralph (2021). Journal article: Nature Human Behaviour  
Link: https://doi.org/10.1038/s41562-020-01034-z  

Abstract:
We employ a reverse-engineering approach to illuminate the neurocomputational building blocks that combine to support controlled semantic cognition: the storage and context-appropriate use of conceptual knowledge. By systematically varying the structure of a computational model and assessing the functional consequences, we identified the architectural properties that best promote some core functions of the semantic system. Semantic cognition presents a challenging test case, as the brain must achieve two seemingly contradictory functions: abstracting context-invariant conceptual representations across time and modalities, while producing specific context-sensitive behaviours appropriate for the immediate task. These functions were best achieved in models possessing a single, deep multimodal hub with sparse connections from modality-specific regions, and control systems acting on peripheral rather than deep network layers. The reverse-engineered model provides a unifying account of core findings in the cognitive neuroscience of controlled semantic cognition, including evidence from anatomy, neuropsychology and functional brain imaging.

## Mukherjee2020task

**How does task structure shape representations in deep neural networks?**  
Mukherjee, Rogers (2020). Conference paper: NeurIPS 2020 Workshop on Shared Visual Representations in Human and Machine Intelligence (SVRHM)  

Abstract:
While modern deep convolutional neural networks can be trained to perform at human levels of object recognition and learn visual features in the process, humans use vision for a host of tasks beyond object recognition including — drawing, acting, and making propositional statements. To investigate the role of task structure on the learned representations in deep networks we trained separate models to perform two tasks that are simple for humans — imagery and sketching. Both models encoded a bitmap image with the same encoder architecture but used either a deconvolutional decoder for the imagery task or an LSTM sequence decoder for the sketching task. We find that while both models learn to perform their respective tasks well, the sketcher model learns representations that can be better decoded to provide visual information about an input including — shape, location, and semantic category highlighting the importance of output task modality in learning robust visual representations.

## Mukherjee2020finding

**Finding meaning in simple sketches: How do humans and deep networks compare?**  
Mukherjee, Rogers (2020). Conference abstract: Journal of Vision 20 (11), 1026-1026  

Abstract:
Picasso famously showed that a single unbroken line, curved and angled just so, can depict a dog, penguin, or camel for the human viewer. What accounts for the ability to discern meaning in such abstract stimuli? Deep convolutional image classifiers suggest one possibility: perhaps the visual system, in learning to recognize real objects, acquires features sufficiently flexible to capture meaningful structure from much simpler figures. Despite training only on color photographs of real objects, such models can recognize simple sketches at human levels of performance (Fan, Yamins, & Turk-Browne, 2018). We consider whether the internal representations arising in such a model can explain the perceptual similarities people discern in sketches of common items. Using a triadic comparison task, we crowdsourced similarity judgments for 128 sketches drawn from 4 categories—birds, cars, chairs, and dogs (Mukherjee, Hawkins, & Fan, 2019). On each trial, participants decided which of two sketches was most perceptually similar to a third. From thousands of judgments we computed low-dimensional nonmetric embeddings, then compared these human-derived embeddings to representational structures extracted for the same sketches from the deepest fully-connected layer of the VGG-19 image classifier. VGG-19 representations predicted human triadic comparison judgments with 59% accuracy--reliably better than chance, but still quite poor given chance performance of 50%. Embeddings derived from human judgments predicted held-out judgments with 75% accuracy. 2D embeddings derived from VGG-19 vs triadic-comparison differed starkly, with semantic category structure dominating the human-derived embedding and only weakly discernable in network representations. And yet network representations reliably captured some semantic elements: latent components predicted whether a given sketch depicted a living or non-living thing with 90% accuracy. Thus while the visual features extracted by VGG-19 discern some semantic structure in sketches, they provide only a limited account of the human ability to find meaning in abstract visual stimuli.

## Jackson2020positive

**Positive Effects of a Developmental Period Without Control**  
Jackson, Lambon Ralph, Rogers (2020). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Executive control processes allow task-appropriate behaviour across cognitive domains, yet, children have a long devel-opmental period with little or no control. Traditionally, this is viewed as a negative but necessary consequence of the timetaken for prefrontal development and learning control processes. Here we examine a recent model of controlled semanticcognition (https://biorxiv.org/cgi/content/short/860528v1) as a test case to present evidence for an alternative (yet perhaps,complementary) view; that a developmental period without control has a positive functional role in learning. Varying thelength of a developmental period without control, we identify an optimal period (around one third of the learning time)which allows conceptual learning to happen much faster, without loss of conceptual abstraction ability. This speeding ismediated by the way control interacts with representation regions (deeper multimodal ¿ shallower input areas). This hasimplications for our understanding of controlled semantic cognition and the development of control more generally.

## Campbell2020disentangling

**Disentangling Generativity in Visual Cognition**  
Campbell, Rogers (2020). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Human knowledge is generative: from everyday learning people extract latent features that can recombine to producenew imagined forms. This ability is critical to cognition, but its computational bases remain elusive. Recent researchwith -regularized Variational Autoencoders (-VAE) suggests that generativity in visual cognition may depend on learningdisentangled (localist) feature representations. We tested this proposal by training -VAEs and standard autoencoders toreconstruct bitmaps showing a single object varying in shape, size, location, and color, and manipulating hyperparame-ters to produce differentially-entangled feature representations. These models showed variable generativity, with somestandard autoencoders capable of near-perfect reconstruction of 43 trillion images after training on just 2000. However,constrained -VAEs were unable to reconstruct images reflecting feature combinations which were systematically withheldduring training (e.g. all blue circles). Thus, deep auto-encoders may provide a promising tool for understanding visualgenerativity and potentially other aspects of visual cognition.

## Poldrack2019importance

**The Importance of Standards for Sharing of Computational Models and Data**  
Poldrack, Feingold, Frank, Gleeson et al. (2019). Journal article: Computational Brain \& Behavior  
Link: https://doi.org/10.1007/s42113-019-00062-x  

Abstract:
The target article by Lee et al. (in review) highlights the ways in which ongoing concerns about research reproducibility extend to model-based approaches in cognitive science. Whereas Lee et al. focus primarily on the importance of research practices to improve model robustness, we propose that the transparent sharing of model specifications, including their inputs and outputs, is also essential to improving the reproducibility of model-based analyses. We outline an ongoing effort (within the context of the Brain Imaging Data Structure community) to develop standards for the sharing of the structure of computational models and their outputs.

## Musslick2019understanding

**Understanding interactions amongst cognitive control, learning and representation**  
Musslick, Novick, Webb, Frankland et al. (2019). Conference abstract: Proceedings of the Annual Meeting of the Cognitive Science Society 41  

Abstract:
Research in cognitive control investigates how cognition and behavior get tailored to suit behavioral goals in particular task contexts. The work often focuses on mechanisms that adjudicate competition amongst simultaneously active but mutually incompatible representations. The objects of control—the competing representations—are often cast as fixed entities: control influences interactions among these but does not shape the representations themselves. Conversely, research into the origins of mental representations (perceptual, linguistic, semantic, etc.) often neglects questions central to theories of control: whether and how the acquired representations support flexible task-dependent behaviors, the degree to which learning produces representations that compete or cooperate within and across tasks, or the extent to which learned representations require task-dependent potentiation to operate effectively.
Recent work within each tradition suggests, however, that control, learning, and representation are tightly interconnected. First, the degree to which control is required for any given task and stimulus domain depends critically on the nature, structure, strength, and compatibility of the underlying representations, which in turn arise from learning and experience. Second, when the same items are engaged in a variety of different tasks, it may be useful to exploit a common representation across tasks, or to learn different representations for each, or to find some middle ground—thus learning must produce a flexible set of representations suited to control demands and capturing shared structure within and across task contexts. Third, since control shapes the flow of activation within sensory, motor, and associative systems, it must also constrain activation-dependent learning within and between these systems—that is, the representations acquired must depend to some degree upon control.

## Jensen2019symbol

**Symbol grounding boosts transfer in addition learning**  
Jensen, Murphy, Young, Alibali et al. (2019). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Early math instruction often prioritizes rapid retrieval of mathematical facts, (e.g. 4 + 6 = ; 10), an approach thatpromotes quick recall of sums but with limited transfer to unstudied problems. We consider how this pattern changeswhen the learning scenario highlights the quantities that underlie symbols. Adult participants learned a novel base 8addition task using alphabetic symbols to indicate quantities (e.g. AG + AF = ). They practiced with symbols onlyor with symbols grounded in quantitative representations. When tested in the same format as participants were trained,studied problems were learned equally well but symbol-only learners transferred only to identical-elements problems (e.g.AG + AF transferred to AF + AG). Grounded learners showed better transfer to problems involving novel quantities.The results suggest, in contradiction to some other recent findings, that arithmetic transfer is boosted when the learningscenario highlights quantitative meaning denoted by number symbols.

## Frigo2019investigating

**Investigating the factorial structure of widespread false beliefs**  
Frigo, Rogers (2019). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Cognitive science often views human learning as rational. Why then do false beliefs arise, and why are they resistantto change? False beliefs might arise when people (1) lack knowledge in some domain, (2) adopt beliefs aligning withimplicit causal theories, or (3) encounter, through media or social networks, sets of beliefs that strongly covary. To testthese hypotheses we composed a survey assessing beliefs about matters of fact across a wide range of knowledge domainsand collected responses from 500 MTurkers. We then conducted a factor analysis to determine which false beliefs co-vary together, clustered respondents to find groups that adopt comparable false belief sets, and used regression to identifysociodemographic and media-consumption features that predict susceptibility to different kinds of false beliefs. The resultssuggest that some kinds of false belief may arise and persist merely from covariance in the opinions learners encounter insocial life.

## Sen2018machine

**Machine Beats Human at Sequencing Visuals for Perceptual-Fluency Practice.**  
Sen, Patel, Rau, Mason et al. (2018). Conference paper: International Educational Data Mining Society  

Abstract:
In STEM domains, students are expected to acquire domain knowledge from visual representations that they may not yet be able to interpret. Such learning requires perceptual fluency: the ability to intuitively and rapidly see which concepts visuals show and to translate among multiple visuals. Instructional problems that engage students in nonverbal, implicit learning processes enhance perceptual fluency. Such processes are highly influenced by sequence effects. Thus far, we lack a principled approach for identifying a sequence of perceptual-fluency problems that promote robust learning. Here, we describe a novel educational data mining approach that uses machine learning to generate an optimal sequence of visuals for perceptual-fluency problems. In a human experiment, we show that a machine-generated sequence outperforms both a random sequence and a sequence generated by a human domain expert. Interestingly, the machine-generated sequence resulted in significantly lower accuracy

## ROGERS2018x

**ヒトの神経―意味コードにおける普遍性と多様性**  
Rogers (2018). Journal article: 認知心理学研究  

Abstract:
What causes patterns of functional specialization in the human brain? Are such responses built into our genetic inheritance, or do they arise through learning and experience with environmental structure? The nature and extent of diversity in human cognition hinges upon answers to these questions. I will discuss new work suggesting that the functional profiles of different cortical regions are jointly constrained by their long-range anatomical connectivity and by learning and experience. At a coarse scale this arrangement produces homologies across individuals with little effect of experience, but at a finer scale, substantial individual variability can be observed. I will support these arguments with reference to new brain imaging, computational modeling, and patient studies of semantic memory—the form of memory that supports knowledge about the meanings of words and objects. The convergence of methods suggests a new account of semantic representation that reconciles long-standing theoretical disputes.

## Jensen2018children

**Children regularize object shape but not object color in visual recognition tasks**  
Jensen, Rogers, Simmering (2018). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
When concepts erode with neuropathology, patients lose knowledge of the visual details that differentiate related items,such as the hump of a camel or the color of a pumpkin. Consequently they fail to differentiate real vs chimeric itemsdiffering in these properties. We assessed whether the same pattern is observed over conceptual development. Childrenviewed a real and chimeric item differing in a single property and decided which was real and which silly. For some items,the correct choice was more prototypic (e.g. a donkey vs a donkey with a hump); for others, less (e.g. a camel vs a camelwith no hump). Stimuli differed in their shape/parts or in color. Like patients with semantic impairments, children moreoften failed to recognize items with atypical parts, even when these were successfully named. The reverse pattern wasobserved for the color task. These results importantly constrain theories of conceptual development.

## Frigo2018other

**The other Fox News effect: Attractive people and women more strongly impactbelief formation**  
Frigo, Rogers (2018). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
In everyday learning, people often receive conflicting information from different sources. What factors determine whichsources influence learning? In this study, we consider whether social characteristics of a source, such as attractivenessand gender, affect belief-updating in a simple category learning task. Participants sorted novel stimuli into two categories.After establishing an initial category boundary, two companions were introduced from whom categorization advice wasreceived. These sources did not always agree, and participants were never told which of them was correct. Acrossparticipants, the gender and attractiveness of the companions was varied. After 300 trials receiving this feedback for arange of stimuli, participants category boundaries were again measuredallowing a determination of belief-shifts. For bothmale and female participants, attractiveness had a significant impact, and female sources were afforded more weight thanmales. Our results suggest that category learning can be influenced by social factors like gender and attractiveness.

## Rogers2017lucid

**LUCID science: Advancing learning through human-machine cooperation.**  
Rogers, Kalish (2017). Conference abstract: Proceedings of the Annual Meeting of the Cognitive Science Society 39  

Abstract:
This symposium presents four collaborative research
projects conducted as part of LUCID, a unique crossdisciplinary graduate training program funded by the NSF’s
National Research Traineeship mechanism. LUCID trains
scientists from computational and behavioral disciplines to
advance basic and applied research in domains where
machines are used to instruct, predict, understand, respond
to or learn from human users. Such human-machine
interactions have a remarkably broad range of application—
in public and private education across the lifespan, industry
and information technology, public and private health
management, social networking and communication,
robotics and human-computer interaction, national security,
public policy, and, of course, basic research into the nature
of learning, cognition, and intelligent behavior.
The current talks all consider how machine learning,
cognitive modeling, and data-science might be integrated to
address core questions in human learning and education.
How can computational learning models best be leveraged
to speed knowledge acquisition and breadth of transfer in
educational contexts? How can we efficiently measure
perceptual and cognitive structures online or in the lab?
How do such structures change with increasing knowledge
or expertise? How can cognitive models developed to
explain behavior in simple lab-based tasks be extended to
aid learning in educational contexts? And, if human beings
are rational learners as most models assume, how do false
beliefs arise and why are they so widespread?
The speakers consider answers to these questions that
arise at the intersection of computer science, engineering,
psychology, and education sciences. Sen, Meng, Matthews,
Alibali, and Zhu consider how state of the art search
techniques in machine learning, combined with cognitive
models of human learning, can yield prescriptions for the
optimal “diet” of practice in any given learning task.
Mason, Nowak, and Rau describe research using a novel
adaptive-sampling tool to measure the perceptual
similarities discerned by undergraduates amongst diagrams
of molecules, with the aim of understanding which
perceptual features support or undermine a good
understanding of the underlying chemical structure. Binzak,
Sievert, Murphy and Hubbard apply contemporary
multidimensional scaling algorithms to show that single
digit number concepts differ qualitatively in experts and 
novices, and consider the implications for our developing
understanding of numerical representation in the brain.
Finally, Frigo and Rogers describe behavioral and
simulation work suggesting a new hypothesis about how
and why learning can go so wrong when information
propagates in social networks.

## LambonRalph2017neural

**The neural and computational bases of semantic cognition**  
Lambon Ralph, Jefferies, Patterson, Rogers (2017). Journal article: Nature Reviews Neuroscience  
Link: https://doi.org/10.1038/nrn.2016.150  

Abstract:
Semantic cognition refers to our ability to use, manipulate and generalize knowledge that is acquired over the lifespan to support innumerable verbal and non-verbal behaviours. This Review summarizes key findings and issues arising from a decade of research into the neurocognitive and neurocomputational underpinnings of this ability, leading to a new framework that we term controlled semantic cognition (CSC). CSC offers solutions to long-standing queries in philosophy and cognitive science, and yields a convergent framework for understanding the neural and computational bases of healthy semantic cognition and its dysfunction in brain disorders.


## Lu2016interactive

**An interactive model accounts for both ultra-rapid superordinate classificationand basic-level advantage in object recognition**  
Lu, Rogers (2016). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
While people are faster to categorize objects at an intermediate or basic level of specificity (e.g. “bird”), severalrecent studies have shown them to have much earlier access to more general category information (e.g. “animal”). Ultra-rapidsuperordinate classification has been taken as evidence that recognition processes are largely feed-forward. In simulations witha deep neural network model, we show that this conclusion does not follow: even a model that is fully recurrent and interactiveshows ultra-rapid superordinate classification patterns when tested with analogs of behavioral tasks such as rapid serial visualpresentation or deadline classification. Moreover, this recurrent model explains recently-observed similarities and differencesin the time-course of classification as estimated by electro-encephlography (EEG) versus human electro-corticography (ECoG),and also account for the well-known basic-level advantage in non-speeded classification. These results provide evidence thatultra-rapid and unconstrained visual object recognition is supported by interactive processes in the brain.

## Jensen2016modeling

**Modeling the Influence of Knowledge on Recognition: Connecting visualrecognition behavior across development to PDP computational models ofsemantic knowledge**  
Jensen, Simmering, Rogers (2016). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Recent behavioral findings in children’s selection of a “real” versus “silly” animal demonstrated a developmentalchange wherein younger children select chimeric animals with regular forms (e.g., a seal with four legs, a camel with no hump)as real. To reduce verbal demands while maintaining the same stimuli, we developed a touch screen change-detection task inwhich children (4 – 7-years-old) were instructed to locate a single changing feature (e.g., a rhinoceros with and without a horn)as fast as possible. Children were faster to find changes when the feature appeared on animals with more prototypic animalforms (e.g., a donkey with and without a hump) when compared to animals with atypical forms (e.g., a camel with and withouta hump). Alongside exploration via computational models, these findings suggest that children’s real-world object recognitionis supported by the interplay of semantic knowledge, informed by covariation among visual features, and visual recognition.

## Alibali2015connecting

**Connecting learning, memory, and representation in math education**  
Alibali, Kalish, Rogers, Sloutsky et al. (2015). Conference abstract: Proceedings of the Annual Meeting of the Cognitive Science Society 37  

Abstract:
In math education the goal is for children not only to master the materials and problems presented, but to understand underlying principles and properties that can be applied broadly to new problems and situations. Teachers in the classroom and policy-makers in Washington thus are both faced with what is essentially a cognitive question: What instructional regimes and practices will produce rapid learning, deep understanding, and broad transfer? This question has often been approached without connection to cognitive theories of learning, memory, and representation, but the gap has begun to narrow. On one hand, it is now known that domain-general learning mechanisms can acquire quite abstract and structured representations that go beyond the perceptual structure of the environment—a critical requirement for any theory of mathematical knowledge. Conversely studies in math cognition have revealed counter-intuitive behaviors that find ready explanations in cognitive models of learning in other domains. For instance, children, adults, and even math teachers reliably judge some three-sided figures to be better triangles than others, sometimes denying that irregular threesided figures are in fact triangles. 1 Children transitioning from arithmetic to algebra often generate incorrect solutions to equations because they have learned to ignore the equal sign2. Such examples suggest that math learning can be subject to the same factors that govern learning other domains. Yet it remains unclear whether such effects are epiphenomenal, or whether they hint at important common principles underlying concept acquisition across multiple domains.

## Schapiro2013role

**The role of sleep in consolidating semantic knowledge**  
Schapiro, Rogers, Norman, Chen et al. (2013). Conference abstract: J Vis 13, 666-666  

Abstract:
Sleep is thought to be crucial for initial placement of new arbitrary, episodic information into cortical knowledge structures. During slow wave sleep (SWS), the hippocampus replays memories of recent experiences, promoting consolidation of the memories in cortex.
.

## Schapiro2013neural

**Neural representations of events arise from temporal community structure**  
Schapiro, Rogers, Cordova, Turk-Browne et al. (2013). Journal article: Nature Neuroscience  
Link: https://doi.org/10.1038/nn.3331  

Abstract:
Our experience of the world seems to divide naturally into discrete, temporally extended events, yet the mechanisms underlying the learning and identification of events are poorly understood. Research on event perception has focused on transient elevations in predictive uncertainty or surprise as the primary signal driving event segmentation. We present human behavioral and functional magnetic resonance imaging (fMRI) evidence in favor of a different account, in which event representations coalesce around clusters or 'communities' of mutually predicting stimuli. Through parsing behavior, fMRI adaptation and multivoxel pattern analysis, we demonstrate the emergence of event representations in a domain containing such community structure, but in which transition probabilities (the basis of uncertainty and surprise) are uniform. We present a computational account of how the relevant representations might arise, proposing a direct connection between event learning and the learning of semantic categories.

## Jun2013learning

**Learning from human-generated lists**  
Jun, Zhu, Settles, Rogers (2013). Conference paper: International Conference on Machine Learning  

Abstract:
Human-generated lists are a form of non-iid data with important applications in machine learning and cognitive psychology. We propose a generative model - sampling with reduced replacement (SWIRL) - for such lists. We discuss SWIRL’s relation to standard sampling paradigms, provide the maximum likelihood estimate for learning, and demonstrate its value with two real-world applications: (i) In a ""feature volunteering"" task where non-experts spontaneously generate feature=>label pairs for text classification, SWIRL improves the accuracy of state-of-the-art feature-learning frameworks. (ii) In a ""verbal fluency"" task where brain-damaged patients generate word lists when prompted with a category, SWIRL parameters align well with existing psychological theories, and our model can classify healthy people vs. patients from the lists they generate.


## Stilp2010efficient

**Efficient coding of attenuated correlation among complex acoustic dimensions.**  
Stilp, Rogers, Kluender (2010). Conference abstract: The Journal of the Acoustical Society of America 128 (4_Supplement), 2455-2455  

Abstract:
If sensorineural systems are efficient, redundancy should be extracted to optimize information processing. Stilp et al. reported efficient coding of a robust correlation (r2 = 0.95) among complex acoustic attributes following passive exposure [J. Acoust. Soc. Am. 124, 2493 (2008)] and through continuous active testing [J. Acoust. Soc. Am. 126, 2203–2204 (2009)]. Across studies, discrimination of differences between sounds orthogonal to the correlation is initially poor relative to sounds consistent with the correlation. Only following continued testing, listeners discovered variance inconsistent with the correlation, and discrimination of orthogonal sounds improved. Present studies examine how strong a correlation must be to create these perceptual changes. Listeners discriminated stimuli (AXB) for which the correlation between two complex independent dimensions, attack/decay (AD) and spectral shape (SS), varied. Poorer discrimination of differences that do not respect the correlation persists when the range over which AD/SS covary is truncated (r2 = 0.65), and when orthogonal sounds are modestly oversampled (r2 = 0.89). When correlations are decreased by extreme oversampling of orthogonal sounds (r2 = 0.69) or addition of orthogonal sounds with more extreme values (r2 = 0.69), effects diminish. Connectionist models employing principal components analysis consistently predict listener performance across experiments.

## Schapiro2010structure

**The structure of event representations: behavioral, imaging, and computational investigations**  
Schapiro, Rogers, Botvinick (2010). Conference paper: Proceedings of the Annual Meeting of the Cognitive Science Society  

Abstract:
Event segmentation is often thought to rely on the identification of points in a sequence where there is relative uncertainty about what will happen next. We exposed participants to sequences of stimuli that had temporal structure but no variability in predictive uncertainty: each stimulus could be followed by four others with equal probability. We found reliable parsing between groups of stimuli that were preceded and followed by overlapping sets of items, suggesting that people are sensitive to temporal statistics beyond predictive uncertainty. We hypothesized that this reflects learning of temporal category structure, with items that occur in overlapping temporal contexts represented as belonging to the same category. Supporting this idea we found that, following exposure to the same structured sequence, participants sorted items based on their temporal contexts. To elucidate the mechanisms and representations supporting this behavior we consider alternative computational models of temporal structure learning and present preliminary fMRI results.

## Rogers2010humans

**Humans learn using manifolds, reluctantly**  
Rogers, Kalish, Harrison, Zhu et al. (2010). Conference paper: Advances in Neural Information Processing Systems  

Abstract:
When the distribution of unlabeled data in feature space lies along a manifold, the information it provides may be used by a learner to assist classification in a semi-supervised setting. While manifold learning is well-known in machine learning, the use of manifolds in human learning is largely unstudied. We perform a set of experiments which test a human's ability to use a manifold in a semi-supervised learning task, under varying conditions. We show that humans may be encouraged into using the manifold, overcoming the strong preference for a simple, axis-parallel linear boundary.

## Stilp2009efficient

**Efficient coding of correlated complex acoustic dimensions through active listening.**  
Stilp, Rogers, Kluender (2009). Conference abstract: The Journal of the Acoustical Society of America 126 (4_Supplement), 2203-2203  

Abstract:
Efficient coding extracts and exploits redundancy to optimize information processing in sensorineural systems. Stilp et al. [J. Acoust. Soc. Am. 124, 2496 (2008)] reported evidence for rapid and efficient adaptation to correlation among complex acoustic attributes. In the study, following passive exposure to highly correlated stimulus features, discriminability of sound pairs violating the correlation is temporarily lost before subsequent recovery via active testing with stimuli whose features were poorly correlated. The present study examines listeners’ ability to extract and exploit correlation between stimulus attributes exclusively through active testing. Listeners discriminated stimuli (AXB) for which two complex, independent dimensions, attack/decay (AD) and spectral shape (SS), were highly correlated (r2=0.96). In the first testing block of 128 trials, discrimination of sound pairs respecting the correlation is superior to sound pairs violating the correlation. Only through successive testing blocks, listeners discover variance orthogonal to the otherwise perfect correlation between AD and SS, and discrimination recovers to baseline levels. Listener performance will be discussed within the context of maximum likelihood and connectionist models.

## Kluender2009vowelinherent

**Vowel‐inherent spectral change enhances adaptive dispersion.**  
Kluender, Stilp, Rogers, Kiefte (2009). Conference abstract: The Journal of the Acoustical Society of America 125 (4_Supplement), 2695-2695  

Abstract:
Despite wide diversity among particular vowel sounds used across the world’s languages, there are profound systematicities across languages. Whether sets of three, five, seven, or more vowel sounds are used, vowels that comprise these sets have substantial commonality across languages. Using static measures of vowel spectra, Lindblom and colleagues have demonstrated principles of adaptive dispersion through which the compositions of vowel inventories can be predicted on the basis of maximizing perceptual distinctiveness among the vowels within a language. Here, we address whether introduction of vowel‐inherent spectral change is consistent with principles of optimizing perceptual distinctiveness between vowels. We find that vowel‐inherent formant trajectories generally serve to further disperse vowel sounds across time. Trajectories of formants for vowel sounds that are relatively close in static measures (formant center frequencies: beginning, center, end) tend to be relatively distinct as measured by angles in F1, F2, F3 coordinates. In a complementary fashion, vowels that share similar trajectories have relatively distinct static characteristics. This perceptual efficacy of vowel‐inherent spectral change maintains across multiple place‐of‐articulation contexts. Across the vowel space and across consonantal contexts, vowel‐inherent spectral change serves to increase adaptive dispersion and enhance perceptual distinctiveness.

## Verheyen2008learning

**Learning categories at different levels of abstraction**  
Verheyen, Ameel, Rogers, Storms et al. (2008). Conference abstract: Proceedings of the 30th Annual Conference of the Cognitive Science Society  

Abstract:
Although exemplar models of category learning have been successfully applied to a wide range of classification problems, such models have only rarely been tested on their ability to deal with vertical category learning, that is, cases where the same stimuli may be classified at multiple levels of abstraction. We report an experiment in which participants learned to classify artificial stimuli at both levels of a nested hierarchy and displayed more accurate classification of these items at the lower level of the hierarchy than at the more general level. Some authors have suggested that exemplar models would have great difficulty accounting for this phenomenon, but we show that the ALCOVE exemplar model effectively captures the behavioral pattern arising in the experiment. Despite suggestions to the contrary, superior performance at the lower level of a nested hierarchy does not necessarily invalidate the class of exemplar models.

## Stilp2008rapid

**Rapid efficient encoding of correlated complex acoustic properties.**  
Stilp, Rogers, Jacobs, Kluender (2008). Conference abstract: The Journal of the Acoustical Society of America 124 (4_Supplement), 2493-2493  

Abstract:
Early sensory processing is long thought to extract and exploit redundancy and regularity in the input, but perceptual evidence supporting this hypothesis has been limited. Experiments are reported demonstrating efficient encoding of multiple acoustic attributes resulting in the reduction of perceptual dimensionality. Stimuli varied across two complex independent dimensions: attack/decay (AD) and spectral shape (SS). A subset of 24 stimuli captured a near‐perfect correlation between these dimensions (r2= 0.95). Participants passively listened to 25 presentations of these correlated stimuli over 7.5 min before discriminating sound pairs in AXB trials without feedback. For trials where both SS and AD varied, listeners successfully discriminated sounds consistent with the correlation of SS and AD during exposure, but they were at chance discriminating pairs varying orthogonal to the correlation presented in exposure. After exposure, participants were also significantly poorer at detecting differences among stimuli varying in only SS or AD. Thus, passive listening to stimuli with correlated attributes resulted in the collapse of two physically and perceptually distinct stimulus dimensions onto a single dimension that efficiently encoded exposure covariance. Data are consistent with Hebbian models of cortical adaptation but contradict models derived from anti‐Hebbian and competitive‐learning principles. 

## Patterson2007where

**Where do you know what you know? The representation of semantic knowledge in the human brain**  
Patterson, Nestor, Rogers (2007). Journal article: Nature Reviews Neuroscience  
Link: https://doi.org/10.1038/nrn2277  

Abstract:
This Review focuses on one specific issue. Essentially all
current theoretical positions about semantic memory
share the view that much of the content of our semantic
memory relates to perception and action, and is represented in brain regions that overlap with, or possibly
even correspond to, the regions that are responsible for
perceiving and acting4–6. This view about the neural
representation of how objects look, sound, move and
so on therefore entails commitment to the idea that
conceptual knowledge is a widely distributed neural
network. Our knowledge of the scallop, for example,
includes attributes such as its visual features, which will
be represented in or near the brain regions that analyse
visual form and colour; its manner of moving on the
seabed, represented in or near the brain regions that
respond to the perception of this kind of movement;
its texture and taste, involving tactile and gustatory
regions; the actions its edibility affords, such as cutting
with a knife and fork or chewing, supported by frontal
and parietal areas; its name or other descriptions that
we could apply to it, represented in perisylvian language
regions; and so on. The debate centres on the following
question: are these distributed brain regions, along with
the connections between them, the entire neural basis
of semantic memory?
Many theories, forming a class that we refer to as the
distributed-only view (FIG.1a) offer a positive answer to
this question. An alternative position, for which we
argue here, is that the sensory‑, motor- and languagespecific aspects of conceptual knowledge are necessary
but not sufficient: this is the distributed-plus-hub view. The principal reason for this claim is that a
central function of semantic memory is to generalize
across concepts that have similar semantic significance but not necessarily similar specific attributes.
Scallops and prawns have different shapes, colours,
shell structures, forms of movement, tastes, names,
verbal descriptions and so on, but semantically speaking, to seafood-eating humans they enter into similar
scenarios and have substantial conceptual overlap.
If semantic memory consisted only of the modalityspecific content of objects (and the links between
them), it is doubtful that we could ever achieve the
higher-order generalizations on which so much of our
semantic processing relies.

## Rogers2006looking

**Looking to see: A simple model of active vision for object recognition**  
Rogers (2006). Conference abstract: Brain and Cognition 60 (3), 328  

Abstract:
To derive meaning from a visually complex scene, the observer must be able to direct her gaze to relevant objects of interest, identify the objects and establish their spatial relationships to one another, and integrate this information across successive fixations to form a coherent representation of the scene as a whole. Questions about how components of scenes are selected for attention, or how successive fixations can give rise to a coherent percept, have been fundamental to theories of visual scene perception since Helmholtz’s time. The same questions are seldom raised in the context of single-object recognition; yet object recognition also requires the observer to identify the important components of an object, establish their spatial relationships to one another, and integrate this information into a coherent object percept. I will describe a theory of visual perception in which direction of gaze critically supports the ability to bind object parts together into a recognisable whole, and separate objects together into a scene Gestalt. The theory is illustrated with reference to a simple recurrent network model which simultaneously learns to (a) direct its gaze to informative regions of a visual scene and (b) integrate inputs over successive fixations to recognise objects in the scene. The model offers a novel explanation of key phenomena in visual recognition, including generalisation across spatial location, recognition of configural stimuli such as faces, the ability to establish object-based frames of reference, sensitivity of gaze-direction to task context, and visual feature binding.

## Rogers2006anterior

**Anterior temporal cortex and semantic memory: Reconciling findings from neuropsychology and functional imaging**  
Rogers, Hocking, Noppeney, Mechelli et al. (2006). Journal article: Cognitive, Affective, \& Behavioral Neuroscience  
Link: https://doi.org/10.3758/cabn.6.3.201  

Abstract:
Studies of semantic impairment arising from brain disease suggest that the anterior temporal lobes are critical for semantic abilities in humans; yet activation of these regions is rarely reported in functional imaging studies of healthy controls performing semantic tasks. Here, we combined neuropsychological and PE T functional imaging data to show that when healthy subjects identify concepts at a specific level, the regions activated correspond to the site of maximal atrophy in patients with relatively pure semantic impairment. The stimuli were color photographs of common animals or vehicles, and the task was category verification at specific (e.g., robin), intermediate (e.g., bird), or general (e.g., animal) levels. Specific, relative to general, categorization activated the antero-lateral temporal cortices bilaterally, despite matching of these experimental conditions for difficulty. Critically, in patients with atrophy in precisely these areas, the most pronounced deficit was in the retrieval of specific semantic information.


## Rogers2004semantic

**Semantic cognition: A parallel distributed processing approach**  
Rogers, McClelland (2004). Book: MIT Press  
Link: https://mitpress.mit.edu/9780262681575/semantic-cognition/  

Abstract:
We develop a unified theoretical account of how people acquire, represent, and use conceptual knowledge. Drawing on evidence from cognitive psychology, developmental psychology, and cognitive neuroscience, we propose that semantic knowledge emerges through a gradual learning process in which distributed neural representations come to capture the statistical structure of experience. Using computational simulations, we demonstrate how a common set of learning and representational principles can explain a wide range of phenomena, including the development of conceptual knowledge in childhood, the emergence of hierarchical category structure, the organization of semantic knowledge in adults, inductive generalization, and patterns of semantic impairment following brain damage. The central argument is that many phenomena traditionally attributed to distinct cognitive mechanisms or explicitly represented conceptual structures can instead be understood as emergent consequences of learning in a distributed, interactive neural system. We thus suggest an integrative framework for understanding semantic cognition that bridges behavioral, developmental, computational, and neuroscientific perspectives.

## McClelland2003parallel

**The parallel distributed processing approach to semantic cognition**  
McClelland, Rogers (2003). Journal article: Nature Reviews Neuroscience  
Link: https://doi.org/10.1038/nrn1076  

Abstract:
How do we know what properties something has, and which of its properties should be generalized to other objects? How is the knowledge underlying these abilities acquired, and how is it affected by brain disorders? Our approach to these issues is based on the idea that cognitive processes arise from the interactions of neurons through synaptic connections. The knowledge in such interactive and distributed processing systems is stored in the strengths of the connections and is acquired gradually through experience. Degradation of semantic knowledge occurs through degradation of the patterns of neural activity that probe the knowledge stored in the connections. Simulation models based on these ideas capture semantic cognitive processes and their development and disintegration, encompassing domain-specific patterns of generalization in young children, and the restructuring of conceptual knowledge as a function of experience.

## Rogers2002connectionist

**Connectionist perspectives on category-specific deficits**  
Rogers, Plaut (2002). Chapter: Category-specificity in brain and mind  

Abstract:
Theories of semantic memory tend between two poles. At one extreme is a view often associated with the connectionist enterprise: that the semantic system is a unitary, homogeneous mass, without functional or neuroanatomic specialisation, that capitalises on statistical regularities in the environment in learning about and processing semantic information. On this account, double dissociations of semantic memory are explained in terms of the processing mechanisms characteristic of neural networks, the statistical structure of the environment, and various psycholinguistic factors such as familiarity, frequency, and visual complexity. At the other extreme is a view positing that semantic memory is parcelled functionally and neuroanatomically into a set of discrete processing modules, each tied to a particular modality and/or semantic domain. Under this hypothesis, double dissociations of semantic memory arise from damage to one or another of these modules, or the connections between them.

