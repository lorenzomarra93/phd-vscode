

<!-- ===== page 1 ===== -->

HAL Id: tel-05307879
https://theses.hal.science/tel-05307879v1
Submitted on 10 Oct 2025
HAL is a multi-disciplinary open access archive
for the deposit and dissemination of scientific re-
search documents, whether they are published or not.
The documents may come from teaching and research
institutions in France or abroad, or from public or pri-
vate research centers.
L’archive ouverte pluridisciplinaire HAL, est des-
tinée au dépôt et à la diffusion de documents scien-
tifiques de niveau recherche, publiés ou non, émanant
des établissements d’enseignement et de recherche
français ou étrangers, des laboratoires publics ou
privés.
HAL Authorization
Creative Deep Learning on Real Time Embedded
Architectures
Ninon Devis
To cite this version:
Ninon Devis. Creative Deep Learning on Real Time Embedded Architectures. Artificial Intelligence [cs.AI].
Sorbonne Université, 2025. English. ⟨NNT : 2025SORUS209⟩. ⟨tel-05307879⟩


<!-- ===== page 2 ===== -->

Thèse de Doctorat de Sorbonne Université
Spécialité Informatique
ED130 - Ecole doctorale Informatique, Télécommunications et Electronique (Paris)
Sciences et Technologie de la Musique et du Son (UMR 9912)
Institut de Recherche et de Coordination Acoustique Musique
Equipe Analyses Synthèses.
Creative Deep Learning
on Real Time Embedded Architectures
ninon devis salvy
Directed by Charlotte Truchet
Supervised by Carlos Agon
Composition of the doctoral committee
Cheng −Zhi Anna Huang,
Associate Professor (MIT)
Reviewer
Philippe Codognet,
Professor (Sorbonne University)
Reviewer
Laure Gonnord,
Professor (Grenoble INP)
President
Joanna Demers,
Professor (USC Thornton School of Music)
Examiner
Anne Alombert,
Lecturer (Paris 8)
Examiner
Pierre Saint −Germier,
Research Scientist (CNRS)
Examiner
2025


<!-- ===== page 3 ===== -->

Ninon Devis: Creative deep learning on real time embedded architectures.
ninon.devis@ircam.fr - https://ninon-io.github.io/
Version: October 9, 2025


<!-- ===== page 4 ===== -->

To those who, like music,
grace time with beauty
and rise again after silence.


<!-- ===== page 5 ===== -->



<!-- ===== page 6 ===== -->

Acknowledgments
There are abysses one can slip into during a doctorate without steady guidance. My ﬁrst
thanks go to Charlotte Truchet and Carlos Agon, who caught me at the edge and lit a path
of research away from those precipices. Your direction - rigorous, supportive, healthy, and
authentic - restored my trust in public research.
My heartfelt thanks to Guillaume Doras, Frédéric Bevilacqua, and Alice Cohen-Hadria for
your time, generous advice, and careful readings. You gave more than you had to, and I
do not take it lightly.
This thesis would not carry the same philosophical depth without the incisive counsel of
Pierre Saint-Germier and Adrien Zerrad. Thank you also for your thoughtful reviews.
I’m grateful to a jury whose range of expertise made my defense a real conversation: Laure
Gonnord (president); Anna Huang and Philippe Codognet for their scientiﬁc insight; Anne
Alombert and Pierre Saint-Germier for philosophical guidance; and Joanna Demers for the
perspective of musicology.
My thanks as well to Douglas Eck and Matthieu Cord for their guidance during the mid-
way jury.
IRCAM, Sorbonne Université, and SCAI were the anchors of this work, hosting me through-
out these years. I also thank the Google Magenta team, especially Jesse Engel for mentor-
ship; Tatsuya’s laboratory at the University of Tokyo for the invitation, and the JSPS for
the fellowship that made that year in Japan possible.
This project became tangible thanks to people who trusted the idea and helped carry it
through.
They invested their time and energy to help turn the Neurorack into reality
and reminded me what collaboration can do. Thank you Martin Vert, Valentin Lageard,
Corentin Vercoustre, and Enzo Leclercq.
I’m also grateful to IRCAM colleagues who
showed up when it mattered: David Genova, Mathilde Abrassard, and Constance Douwes.
Research thrives on human exchange.
I learned as much from conversations - formal
and informal - as from any text. Thank you to all the thinkers and creatives who shared
their time, with special thanks to Erik Eviston, Joshua Finberg, Fanny Fontaine, Eric Oake,
M’hamed Ouzahra, and Jules Zimmerman.
The last stretch of this PhD ran alongside an almost full-time role at Native Instruments.
It was hard, logistically and emotionally, and I would not have ﬁnished without an ex-
ceptional team. My sincere gratitude to my manager, Andy Saroff, for steadfast support
through self-doubt, for guidance and room to grow. Thank you Caroline Lacoste for reg-
ular support and check-ins. To colleagues whose understanding, support, and patience
helped me regain courage, conﬁdence, and momentum: Freddy Blang, Fred Bruford, Jo-
hannes Imort, Hannah Lockwood, Eric Müller, and Shahan Nercessian.
Some thanks resist categories: the whole Squarp Instruments team for openness and help;
Cyril Colom for a precise eye on modular synthesis; Michele Pierret for rigorous advice on
dissertation method; Anne Georget and Bruno Dupuy for counsel I should have followed
more closely.


<!-- ===== page 7 ===== -->

To my friends who stayed through the hardest stretch - and who stuck around even when I
could talk about nothing else than music - Apolline, Chloé, Diana, Lucien, Raphaël, Robin,
Simon, Thomas, Victor, and the whole Bagnolet team: you gave me air when I forgot to
breathe. I love you.
To my therapist, thank you for being a guiding light on this path, helping me navigate
when I could not see the way forward.
To the ﬂuffy, soft, purring creature who kept watch and held the fort through so many
sleepless nights, Kahsha, thank you for the quiet strength.
Finally - as no words could ever be enough - this work, a love letter to music, is dedicated
to my mother.
Today I close not only an academic chapter but also a brutal period of life - one that
dragged me into darkness and, nonetheless, taught me how to walk back out of noise.


<!-- ===== page 8 ===== -->

Abstract
Recent breakthroughs in deep learning have created a wealth of opportunities for real-
time audio applications, particularly in the domain of musical performance and composi-
tion. The central objective of this research is to introduce a new form of musical instrument
that harnesses the ﬂexibility and power of deep learning for sound generation, ultimately
seeking to illuminate how advanced technology can become a truly creative tool. Rather
than merely enhancing established practices, the intention is to support and extend the
artistic process itself, offering a ﬂexible medium through which musicians can explore and
reﬁne their creative impulses.
To ground this endeavor, the project begins by examining the concept of creativity and
the structures that enable it. Drawing on established perspectives in philosophy and the
arts, it demonstrates how deeply musical practice is intertwined with instrument design
and the real-time interplay of performer, tool, and audience. The hypothesis asserts that
the creative potential of any musical system hinges on the quality and immediacy of con-
trol available to the artist: a point underscored by the need for complex and latency-free
sound generation and modiﬁcation.
Building on these principles, this work proposes a novel model for timbre manipula-
tion through perceptual features in real-time deep-audio synthesis, integrating ideas from
Fader Networks and the RAVE architecture. By disentangling continuous, time-varying at-
tributes from the latent representation of audio, our approach provides independent priors,
which enable separate operations such as timbre transfer and attribute transfer, opening up
new avenues for creative exploration and resulting in a wider expressive range. Musicians
can condition the generation process on descriptors of their choosing, thereby customizing
a vast palette of sounds at the moment of performance.
A concrete outcome of this research is the development of the Neurorack, a pioneering
stand-alone Eurorack synthesizer whose audio engine is powered by deep learning. Unlike
purely theoretical constructs, the Neurorack is a tangible proof of concept that demonstrates
how complex neural processing can be successfully integrated into hardware for live use.
Its intuitive interface, real-time responsiveness, and seamless integration with existing stu-
dio or stage setups offer performers a novel instrument that expands the expressive bound-
aries of electronic music. Notably, this design addresses previously challenging aspects of
performance, by streamlining control and feedback loops.
Lastly, the dissertation reﬂects on broader philosophical questions surrounding the role
of artiﬁcial intelligence (AI) in creative domains. It explores how the integration of genera-
tive algorithms reshapes traditional notions of authorship and ownership, suggesting that
the composer may increasingly act as a curator of machine-derived possibilities. These
developments, while rich with promise, raise fundamental ethical and cultural concerns:
if automated processes become too dominant, they risk diluting the distinctiveness of indi-
vidual expression and standardizing creative output. In this light, the research advocates
frameworks that preserve the ’friction’ necessary for genuine creativity, encouraging artists
to engage critically and intentionally with technology. By designing AI tools to propose
rather than dictate musical ideas, we retain space for the depth, nuance, and personal sig-
nature that characterize compelling art. Ultimately, this dissertation argues that nurturing
such intentionality - and situating technology in conversation with human values - can
ensure that deep learning systems serve not as substitutes for musical invention but as
catalysts that invigorate the unfolding landscape of creative practice.


<!-- ===== page 9 ===== -->

Résumé
Les avancées récentes en deep learning ont ouvert une multitude de possibilités pour
les applications audio en temps réel, notamment dans les domaines de la performance
musicale et de la composition.
L’objectif principal de cette recherche est de concevoir
une nouvelle forme d’instrument de musique exploitant la ﬂexibilité et la puissance du
deep learning pour la génération sonore, tout en montrant comment une technologie de
pointe peut devenir un véritable outil créatif.
Plutôt que de simplement améliorer les
pratiques établies, il s’agit ici de soutenir et d’élargir le processus artistique, en proposant
un médium ﬂexible permettant aux musiciens d’explorer et d’afﬁner leurs élans créatifs.
En s’appuyant sur des perspectives philosophiques qui analysent la notion de créativité
et les structures qui la sous-tendent, cette recherche met en lumière l’étroite relation entre
la pratique musicale, la conception de l’instrument et l’interaction en temps réel entre
l’interprète, l’outil et l’auditoire.
L’hypothèse centrale soutient que le potentiel créatif
de tout système musical repose sur la qualité et l’immédiateté du contrôle à disposition
de l’artiste, soulignant ainsi l’importance cruciale de la génération et de la modiﬁcation
sonores complexes et sans latence.
D’une part, cette thèse propose un modèle novateur de manipulation du timbre basé sur
des caractéristiques audio perceptives, dans le cadre d’une synthèse audio en temps réel
utilisant le deep learning. En dissociant les attributs continus et temporels de la représen-
tation latente du signal, cette approche fournit des « priors » indépendants, permettant
des opérations distinctes telles que le transfert de timbre ou d’attributs. Ces avancées
ouvrent de nouvelles perspectives de création et élargissent la palette expressive, en per-
mettant aux musiciens de personnaliser instantanément un vaste éventail de sons à partir
de descripteurs de leur choix.
D’autre part, l’aboutissement concret de cette recherche se cristallise autours du Neuro-
rack, le premier synthétiseur format Eurorack autonome dont la synthèse audio repose sur
le deep learning. Le Neurorack est un prototype tangible qui illustre l’intégration réussie
de réseaux neuronaux complexes dans un dispositif matériel conçu pour la scène. Doté
d’une interface intuitive, d’une réactivité en temps réel et d’une intégration ﬂuide dans
les conﬁgurations de studio ou de concert, il offre aux interprètes un instrument inédit
repoussant les limites expressives de la musique électronique.
Enﬁn, cette thèse aborde des questions philosophiques plus larges concernant le rôle de
l’intelligence artiﬁcielle (IA) dans les domaines créatifs. Elle examine comment l’intégration
d’algorithmes génératifs reconﬁgure les notions traditionnelles d’auteur et de propriété, en
suggérant que le compositeur assume de plus en plus un rôle de curateur face aux propo-
sitions générées par la machine. Bien que riches de promesses, ces avancées soulèvent des
préoccupations éthiques et culturelles majeures : si les processus automatisés s’imposent
outre mesure, ils risquent de diluer la singularité de l’expression personnelle ainsi que
l’altérite en uniformisant la production artistique.
Dans cette optique, cette recherche
plaide pour des cadres permettant de préserver la « friction » indispensable à une créa-
tivité authentique, en incitant les artistes à interagir de manière critique et réﬂéchie avec
ces technologies émergentes. En concevant des outils d’IA destinés à suggérer plutôt qu’à
dicter des idées musicales, on conserve l’espace nécessaire à la profondeur, à la nuance et
à la signature individuelle qui caractérisent l’art. En conclusion, cette thèse défend l’idée
que cultiver une telle subjectivité, tout en intégrant la technologie dans un dialogue avec
les valeurs humaines, permet aux systèmes de deep learning de devenir des catalyseurs
de l’évolution de la pratique musicale, plutôt que de se substituer à l’intention artistique.


<!-- ===== page 10 ===== -->

C O N T E N T S
List of Figures
i
List of Tables
iv
Acronyms
vi
Dissertation
1
1 introduction
3
1.1
Setting the Stage . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
5
1.1.1
The Singular Tone of Artistic Creativity . . . . . . . . . . . . . . . . . .
5
1.1.2
Music as the Highest Philosophy . . . . . . . . . . . . . . . . . . . . . .
7
1.1.3
Electronic Revolution: From Synthesizers to AI
. . . . . . . . . . . . .
9
1.2
Tuning the Research: Motivations, Objectives & Scope
. . . . . . . . . . . . .
11
1.2.1
The Central Problem . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
11
1.2.2
Research Questions & Objectives . . . . . . . . . . . . . . . . . . . . . .
12
1.2.3
Boundaries of This Study . . . . . . . . . . . . . . . . . . . . . . . . . .
13
1.3
Thesis Orchestration
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
14
1.3.1
Key Contributions to the Fields . . . . . . . . . . . . . . . . . . . . . . .
14
1.3.2
Methodological Approach . . . . . . . . . . . . . . . . . . . . . . . . . .
15
1.3.3
Overview of the Thesis
. . . . . . . . . . . . . . . . . . . . . . . . . . .
16
2 from creativity to instrumentality
19
2.1
Musical Creativity: From Electronic Pioneers to the Digital Age . . . . . . . .
20
2.1.1
Emergence of Electronic Music and Avant-Garde
. . . . . . . . . . . .
20
2.1.2
Depths of Resonance in Techno . . . . . . . . . . . . . . . . . . . . . . .
22
2.1.3
The Digital Age . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
26
2.2
Shaping Musical Creativity
. . . . . . . . . . . . . . . . . . . . . . . . . . . . .
29
2.2.1
What is it ?
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
30
2.2.2
The Creative Process . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
33
2.2.3
Adaptation for Electronic Music Composition . . . . . . . . . . . . . .
37
2.3
Essence of Musical Instruments . . . . . . . . . . . . . . . . . . . . . . . . . . .
43
2.3.1
Instrumental Edge: Distinguishing Tools from Instruments
. . . . . .
43
2.3.2
Notion of Medium . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
45
2.3.3
Duality of Time in Music
. . . . . . . . . . . . . . . . . . . . . . . . . .
47
2.4
Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
50
2.4.1
Scope of the Research
. . . . . . . . . . . . . . . . . . . . . . . . . . . .
50
2.4.2
Key Findings
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
51
2.4.3
From Theory to Practice . . . . . . . . . . . . . . . . . . . . . . . . . . .
51
3 state of the art
53
3.1
Audio Synthesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
3.1.1
Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
53
3.1.2
Fundamentals of Audio Synthesis . . . . . . . . . . . . . . . . . . . . .
57
3.1.3
Limitations
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
60


<!-- ===== page 11 ===== -->

contents
3.2
Neural Audio Synthesis
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
61
3.2.1
Machine Learning
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
61
3.2.2
Optimization in Machine Learning . . . . . . . . . . . . . . . . . . . . .
64
3.2.3
Neural Networks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
69
3.2.4
Deep Neural Networks
. . . . . . . . . . . . . . . . . . . . . . . . . . .
71
3.2.5
Deep Generative Models . . . . . . . . . . . . . . . . . . . . . . . . . . .
76
3.3
Challenges of Neural Audio Synthesis . . . . . . . . . . . . . . . . . . . . . . .
83
3.3.1
General Overview
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
83
3.3.2
Real-time models . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
86
3.3.3
Quest for Control . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
90
4 expanding control
97
4.1
Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
97
4.1.1
Context and Challenges . . . . . . . . . . . . . . . . . . . . . . . . . . .
97
4.1.2
Limitations of Existing Methods . . . . . . . . . . . . . . . . . . . . . .
98
4.1.3
Motivation and Contributions
. . . . . . . . . . . . . . . . . . . . . . .
99
4.2
Methodology
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 100
4.2.1
Overview of the Proposed Approach
. . . . . . . . . . . . . . . . . . . 100
4.2.2
Audio Descriptors Selection . . . . . . . . . . . . . . . . . . . . . . . . . 101
4.2.3
Model Architecture and Training Procedure . . . . . . . . . . . . . . . 102
4.2.4
Advantages and Novel Creative Interactions . . . . . . . . . . . . . . . 105
4.3
Experiments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
4.3.1
Datasets . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 106
4.3.2
Implementation Details
. . . . . . . . . . . . . . . . . . . . . . . . . . . 107
4.3.3
Baselines and Comparison Models . . . . . . . . . . . . . . . . . . . . . 107
4.3.4
Evaluation Metrics . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 107
4.3.5
Experimental Procedures
. . . . . . . . . . . . . . . . . . . . . . . . . . 109
4.4
Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 109
4.4.1
Reconstruction Quality and Control Evaluation . . . . . . . . . . . . . 110
4.4.2
Multiple Control Attributes Analysis
. . . . . . . . . . . . . . . . . . . 111
4.4.3
Cross-Dataset Generalization . . . . . . . . . . . . . . . . . . . . . . . . 112
4.4.4
Audio Results & Creative Applications . . . . . . . . . . . . . . . . . . 113
4.5
Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 116
4.5.1
Summary and Contributions . . . . . . . . . . . . . . . . . . . . . . . . 116
4.5.2
Limitations and Future Work . . . . . . . . . . . . . . . . . . . . . . . . 117
4.5.3
Ethical Considerations . . . . . . . . . . . . . . . . . . . . . . . . . . . . 117
4.5.4
Final Remarks . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 118
5 neurorack
119
5.1
Modular Synthesizers
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 120
5.1.1
Overview and Context . . . . . . . . . . . . . . . . . . . . . . . . . . . . 120
5.1.2
Technical Presentation . . . . . . . . . . . . . . . . . . . . . . . . . . . . 122
5.2
Development of the Neurorack . . . . . . . . . . . . . . . . . . . . . . . . . . . 123
5.2.1
General Overview
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 124
5.2.2
What Do We Want to Hear ?
. . . . . . . . . . . . . . . . . . . . . . . . 125
5.2.3
Deep Sound Synthesis . . . . . . . . . . . . . . . . . . . . . . . . . . . . 126
5.2.4
Hardware Design and Interaction
. . . . . . . . . . . . . . . . . . . . . 135
5.2.5
Software Architecture and Implementation . . . . . . . . . . . . . . . . 138
5.3
Community Reception and Feedbacks . . . . . . . . . . . . . . . . . . . . . . . 139
5.3.1
Industry Showcases Opportunities . . . . . . . . . . . . . . . . . . . . . 140
5.3.2
Feedbacks & Limitations . . . . . . . . . . . . . . . . . . . . . . . . . . . 140


<!-- ===== page 12 ===== -->

contents
5.3.3
Improvements in the Second Prototype . . . . . . . . . . . . . . . . . . 142
5.3.4
Awards and Media Recognition
. . . . . . . . . . . . . . . . . . . . . . 143
5.4
Conclusion and Future Work . . . . . . . . . . . . . . . . . . . . . . . . . . . . 144
5.4.1
Reﬂecting on Achievements . . . . . . . . . . . . . . . . . . . . . . . . . 144
5.4.2
Proposed Solutions and Technological Directions . . . . . . . . . . . . 145
5.4.3
Broader Implications and Long-Term Vision . . . . . . . . . . . . . . . 146
6 artificial creativity
147
6.1
Understanding Creativity in the Age of AI . . . . . . . . . . . . . . . . . . . . 148
6.1.1
Historical Perspectives . . . . . . . . . . . . . . . . . . . . . . . . . . . . 149
6.1.2
Contemporary Theories . . . . . . . . . . . . . . . . . . . . . . . . . . . 154
6.1.3
Essence of Transformational Creativity . . . . . . . . . . . . . . . . . . 164
6.2
The Impact on the Creative Process
. . . . . . . . . . . . . . . . . . . . . . . . 175
6.2.1
Philosophical and Societal Roles of Creativity . . . . . . . . . . . . . . 176
6.2.2
Mapping AI and Human Roles . . . . . . . . . . . . . . . . . . . . . . . 181
6.2.3
Navigating Creative Agency in Electronic Music . . . . . . . . . . . . . 184
6.3
From Artiﬁcial Creativity to Meta-Creativity . . . . . . . . . . . . . . . . . . . 190
6.3.1
Over-Automation and the Threat to Creative Integrity
. . . . . . . . . 191
6.3.2
Blurring Boundaries Between Creator and Creation . . . . . . . . . . . 196
6.3.3
Fragments of Tomorrow . . . . . . . . . . . . . . . . . . . . . . . . . . . 199
7 conclusion
215
7.1
Revisiting the Research . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 215
7.1.1
Addressing the Central Research Questions
. . . . . . . . . . . . . . . 215
7.1.2
Contributions to the Fields
. . . . . . . . . . . . . . . . . . . . . . . . . 217
7.1.3
Limitations and Future Directions . . . . . . . . . . . . . . . . . . . . . 219
7.2
Concluding Reﬂections on AI, Creativity, and Musical Expression . . . . . . . 220
7.2.1
Preserving Human Intentionality . . . . . . . . . . . . . . . . . . . . . . 220
7.2.2
Subversion, Resistance, and Alternative Modes of Creativity . . . . . . 221
7.2.3
Ethical and Pedagogical Implications . . . . . . . . . . . . . . . . . . . 222
7.3
Toward a New Understanding of Creativity and Instrumentality
. . . . . . . 223
7.3.1
Gestalt, Form, and Music . . . . . . . . . . . . . . . . . . . . . . . . . . 224
7.3.2
Time as the Vehicle of Unfolding Form . . . . . . . . . . . . . . . . . . 224
7.3.3
On the Future of Artistic Expression . . . . . . . . . . . . . . . . . . . . 225
Bibliography
227
Appendixes
247
a extended experiments on f-rave
249
a.1
Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 249
a.2
Experimental Setup . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 249
a.3
Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 249
a.4
Analysis
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 250
a.5
Conclusion . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 250
b interviews
251
b.1
Contextualisation of the Process
. . . . . . . . . . . . . . . . . . . . . . . . . . 251
b.2
Questions for Electronic Music Artists . . . . . . . . . . . . . . . . . . . . . . . 251
b.2.1
A. Understanding Creativity in Electronic Music
. . . . . . . . . . . . 252
b.2.2
B. AI as a Tool or a Collaborator?
. . . . . . . . . . . . . . . . . . . . . 252
b.2.3
C. Expressivity and Performance Challenges . . . . . . . . . . . . . . . 252
b.2.4
D. The Future of Electronic Music with AI . . . . . . . . . . . . . . . . 252
b.3
Questions for Philosophers
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 253


<!-- ===== page 13 ===== -->

contents
b.3.1
A. Deﬁning Creativity and Artistic Agency . . . . . . . . . . . . . . . . 253
b.3.2
B. AI, Authorship, and Instrumentality . . . . . . . . . . . . . . . . . . 253
b.3.3
C. Philosophical Tensions in Human-Machine Collaboration . . . . . . 253
b.3.4
D. The Ontology of AI-Generated Music . . . . . . . . . . . . . . . . . 253
b.4
Questions for Psychotherapists . . . . . . . . . . . . . . . . . . . . . . . . . . . 254
b.4.1
A. Psychological Dimensions of Creativity . . . . . . . . . . . . . . . . 254
b.4.2
B. AI and Emotional Connection in Music
. . . . . . . . . . . . . . . . 254
b.4.3
C. Impact of AI on Creative Identity . . . . . . . . . . . . . . . . . . . . 254
b.4.4
D. AI, Cognitive Load, and Human Adaptation . . . . . . . . . . . . . 254
c compression study
257
c.1
Introduction . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 257
c.1.1
Limitations
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 257
c.1.2
Existing solutions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 257
c.2
Embedding deep generative models . . . . . . . . . . . . . . . . . . . . . . . . 257
c.3
Symbolic Music Generation and Model Compression . . . . . . . . . . . . . . 258
c.3.1
Music Representations . . . . . . . . . . . . . . . . . . . . . . . . . . . . 258
c.3.2
MusicVAE . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 258
c.3.3
Challenges in Music Generation . . . . . . . . . . . . . . . . . . . . . . 259
c.4
Model Compression
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 259
c.4.1
Pruning and Compression Techniques . . . . . . . . . . . . . . . . . . . 259
c.4.2
Lottery Ticket Hypothesis . . . . . . . . . . . . . . . . . . . . . . . . . . 259
c.4.3
Limitations and Open Problems . . . . . . . . . . . . . . . . . . . . . . 260
c.5
Proposed Generative Model . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 261
c.5.1
Model Architecture . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 261
c.5.2
Experiments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 262
c.5.3
Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 263
c.6
Compression Approach
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 264
c.6.1
Structured Lottery Pruning . . . . . . . . . . . . . . . . . . . . . . . . . 264
c.6.2
Pruning Criteria
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 265
c.6.3
Mutual Information-Based Pruning . . . . . . . . . . . . . . . . . . . . 265
c.6.4
Experiments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 265
c.7
Discussion and Conclusion
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . 267
c.7.1
Overview
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 267
c.7.2
Limitations and Future Work . . . . . . . . . . . . . . . . . . . . . . . . 268
d neurorack: first prototype
269
d.1
Bill of Materials . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 269
d.2
Hardware Design . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
d.3
PCB Layout
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 271
d.4
Module Integration in Modular Set-Up
. . . . . . . . . . . . . . . . . . . . . . 272
e neurorack: final prototype
273
e.1
Integration of the Neurorack and Jetson Nano . . . . . . . . . . . . . . . . . . 273
e.2
Front and Rear Faces of the Neurorack
. . . . . . . . . . . . . . . . . . . . . . 274
e.3
Side Faces of the Neurorack . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 275
e.4
Faceplate and PCB Design . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 276
e.5
Detailed Views of the Jetson Nano . . . . . . . . . . . . . . . . . . . . . . . . . 277
f
publications and conferences
279
f.1
Publications . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 279
f.2
Conferences & Seminars . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 279


<!-- ===== page 14 ===== -->

L I S T O F F I G U R E S
Figure 1
Traditional Model of the Creative Process from Wallas [280]. . . . . .
34
Figure 2
Amabile’s componential theory of creativity [9]. Broken lines in-
dicate the inﬂuence of particular factors on others; the thick green
arrows reﬂect the principal steps in the creative process. Only pri-
mary inﬂuences are represented. . . . . . . . . . . . . . . . . . . . . .
38
Figure 3
Our adaptation of Amabile’s componential theory of creativity [9].
Broken lines indicate the inﬂuence of particular factors on others;
the thick green arrows reﬂect the principal steps in the creative pro-
cess. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
41
Figure 4
Mitchell paradigm. . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
61
Figure 5
Machine learning approximation. . . . . . . . . . . . . . . . . . . . . .
61
Figure 6
Impact of different values of the learning rate on the convergence of
Gradient Descent (GD). . . . . . . . . . . . . . . . . . . . . . . . . . . .
65
Figure 7
Different order for function families and their resulting approxima-
tions. Dots represent data points, continuous lines are the approxi-
mations while the dotted lines symbolize the ground truths. . . . . .
66
Figure 8
Depending on their complexities, models can tend to underﬁt (left),
overﬁt (middle) or have an adequate capacity for the problem (right). 67
Figure 9
Separating the dataset in order to alleviate overﬁtting.
. . . . . . . .
68
Figure 10
Deﬁnition of a neuron (left) inside a feed-forward neural network
(right).
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
70
Figure 11
Computational graph for the forward and backward pass. . . . . . .
71
Figure 12
Computation of a convolutional layer (right) based on a kernel (left).
74
Figure 13
Unfolded representation of a simple Recurrent Neural Networks
(RNN), showing the propagation of the hidden state over successive
time steps. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
75
Figure 14
Auto-encoder architecture. x is encoded into a latent space z. The
decoder aims to reconstruct an estimation ˆx from z. . . . . . . . . . . .
79
Figure 15
Architecture of a Variational Autoencoder (VAE) with sampling in
the latent space. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
81
Figure 16
Illustration of the dynamic interplay between the generator (G) and
discriminator (D) in a GAN framework. . . . . . . . . . . . . . . . . .
82
Figure 17
Autoencoder architecture. Red components are part of the neural
network architecture, green components are the latent representa-
tion, and yellow components are non-trainable synthesizers and ef-
fects. Components with dashed borders are not used in all of the
experiments. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
88
Figure 18
Overall architecture of the RAVE approach [44]. Blocks in blue are
the only ones optimized, while blocks in gray are ﬁxed or frozen
operations. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
89
i


<!-- ===== page 15 ===== -->

ii
List of Figures
Figure 19
Main architecture of Fader Networks [195]. An (image, attribute)
pair (x, y) is given as input. The encoder maps x to the latent repre-
sentation z; the discriminator is trained to predict y given z whereas
the encoder is trained to make it impossible for the discriminator to
predict y given z only. The decoder should reconstruct x given (z, y).
At test time, the discriminator is discarded and the model can gen-
erate different versions of x when fed with different attribute values.
92
Figure 20
Overall workﬂow of our proposed method combining RAVE, Fader
Networks, and joint prior training. The original RAVE components
are depicted in blue, while the additional control components intro-
duced in our approach are highlighted in yellow.
. . . . . . . . . . . 103
Figure 21
Attribute transfer using Fader-RAVE: we extract attributes from a
violin sample and apply them to a darbuka sample resulting in the
target audio. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 114
Figure 22
Timbre transfer using F-RAVE: attributes are extracted from a vio-
lin sample and combined with a source sample, which is then pro-
cessed by a model trained on darbuka sounds. . . . . . . . . . . . . . 115
Figure 23
Simulation of timbre modulation from a traditional synthesizer, il-
lustrated using a sine-wave modulation signal. . . . . . . . . . . . . . 115
Figure 24
Overview of the design process for the Neurorack instrument. The
development is structured around three key considerations: (1) Model
Selection, (2) Compression, (3) Embedding. . . . . . . . . . . . . . . . . . 123
Figure 25
Overall architecture of the Neurorack. The diagram shows the inter-
action between the hardware (left) and software (right) components. 124
Figure 26
Global architecture of the Sinc-Neural Source Filter (NSF) model.
The different modules are described independently below, BP and
LP stand for Band-Pass and Low-Pass ﬁlters. . . . . . . . . . . . . . . 128
Figure 27
Spectrogram comparison of a reference impact (left) and the Sinc-
NSF output (right), both computed using a Short-time Fourier Trans-
form (STFT) with a Hann window of 2048 samples, a hop size of 512
samples, and an Fast Fourier Transform (FFT) size of 2048. The spec-
trograms are displayed in a logarithmic frequency scale (log-Hz)
with magnitudes converted to decibels (dB). The Sinc-NSF model
was conditioned exclusively on descriptors derived from the refer-
ence impact. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 133
Figure 28
Individual feature comparisons between original and generated au-
dio. Each plot highlights the normalized feature values for a speciﬁc
attribute across all frames. . . . . . . . . . . . . . . . . . . . . . . . . . 134
Figure 29
Individual feature comparisons between original (full blue line) and
generated audio (dashed red line). Each plot highlights the normal-
ized feature values for a speciﬁc attribute across all frames.
. . . . . 134
Figure 30
First prototype of the Neurorack, featuring the front interface (screen,
rotary encoder, push button) and I/O mini-jacks for Control Voltage
(CV), Gate, and audio signals. A 26-pin Rainbow IDC cable connects
this interface to the Jetson Nano board mounted behind the panel. . 135
Figure 31
Faceplate of the second prototype of the Neurorack.
. . . . . . . . . . 143


<!-- ===== page 16 ===== -->

List of Figures
iii
Figure 32
Modiﬁed version of Amabile’s model, adapted for Artiﬁcial Intelli-
gence (AI)-based composition. Steps coloured in blue indicate strong
possible AI actions and steps delineated in red represents the ones
where Embodied Subjectivity is strong or very strong. . . . . . . . . . . 188
Figure 33
Examples of common representations used to encode musical data. . 258
Figure 34
Difference between traditional ﬁne-tuning and the lottery ticket hy-
pothesis.
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 260
Figure 35
Real prunability of the masking approaches. . . . . . . . . . . . . . . . 260
Figure 36
Proposed CNN −GRU VAE model with convolutional feature ex-
traction followed by recurrent processing. . . . . . . . . . . . . . . . . 261
Figure 37
Effect of varying latent dimension z5 on generated music. . . . . . . 263
Figure 38
Comparison of masking and trimming. The left plot zooms in on low-
pruning ratios, while the right shows the impact of reinitialization
vs. rewinding. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 266
Figure 39
Comparison of pruning criteria under trimming. Left: low-pruning
accuracy. Right: high-pruning degradation. . . . . . . . . . . . . . . . 266
Figure 40
Effect of compression on reconstruction quality using ﬁnetuning,
masking, and trimming. . . . . . . . . . . . . . . . . . . . . . . . . . . 267
Figure 41
Latent space interpolation before (top) and after (bottom) compres-
sion. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 267
Figure 42
Hardware schematic showing the connections between the Jetson
Nano, Analog-to-Digital Converters (ADC), audio Digital Analog
Converter (DAC), and various control and output interfaces. The de-
sign incorporates a sustainable approach, reusing components from
broken devices.
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 270
Figure 43
PCB layout of the Impact Synth, showing the physical arrangement
of components and connections for real-time performance and mod-
ular compatibility. Key features include the Jetson Nano interface,
I2C ADC, audio DAC, and user interaction components. . . . . . . . . 271
Figure 44
Integration of the Neurorack in a Modular case and zoom on the
screen. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 272
Figure 45
Neurorack connected to the Jetson Nano via its interface cables. . . . 273
Figure 46
Front and rear faces of the Neurorack showing module layout and
controls. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 274
Figure 47
Rear face of the Neurorack highlighting the connections. . . . . . . . 275
Figure 48
Custom Faceplate and PCB Design. . . . . . . . . . . . . . . . . . . . . 276
Figure 49
Close-up of the Jetson Nano’s connections, including power, net-
work, and GPIO interfaces.
. . . . . . . . . . . . . . . . . . . . . . . . 277
Figure 50
Jetson Nano hardware used within the Neurorack system. . . . . . . 277
Figure 51
Close-up of the Jetson Nano’s connections, including power, net-
work, and GPIO interfaces.
. . . . . . . . . . . . . . . . . . . . . . . . 277


<!-- ===== page 17 ===== -->

L I S T O F TA B L E S
Table 1
Some usual activation functions.
. . . . . . . . . . . . . . . . . . . . .
70
Table 2
Comparison of models on mono-attribute (RMS) control on the NSynth
dataset. The best values for each metric are indicated by ∗. Arrows
indicate whether lower (↓) or higher (↑) values are better. . . . . . . . 110
Table 3
Comparison of models on multi-attribute control on the NSynth
dataset. The best values for each metric are indicated by ∗. Arrows
indicate whether lower (↓) or higher (↑) values are better. . . . . . . . 111
Table 4
Control effectiveness of models trained on single attributes (Mono-
Attribute Control), measured by the Spearman correlation coefﬁ-
cient between target and output attributes. The best values for each
attribute are indicated by ∗. Arrows indicate that higher (↑) values
are better. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 111
Table 5
Control effectiveness of models trained on multiple attributes (Multi-
Attribute Control), measured by the Spearman correlation coefﬁ-
cient between target and output attributes. The best values for each
case are indicated by ∗. Arrows indicate whether higher (↑) values
are better. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 112
Table 6
Reconstruction error (Rec.)
measured by mSTFT distance (lower
is better) and control effectiveness (Ctrl.) measured by correlation
(higher is better) on different datasets for multi-attribute control.
Best values for each metric and dataset are indicated by ∗. . . . . . . 112
Table 7
Reconstruction quality and control effectiveness of F-RAVE on the
Japanese voices dataset.
. . . . . . . . . . . . . . . . . . . . . . . . . . 113
Table 8
Reconstruction quality and control effectiveness of F-RAVE on the
violin dataset. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113
Table 9
Detailed mapping of Gate and CV inputs to their respective func-
tionalities.
. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 138
Table 10
Comparison of Embodied Subjectivity and AI’s Role Across Creative
Stages for Electronic Music Composition. . . . . . . . . . . . . . . . . 187
Table 11
Comparison of the reconstruction quality between Fader-DDSP and
F-RAVE for multi-attribute training on the NSynth dataset.
Best
values are indicated by ∗. . . . . . . . . . . . . . . . . . . . . . . . . . . 249
Table 12
Comparison of control effectiveness between Fader-DDSP and F-
RAVE when changing one or multiple descriptors (up to 4). Best
values are indicated by ∗. . . . . . . . . . . . . . . . . . . . . . . . . . . 250
Table 13
Comparison of reconstruction quality and control effectiveness for
mono-attribute training (RMS) among different models. Best values
are indicated by ∗. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 250
iv


<!-- ===== page 18 ===== -->

List of Tables
v
Table 14
Results of large scale evaluation across models and encoders, sep-
arated between (left) mean results across variants and (right) best
performing model. We split the evaluation between the full loss,
regularization loss, reconstruction loss and convergence epoch. . . . 263
Table 15
Results of the ablation study.
. . . . . . . . . . . . . . . . . . . . . . . 264
Table 16
Embedded platform speciﬁcations. . . . . . . . . . . . . . . . . . . . . 267
Table 17
Bill of Materials (BOM) for the construction of the Neurorack. . . . . . 269


<!-- ===== page 19 ===== -->

A C R O N Y M S
AAE
Adversarial Autoencoders
ADC
Analog-to-Digital Converters
AE
Autoencoders
AI
Artiﬁcial Intelligence
AM
Amplitude Modulation
ANN
Artiﬁcial Neural Networks
AR
Auto-regressive
BERT
Bidirectional Encoder Representations from Transformers
BCE
Binary Cross Entropy
BPM
Beats Per Minute
BVSR
Blind Variation and Selective Retention
CGAN Conditional Generative Adversarial Networks
CNN
Convolutional Neural Network
CPU
Central Processing Unit
CV
Control Voltage
CVAE Conditional Variational Autoencoders
DAC
Digital Analog Converter
DAW
Digital Audio Workstations
DFT
Discrete Fourier Transforms
DL
Deep Learning
DDSP Differentiable Digital Signal Processing
DDPMs Denoising Diffusion Probabilistic Models
DIY
Do It Yourself
DMN
Default Mode Network
DSP
Digital Signal Processing
vi


<!-- ===== page 20 ===== -->

acronyms
vii
ELBO
Evidence Lower Bound
FAD
Fréchet Audio Distance
FFT
Fast Fourier Transform
FM
Frequency Modulation
IAF
Inverse Autoregressive Flow
IRCAM Institut de Recherche et Coordination Acoustique/Musique
GAN
Generative Adversarial Networks
GD
Gradient Descent
GPIO
General Purpose Input/Output
GPT
Generative Pre-trained Transformer
GPU
Graphics Processing Unit
GRU
Gated Recurrent Unit
hp
horizontal pitch
JND
Just Noticeable Difference
KL
Kullback-Leibler
LFO
Low-Frequency Oscillator
LLM
Large Langage Model
LSTM Long-Short Term Memory
mA
milliamperes
MIDI
Musical Instrument Digital Interface
MIR
Music Information Retrieval
ML
Machine Learning
MLP
Multi-Layer Perceptron
MOS
Mean-Opinion Score
MSE
Mean Squared Error
MSGD Mini-Batch Gradient Descent
MU
Moog Unit
NF
Normalizing Flows
NLP
Natural Language Processing
NN
Neural Networks
NSF
Neural Source Filter


<!-- ===== page 21 ===== -->

viii
acronyms
PCB
Printed Circuit Board
PQMF Pseudo Quadrature Mirror Filter
RAM
Random-Access Memory
RAVE Realtime Audio Variational autoEncoder
ReLU
Rectiﬁed Linear Unit
RL
Reinforcement Learning
RMS
Root Mean Square
RNN
Recurrent Neural Networks
SGD
Stochastic Gradient Descent
STFT
Short-time Fourier Transform
SSL
Semi-supervised Learning
TPU
Tensor Processing Unit
TTS
Text-To-Speech
USB
Universal Serial Bus
VAE
Variational Autoencoder
VCA
Voltage-Controlled Ampliﬁer
VCO
Voltage-Controlled Oscillator
VI
Variational Inference
VQ-VAE Vector Quantized-Variational AutoEncoder
WGAN Wasserstein Generative Adversarial Networks (GAN)
ZCR
Zero-Crossing Rate


<!-- ===== page 22 ===== -->

D I S S E RTAT I O N
1


<!-- ===== page 23 ===== -->



<!-- ===== page 24 ===== -->

1
I N T R O D U C T I O N
Is music a universal language, resonating with the rhythms of the cosmos, or is it a deeply
human construct, shaped by emotion, culture, and history? This timeless question, ex-
plored by thinkers from Plato to Schopenhauer, epitomizes the enduring debate between
universalist and culturalist perspectives. It highlights the profound mystery of the power
of music to enthral, move and provoke, transcending boundaries while remaining deeply
rooted in human experience. At ﬁrst glance, music may seem little more than a ﬂeet-
ing stream of sound, vanishing the instant it is heard. Yet its effects can span a lifetime,
catalysing personal insight and bridging social, cultural, and even spiritual divides.
In our digital era, where computational tools, particularly those driven by AI, prolifer-
ate, it becomes urgent to revisit our fundamental assumptions about the nature of musical
creativity and artistic purpose. At the heart of this inquiry lies the tension between tech-
nological mediation and artistic intent: Do deep learning models enhance creative agency, or
do they impose new forms of constraint? This dissertation examines the development of a
novel deep learning-based creative instrument and its implications for musical expression,
interrogating whether computational tools serve to augment or fundamentally disrupt the
human act of creativity. Underpinning this investigation is a critical tension between the
affordances of AI-driven systems and the ontological foundations of artistic agency.
The inquiry unfolds in several dimensions.
First, the advent of electronic and com-
putational music has expanded the spectrum of sonic possibilities and reconﬁgured the
conceptual architecture of creativity. Algorithmic composition and machine learning-driven
synthesis compel us to revisit notions of authorship, intention, and the creative act itself. If
traditional instruments mediate physical gesture and sound, what deﬁnes, then, an instru-
ment in an age of computational abstraction?
Alongside these theoretical concerns, a set of technical and artistic challenges emerges.
How can designing neural audio synthesis systems successfully negotiate the delicate bal-
ance between expressivity, real-time interaction, and user agency? Although deep learning
models can generate sophisticated sonic textures, they often involve steep computational
demands. How can such systems be seamlessly integrated into the electronic music ecosys-
tem without sacriﬁcing responsiveness and performative control?
As AI further inﬁltrates creative practice, the line between human and machine creativ-
ity grows increasingly porous. Algorithmic generation not only challenges the division
between composer and tool but also demands a reconsideration of what it means to create.
This dissertation examines the philosophical implications of AI-mediated musical expres-
sion, asking whether these systems merely extend human artistic intent or introduce a
new, non-human mode of creativity that transforms the nature of artistic production.
This work adopts a dual-lens inquiry, blending philosophical perspectives with technical
innovation to explore the evolving role of AI in musical creativity. It surveys the historical
trajectory of electronic and avant-garde music, culminating in the digital era, where deep
3


<!-- ===== page 25 ===== -->

4
introduction
learning has reshaped creative processes and conceptual frameworks of artistic agency. By
critically engaging with classical models of creativity, it reﬁnes them for electronic compo-
sition, clarifying the ontological boundary between tool and instrument. These insights set
the core criteria for expressive computational instruments: real-time interaction, intuitive
interfaces, and meaningful sonic control.
Building on this foundation, the dissertation introduces FRAVE, a deep learning model
designed to enhance musical expressivity through perceptually grounded timbral descrip-
tors in neural audio synthesis. Unlike conventional methods that often sacriﬁce human-
centric control, FRAVE disentangles key timbral attributes from the latent space, enabling
intuitive, continuous manipulation reminiscent of traditional synthesizers. It aims to bal-
ance computational efﬁciency with interactive responsiveness, exemplifying how deep
learning can expand, rather than constrain, artistic agency.
Conceptual design takes a tangible form in the Neurorack, a Eurorack-format synthesizer
powered by deep learning. This prototype constitutes the ﬁrst embedded deep learning-
based audio synthesis system suited to a modular hardware environment. By integrat-
ing lightweight neural architectures with a real-time, physically embodied instrument, the
Neurorack merges machine learning-based synthesis with established electronic music prac-
tices, preserving expressivity, tactility and performative control.
Finally, the dissertation examines how AI shapes creativity, investigating the extent to
which generative systems challenge conventional views of authorship, agency, and inten-
tionality. By engaging with creativity theory, it argues that intention, emotional resonance,
and cultural embeddedness deﬁne the threshold between human and artiﬁcial creativity,
raising the question of whether AI merely extends artistic capacities or reconﬁgures the
ontological landscape of creative practice.
Beyond demonstrating what is technologically feasible, this work seeks to articulate
why it matters, critically examining how AI alters the balance between human agency and
machine intelligence in the creative act. By exploring how artists negotiate expressivity,
control, and spontaneity in a digitally mediated environment, we aim to show that the in-
tersection of music, technology, and philosophy offers a vital lens through which to explore
modern creativity. Rather than prescribing a single deﬁnitive resolution, our objective is to
foreground the profound questions and possibilities that arise when music and technology
collide, advocating for AI-driven technologies that amplify rather than homogenize artistic
expression.
Section 1.1 establishes the foundation of this chapter by deﬁning core concepts of creativity,
distinguishing artistic creativity from broader notions of problem-solving and innovation.
Historical and philosophical perspectives illuminate how creativity has been conceptual-
ized through different eras, culminating in the attention to the distinctive philosophical
and cultural signiﬁcance of music and its subsequent shift to electronic paradigms.
Section 1.2 presents the central problem of this dissertation, articulating pivotal research
questions at the intersection of deep learning, expressivity, and musical performance. Clar-
iﬁes the objectives of the study, highlighting its emphasis on real-time performance and
embedded computing constraints, while delineating the scope from adjacent ﬁelds.
Finally, Section 1.3 introduces the main contributions, which entails philosophical inquiry,
deep learning model development, hardware design, and broader reﬂections on AI-driven
creativity. It outlines the methodological approach, showing how theoretical investigation,
empirical validation, and practical implementation converge. The chapter concludes by
mapping the thesis structure, guiding the reader through the interrelated themes and
technical advancements in subsequent chapters.


<!-- ===== page 26 ===== -->

1.1 setting the stage
5
1.1
setting the stage
1.1.1
The Singular Tone of Artistic Creativity
Creativity is a relatively new term in the lexicon that entered the English language during
the nineteenth century. However, long before its formal introduction, the concept had
engaged some of the most inﬂuential thinkers in Western history. Despite this enduring
interest, systematic study and documentation of creativity remained sparse until recent
times. Deﬁning creativity itself poses a signiﬁcant challenge, a seemingly straightforward
question that has led to considerable debate among scholars.
Peter Meusburger [227]
notes even more than one hundred different deﬁnitions in academic literature, typically
emphasizing originality and appropriateness [173] in both the outcomes of creative work and
the processes through which they emerge.
The etymology of creativity itself reveals an inherent ambiguity. Derived from Latin
creatio, meaning ’to create,’ and ancient Greek κραινϵιν (to fulﬁl), the word reﬂects a
paradox that has sparked philosophical inquiry for centuries. Historically, in medieval
Christianity, the concept of creatio ex nihilo (creation from nothing) was reserved solely for
divine acts, underscoring that true creation was the exclusive domain of God. Humans
were seen as incapable of creating in the same absolute sense; instead, their role was
to fulﬁl or realize what was already ordained.
However, the post-Enlightenment shift
redeﬁned creativity as a human endeavour, emphasizing originality and individual agency.
Yet, this change also introduces a tension: Is creativity akin to bringing entirely new forms
into being, or does it entail the unfolding of latent potential already present in the world?
Such questions straddle the boundary between creation and realization, unsettling the
notion of whether humans truly invent something from nothing or simply reveal what
was waiting to be discovered. Over time, the understanding of creativity has shifted from a
purely mystical or artistic event toward a more generalized, dynamic capability. Modernism,
propelled by industrialization and urbanization, challenged prior norms and insisted on
“Make it New,”1 a directive that galvanized creative exploration across multiple ﬁelds.
A deeper examination of artistic creativity reveals nuances that differentiate it from more
general notions of creativity. While creativity in ﬁelds such as engineering, science or busi-
ness often highlights problem solving and efﬁciency, artistic creativity is characteristically
centered on emotional resonance, aesthetic experience and reﬂective interpretation [67]. In
this context, the creative act is not merely a function of producing a novel and useful prod-
uct or idea; it also involves expressing or evoking subjective human experiences, cultural
values, and often intangible aesthetic judgments. According to Amabile’s componential
model of creativity, for instance, domain-relevant skills, creative-thinking skills, and task moti-
vation are all important [9]. However, the artistic domain adds further layers: emotional
authenticity, stylistic voice, and cultural or subcultural norms that increase the complexity
of evaluating ’newness’ or ’appropriateness.’
Historically, artistic creativity has also carried connotations of personal authorship and
emotional authenticity that are less prominent, or at least differently manifest, in other
forms of creative endeavor. The Romantic period ampliﬁed the vision of the artist as an
inspired genius whose originality is the result of deep personal insight and imaginative
capacity. By contrast, contemporary scholarship often frames creativity as emerging from
a system that includes the individual creator, the surrounding domain of knowledge, and
the social ﬁeld of gatekeepers and audiences [70]. Even within this systemic model, how-
1 "Make it New" by Ezra Pound appears in the title of his 1934 collection of essays, Make It New.


<!-- ===== page 27 ===== -->

6
introduction
ever, artistic creativity often distinguishes itself by placing a higher premium on aesthetic
and affective dimensions, which are typically grounded in subjective interpretation and the
reception context of a work.
Furthermore, the collaborative nature of many artistic processes highlights another dis-
tinguishing factor. In music, for example, composition, performance, and reception are
interlinked. Performers often bring their own interpretive nuance, thereby shaping the
ﬁnal creative outcome beyond what the composer might have initially envisioned [60].
Recognizing this multilayered process broadens our understanding of creativity beyond a
single individual’s capacity, focusing on its situated and distributed quality in an artistic
context. It also accentuates the difﬁculty of deﬁning authorship and originality, especially
when multiple actors - including computational tools - contribute to the ﬁnal ’product.’
Finally, as new technologies emerge, real-time interactions between artists and digital
tools redeﬁne what it means to be ’creative.’
What is broadly called AI is slowly but
indubitably reshaping the conceptual boundaries of musical authorship, originality, and
human–machine collaboration. These inquiries reﬂect a broader tension in contemporary
culture: Does the increasing sophistication of computational systems expand artistic possi-
bilities or erode the primacy of human agency? Balancing the promise of new technologies
with the enduring core of artistic expression is an essential theme running throughout this
dissertation. Artistic creativity serves as the fundamental backbone of subsequent discus-
sion, foregrounding the interplay of human insight, technological mediation, and evolving
innovation in contemporary culture. In contemporary practice, the integration of machine
learning and AI in the music-making process has thrown these distinctions into sharper
relief. While some argue that AI-driven composition can mimic or even surpass human in-
genuity in certain respects, skeptics maintain that these systems lack the intentionality and
emotional insight characteristic of human creators [59, 73]. Consequently, artistic creativ-
ity becomes both a site of technological innovation and a domain where core humanistic
questions about expression, agency, and authenticity are negotiated and redeﬁned.
Hence, by narrowing the scope of this dissertation to artistic creativity, we can exam-
ine these humanistic questions in depth. Focusing on how artists conceive, develop, and
disseminate new forms of musical expression allows a rigorous analysis of creativity that
acknowledges emotional, cultural, and even metaphysical dimensions. This approach con-
trasts with research models geared primarily toward measuring creativity in terms of nov-
elty or problem-solving efﬁciency. It also aligns with research that situates the artistic
work within a larger sociocultural framework, recognizing that the transformative power
of music often emerges from its capacity to speak to shared, if intangible, human experi-
ences. From this point, artistic creativity encapsulates a tension between timeless qualities,
such as the human need for emotional articulation, and historically contingent elements,
including prevailing cultural tastes and available technologies.
As subsequent chapters will explore, the proliferation of digital tools and AI has ex-
panded the palette of artistic possibilities, challenging traditional conceptions of original-
ity and authorship. Yet, it also foregrounds the role of human perception and intuition in
guiding these new possibilities toward expressions that resonate with listeners. In doing
so, artistic creativity mirrors and shapes broader cultural shifts, making it a focal point for
any study concerned with how innovation and expression co-evolve in society. Ultimately,
artistic creativity differs from general creativity not just in content or discipline but in the
very criteria by which creative achievements are recognized and valued. Whereas indus-
trial or scientiﬁc creativity might be judged by metrics of utility, efﬁciency, or problem-
solving prowess, artistic creativity wrestles with subtler, often subjective, indicators of
aesthetic and affective signiﬁcance.


<!-- ===== page 28 ===== -->

1.1 setting the stage
7
1.1.2
Music as the Highest Philosophy
Finding a starting point to discuss musical creativity is not straightforward. The early inter-
actions between music and philosophy in Western culture, dating back to antiquity, remain
imprecise, yet very signiﬁcant. For instance, the reﬂections of the Pythagorean school on
sound inﬂuenced musical thought for millennia, though these ideas are difﬁcult to sys-
tematize, due to the elusive origins of this philosophy. Pythagoras left no written records,
and his disciples often conveyed their ideas metaphorically, mythically, and esoterically,
making accounts both scarce and fragmentary. Some of the most signiﬁcant records of
the role of music in ancient Greek civilization are found in Homeric poems, the Iliad and
Odyssey [155, 156], which contain numerous references to music, its social functions, and
its impact on humans. Although these references are primarily hedonic, they also allude
to the magical, incantatory, and therapeutic powers of music. In these works, the musician
appears as a professional who entertains lords during banquets or soothes anger, but does
not practice religious art, possess magical powers, or sing for purposes beyond listeners’
pleasure. In contrast, the Pythagoreans adhered to older beliefs and subverted the Home-
ric view of music as entertainment, introducing the theory of musical ethos, where music
becomes an instrument of education, aligned with the fundamental concept of harmony.
Creativity in ancient Greece was indeed closely connected to the divine realm, person-
iﬁed through the Muses, each representing distinct facets of the arts and sciences. This
connection is evident in the word "music," which pays homage to the "art of the Muses"
and continues to resonate within Greek culture and philosophy, going beyond mere reli-
gious practices. During that era, the term µoυσικ´η had a rich and varied meaning: "music"
included not just sound but also poetry, dance, gymnastics, and even theoretical and philo-
sophical pursuits. By the early ﬁfth century BCE, music had become a vital component of
paideia, the educational ideal for every free man, lauded even as a remedy for the soul.
Subsequent commentators elaborated on the role of music and its unique capacity to
inﬂuence both the body and mind. Pseudo-Plutarch, writing in the third century CE, ob-
served that “just as wine intemperately drunk weakens both the body and mind, so music,
through its harmonious order and symmetry, soothes and restores them to their former
constitution”. [255, sec. XLIII.] The power of music over the human soul and its inﬂuence
on the physical and psychological states of humans begin to assert itself, especially with
the emergence of ν´oµoι (nomoi), laws speciﬁc to musical phrases, tailored to different
situations and intended effects. Such remarks already resemble Pythagorean thought by
emphasizing the capacity of music to shape both psychological and physical states. Beyond
these speciﬁc contexts, ancient Greek civilization often adopted mythic forms to convey
philosophical insights, underscoring the communal and transcendent qualities attributed
to music.
From this vantage, it becomes clear that the role of music in shaping human culture has
consistently involved tensions between personal expression and broader social or spiritual
functions. Musical creativity, in this sense, is not simply an individual ’spark’ but a driver
of cultural evolution, a collective process that resonates over time, which represents both
a reﬂection and a driver of human progress.
Few art forms possess a philosophical pedigree as widely debated as music. Classi-
cal sources, including Plato’s dialogues, elevated music to a central place in ethical and
metaphysical speculation. In Phaedo, Socrates is credited with declaring that ’music is the
highest philosophy,’[61, 60, 61a] while the myth of the cicadas in Phaedrus [249, 259b–d]
reafﬁrms the ability of music to guide souls to higher wisdom. Beyond these celebrated
passages, Plato’s Republic [250] vividly illustrates his conviction that music both reﬂects


<!-- ===== page 29 ===== -->

8
introduction
and shapes moral character. Building on the Pythagorean insight that mathematical pro-
portions underlie musical intervals, Plato insists that harmonies mirror the broader cosmic
order and thus bear directly on ethical and social well-being. In [250, Book III], he fa-
mously advocates banning certain musical modes - believing that they are detrimental to
the formation of virtuous citizens - and allows only those modes conducive to the culti-
vation of temperance and courage. This position underscores the ancient tension between
the intangible emotional power of music and its foundation in supposedly timeless math-
ematical ratios. For Plato, music is more than mere entertainment: it is a science rooted
in eternal truths, with concrete ethical and political implications. Although modern per-
spectives often emphasize creativity as the production of novelty, Plato’s approach is more
about discovering or recalling ideal forms than generating unprecedented musical struc-
tures. In this Platonic framework, the instrument ultimately serves as a contingent medium
for accessing a higher, rational reality, focusing less on the uniqueness of timbre or expres-
sion, and more on how the harmonic structures themselves correspond to an intelligible,
cosmic harmony. In contrast, contemporary viewpoints highlight how instruments can be
a source of genuine creative innovation, revealing how the affective force of music and its
technological or cultural foundations are mixed in ways that Plato’s timeless model could
scarcely accommodate.
By the ninth century, medieval classiﬁcations of the liberal arts - arithmetic, geometry, as-
tronomy, and music - further underscored its elevated role. Likewise, fourteenth-century
theorists expounded on the nobility of music. Marchetto de Padoue called it “the most
beautiful of all the arts (...); it impresses all living things by its nobility,” [114] while Jean
des Murs described it as “the sweetest of all the arts, for none provides as much plea-
sure in so little time ”[114]. This recurring refrain suggests that music transcends mere
entertainment to, in fact, illuminate deeper truths about reality.
In more modern time, this privileged status continued to stir philosophical discussions.
Schopenhauer perceived music as a direct expression of the Will, granting it unparalleled
access to the essence of existence. In the early twentieth century, thinkers like Torrefranca
deemed music ’the germinal activity of the mind’, arguing for its ’spiritual primacy’ over
other arts [114]. Such assertions are consistent with the idea that music does not simply
delight or soothe, but rather reveals existential fundamentals.
The fusion of emotional
resonance with metaphysical inquiry places music in a unique position among the arts,
exerting a profound inﬂuence on conceptions of creativity itself.
Nietzsche even situates music at the heart of his critique of Western rationalism, portray-
ing it as the purest expression of the Dionysian impulse. More than a mere art form, music
embodies a fundamental ontological principle, revealing the tension between the Apol-
lonian, which represents order, rationality, and individuation, and the Dionysian, which
embodies chaos, movement, and ecstatic dissolution. In The Birth of Tragedy, he argues
that Greek tragedy originally emerged from the fusion of these two forces but later de-
generated as Socratic rationalism suppressed the Dionysian element, replacing intuitive
experience with conceptual knowledge. Music, however, resists this reduction, remaining
an immediate, affective force that operates beyond the realm of representation:
“Music stands in symbolic relation to the primordial contradiction and primor-
dial pain in the heart of the primal unity; that is why music is, by nature, a
Dionysian art.” [233, §6.]
Unlike the visual arts, which rely on form and representation, music enacts a direct con-
frontation with the limits of rational thought, dissolving the boundaries of individuality
and reconnecting the listener to primordial, generative forces. In this sense, Nietzsche sees


<!-- ===== page 30 ===== -->

1.1 setting the stage
9
music as a force capable of countering the rationalist impulse that has dominated Western
thought since Socrates. Rather than speaking merely of music, he urges us to recognize the
musical spirit, an uncontainable energy that eludes conceptualization but remains essential
to artistic and existential experience.
Even ﬁgures of the Enlightenment, such as Goethe, profoundly acknowledged the unique
nature of music among the arts, describing it as a dark force and the only art devoid of
material constraints, unifying form and content so completely that it offers a glimpse of a
more expansive world:
"The dignity of Art appears perhaps most conspicuously in music; for in music
there is no material to be deducted. It is wholly form and intrinsic value, and
it raises and ennobles all that it expresses." [127]
Diderot, too, recognized the autonomy of music in his article on instruments in the En-
cyclopédie [83], emphasizing that each instrument fosters unique expressive possibilities.
According to Diderot, there is no phenomenon in nature, no sentiment in the human heart,
that cannot be reproduced by an instrument. Music, in his view, outranks all other arts by
virtue of its immediacy and instinctive appeal.
Overall, the sonic medium seems to channel both ephemeral and intensely visceral ex-
periences. Throughout history, then, music has been ascribed a singular power to reveal,
heal, transform, and educate. As this dissertation narrows its focus to musical creativity,
the broad legacy outlined here offers an essential backdrop. Centuries-old notions frame
why music remains such a potent medium for exploring the nature of creation, innovation,
and the interaction between human expression and communal or technological develop-
ments. When we revisit the centuries-old declaration that “music is the highest philosophy,”
this philosophical and historical richness provides a lens through which we can assess
how digital technologies and AI-driven frameworks challenge - and potentially deepen -
music’s enduring capacity to reveal the human condition.
1.1.3
Electronic Revolution: From Synthesizers to AI
At ﬁrst glance, electronic music might appear colder, less emotional, or at least less akin
to a language in the communicative, expressive, or symbolic sense: a structured system
through which meaning, emotion, and intention are conveyed to the listener. Unlike tra-
ditional genres, which often rely on harmonic conventions, lyrical content, or culturally
ingrained musical idioms, electronic music can seem more abstract, its timbres and tex-
tures detached from familiar semiotic frameworks. This perceived detachment, coupled
with the algorithmic precision of electronic sound synthesis, aligns it more easily with the
’coldness’ of artiﬁcial intelligence than with the warmth of human expression. However,
this presumption contradicts the historical trajectory of Western music, which has contin-
ually reinvented its aesthetic and expressive resources. A salient example of radical rein-
vention emerged in the early twentieth century with Arnold Schoenberg’s dodecaphonic
method. Schoenberg confronted a musical world in upheaval, insisting that the tonal sys-
tem was not an eternal given but a historical construct destined to be replaced by a new
framework based on twelve tones. His notion of emancipation of dissonance dismantled the
formal structures that had previously assured order in tonal music, leaving composers to
navigate an expanded spectrum of sonic possibilities. Confronted with potentially inﬁ-
nite sound combinations, Schoenberg embraced the attendant freedom and risk of chaos.
Although critics deemed such compositions too cerebral, he maintained that genuine cre-


<!-- ===== page 31 ===== -->

10
introduction
ativity unites ’heart and mind’, ensuring that intellect and emotion complement each other
rather than oppose [288].
This spirit of boundary-pushing extends directly to electronic music, which sits at the in-
tersection of tradition and innovation. During the twentieth century, pioneers such as Léon
Theremin, Robert Moog, and Don Buchla introduced electronic instruments that freed mu-
sic from centuries-old restrictions [223, pp. 88–95]. Using these newly available devices,
musicians discovered a realm of unimagined timbres, rhythms, and textures in the acous-
tic domain, reshaping not only compositional practice, but also the notion of authorship
itself. For Karlheinz Stockhausen electronic methods open sounds that have never before
been heard, offering realms previously unknown to the ear, underscoring how technology
grants composers the power to shape sonic materials at their most fundamental level [64].
If medieval theorists once argued that musical harmony mirrored cosmic principles, mod-
ern electronic composers similarly contend that technology unlocks limitless sound worlds,
liberating music from prior limitations and redeﬁning the frontiers of creative expression.
Over time, the move toward electronic tools has altered the role of the musician, often
merging the performer and the sound designer into one; artists exercise unprecedented
control over the minutiae of frequency, timbre, and spatialization [50]. In this environ-
ment, creativity can arise as much from technical experimentation as from conventional
compositional design. However, this expansion of musical possibility is not merely a tech-
nological phenomenon; many composers argue that it has far-reaching psychological and
even spiritual implications. Brian Eno, for example, described electronic music as having
the capacity to induce ’sonic environments that shape emotional or mental states’ [94],
thus reinforcing the notion that electronic sounds can profoundly inﬂuence the interior
landscape of listeners. From a more philosophical perspective, some have gone so far as
to liken electronic music to a form of sonic alchemy, suggesting that the manipulation of
electrons in circuits stands as a new frontier for channeling what historically might have
been termed the soul or spirit of music [57].
In parallel, the rapid emergence of machine learning models has ampliﬁed the debate
about where this technology leads and what it reveals about the human–machine creative
dynamic. While these systems can produce impressively realistic or unexpected sounds,
they also raise provocative questions about performance constraints, such as response time
and computational feasibility. Live musical performance often demands real-time respon-
siveness to preserve the immersive ﬂow essential for the performance–audience connection
[68]. A meticulously trained but computationally heavy neural network might generate
fascinating textures, yet prove unmanageable on stage if it cannot operate below a strict
latency threshold. Beyond technical pragmatism, a broader concern arises: Does incor-
porating AI risk diluting the conceptual depth historically attributed to music, especially
the purported ability of music to connect with human emotions and even transcend the
ordinary? Or can these advanced algorithms enable new forms of synergy, as humans
collaborate with machines in increasingly intuitive ways?
For the purposes of this dissertation, electronic music is conceived broadly: not only as
music involving synthesizers and signal processors, but as any practice that employs AI-
driven frameworks capable of generating or transforming sound on demand. Although
some composers use these tools primarily in ofﬂine or studio-based contexts, the emphasis
here is on live and adaptive systems that reshape the performer–instrument relationship in
real time. As Chadabe has noted, interactive electronic systems can become ’partners in
performance’, challenging traditional distinctions between composer, performer, and in-
strument [50]. This continuing revolution thus underscores how music remains in perpet-
ual reinvention, reshaped by changing technologies, cultural dialogues, and philosophical


<!-- ===== page 32 ===== -->

1.2 tuning the research: motivations, objectives & scope
11
perspectives alike. In many ways, the shift from analog oscillators to AI-powered models
continues an age-old debate: Can technology increase the capacity of music to stir the
soul, heighten expressivity, and expand consciousness, or does it simply amplify technical
prowess at the cost of human authenticity?
By positioning electronic music as the nexus between long-standing philosophical ide-
als and cutting-edge innovation, this section clariﬁes its profound relevance to the central
question of the dissertation of musical creativity. Electronic platforms not only grant novel
methods of sonic generation, but also foreground novel questions of agency, originality,
and performance practice. Pierre Boulez once suggested that electronic resources demand
’a rethinking of form from the ground up,’ precisely because these technologies blur con-
ventional boundaries between composition, improvisation, and orchestration [36].
For
contemporary artists, the ﬂuid interplay between human insight and computerized pro-
cesses embodies, in fact, a fertile ground for uncharted expressive possibilities. Indeed,
the immediacy of real-time electronic systems ampliﬁes the core tension within musical
creativity: between predetermination and spontaneity, individual control and emergent
collaboration, aesthetic tradition and radical innovation.
Ultimately, electronic music exempliﬁes how technological progress does more than
just facilitate new sounds: it reconﬁgures the frontiers of creativity themselves. From the
ﬁrst oscillators to the latest AI-driven music tools, each technological leap raises questions
about what music is, how it functions, and why it holds inﬂuence over the human psyche.
Electronic music thus stands at the heart of this dissertation, serving as a vivid case study
for exploring how an art form, often celebrated for its ability to engage deeply with human
emotion, takes on a particularly dynamic shape, one that compels us to reﬂect on whether
and how machines can share in the generative act central to artistic practice.
1.2
tuning the research: motivations, objectives & scope
1.2.1
The Central Problem
Contemporary developments in electronic music reveal both excitement and uncertainty
about the extent to which advanced AI can serve as a partner in creative expression. Neural
networks and other deep learning approaches, often optimized for sheer accuracy or in-
creasing model size, offer a vast potential for sonic generation, whether through evocative
timbres, ﬂuid melodic ideas, or entirely novel soundscapes. Yet, these same approaches,
while powerful in studio-based or ofﬂine scenarios, face considerable hurdles when placed
in the immediate, hands-on environments typical of live electronic music performance.
Here, even minor latency can disrupt the immersive experience that musicians strive to
create [68], and unpredictably complex systems risk subverting the performer’s agency. If
an algorithm produces fascinating output that cannot be effectively shaped or integrated
in real time, then the core ethos of musical creativity rooted in interaction and responsive
expression becomes compromised.
The scope of this dissertation therefore centers on artistic creativity within electronic music,
with an additional emphasis on performance contexts. Building upon the broader conceptual
foundations of artistic creativity outlined earlier, we narrow the focus to the practicalities
and aesthetics of creating, manipulating, and performing sound under the constraints of
embedded hardware. Although general creativity research often prioritizes novelty and util-
ity, the musical realm imposes additional demands such as emotional resonance, audience
engagement, and aesthetic coherence. In the space of electronic music, the ability of a
performer to shape sound on the ﬂy can be equally as valuable as the novelty of the gen-


<!-- ===== page 33 ===== -->

12
introduction
erated material itself. Consequently, performance setting requires controllable AI systems
that operate under strict resource and latency constraints, ensuring that spontaneity and
immersion, the hallmarks of artistic creativity, are preserved.
A growing body of literature documents the adoption of AI in music production, com-
position, and performance. Numerous studies explore generative systems that can pro-
duce compelling sequences of notes or timbres [6, 82, 229]. These works demonstrate
the success of Machine Learning (ML) models in capturing stylistic nuances or generating
surprisingly inventive sonic materials. However, many such solutions remain tied to high-
performance computing environments and are seldom optimized for real-time embedded
contexts. Where research examines low-latency or embedded approaches, it often tackles
smaller segments of the problem (e.g., on-device audio effects) rather than a full generative
pipeline. Furthermore, while some frameworks address user control and interface design
[27], fewer studies systematically investigate the performer’s perspective when interacting
with sophisticated neural models under real-time constraints.
This gap is more than technical: it touches upon fundamental questions of collaborative
creativity. Unlike purely algorithmic or ofﬂine systems, live electronic performance relies
on maintaining a ﬂuid interplay between human intuition and computational processes.
If the digital partner lacks immediate responsiveness or intuitive controls, the experience
becomes a demonstration of technology rather than a coalescence of artistic voices. More-
over, as neural models continue to grow in parameter count and computational demands,
questions of sustainability and accessibility also arise, since not every performer has the
means or inclination to deploy heavy Graphics Processing Unit (GPU) clusters on stage.
This points to a larger cultural and practical necessity: expressive, controllable and lightweight
AI-based systems that empower, rather than overshadow, the performing musician.
1.2.2
Research Questions & Objectives
Given these dual imperatives of creative freedom and technological practicality, this dis-
sertation adopts a multidimensional approach that sew together scientiﬁc research, philo-
sophical discussion, and ethical inquiry. One strand of reﬂection arises from the recogni-
tion that current theories of creativity, both historical and contemporary, must adapt to
the unique demands of electronic music performance and AI-driven interfaces. Another
strand, equally urgent, addresses how deep learning systems might preserve spontaneity
and interpret performer intent in real time while harnessing automation to expand the
creative palette.
As seen before, a central concern is how to embed advanced algorithms within the
performance context in a way that accentuates, rather than overshadows, the artist’s ex-
pressive intentions.
This raises the question of what precisely differentiates a playable
instrument - tactile feedback, low latency, intuitive controls, responsiveness to the per-
former’s creative impulses? - from a simple algorithmic tool that generates sound. While
automation can certainly enable novel forms of generation, it also challenges the place of
authorship in the compositional process: If the output of a system reﬂects, in part, the
’mean’ of the training dataset, then how can an individual musician assert a distinctive
sonic identity? Equally pressing is the realization that increasing reliance on automated
solutions - powerful as they are - may blur the boundaries of artistic agency and risk
eroding the sense of personal authorship that has long deﬁned the composer/performer
dynamic.
Deeper philosophical questions arise from these practical realities. What does creativity
mean in an era when computational systems can generate convincing musical materials


<!-- ===== page 34 ===== -->

1.2 tuning the research: motivations, objectives & scope
13
and adapt to real-time performance demands? Is there a threshold at which automation
ceases to be a helpmeet for artistic intentionality and instead becomes a homogenizing
force, standardizing output in a way that mutes personal expression? In contrast, could
new forms of musical synergy emerge from close cooperation between human intuition
and a machine’s ability to explore vast sonic spaces at lightning speed? Situating these
inquiries within historical and contemporary debates on creativity and musical authorship
reveals both the promise and the peril of an artistic scene shaped by machine learning.
By engaging such questions, the dissertation not only proposes technical solutions, such
as designing a deep generative synthesizer or developing an embedded module for live ma-
nipulation, but also highlights the broader implications of integrating artiﬁcial intelligence
into the performing arts. Investigations will probe how real-time deep learning architec-
tures can provide ∼sub-10 millisecond responsiveness (what we will call ’real-time’), thus
safeguarding the spontaneity essential for improvisation and stage presence. This thresh-
old is crucial as human auditory perception becomes noticeably impaired by latencies
greater than approximately 10-12 ms, particularly in interactive musical contexts where
timing precision is paramount. Central to this effort is ﬁnding the ideal balance between
control and unpredictability, ensuring that neural models serve as partners in the creative
process rather than domineering dictators of it. Ultimately, our objective is to examine
how carefully designed AI systems can operate as true creative instruments, preserving
the individualized expression that is fundamental to music making while opening new
channels for exploration.
1.2.3
Boundaries of This Study
Although the questions posed in this dissertation are broad, the investigation maintains
a deliberate focus on artistic electronic music performance. This choice entails several exclu-
sions. First, the research does not address speech synthesis, large-scale orchestral composi-
tion reliant on high-performance computing, or purely generative applications more suited
to ofﬂine algorithmic environments. Instead, it emphasizes scenarios in which human per-
formers and AI-driven systems respond to each other’s impulses in real-time, whether on
stage or in smaller improvisational settings, highlighting the interactive and performative
aspect of creativity.
Second, acoustic instruments, though they have profoundly inﬂuenced the evolution
of electronic interfaces, fall outside the primary scope. The interest here lies in systems
that are natively electronic, better suited to integration with AI, and more amenable to
on-the-ﬂy reconﬁguration of timbre and control parameters. Such a focus allows for a
clearer assessment of how embedded deep learning techniques might enhance or trans-
form musical practice without the complexities introduced by electro-acoustic setups or
purely acoustic sounds.
Third, the study concentrates on small-scale hardware deployments, such as single-
board computers and embedded devices, rather than high-performance cluster computing.
This emphasis reﬂects practical realities for performing musicians, who often require mo-
bility, spontaneity, and a compact setup. Although more powerful computing resources
could theoretically handle large models, they lack the portability and low-latency inter-
action crucial for live performance. By restricting the scope to embedded systems, the
research can address unique constraints such as limited processing power and memory,
highlighting novel solutions that maintain expressive depth.
Finally, the dissertation touches on, but does not exhaustively explore, the wide range of
ethical, cultural, and societal questions intersecting with AI in the arts. While issues such


<!-- ===== page 35 ===== -->

14
introduction
as authorship, intellectual property, and creative agency are integral to the discussion, the
intention is not to provide a comprehensive treatise on these topics.
1.3
thesis orchestration
1.3.1
Key Contributions to the Fields
The key contributions of this work are presented in four interconnected areas.
1. philosophical foundations.
• Adapted Model of the Creative Process. This dissertation recontextualizes classical mod-
els of creativity within the digital context, with a particular emphasis on electronic
music and the role of AI-driven tools. Building on Amabile’s componential theory
[9], it proposes an adaptation speciﬁcally attuned to the aesthetic, performative, and
interactive facets of electronic music production.
• Ontological Framework & Core Components of Creative Musical Instruments. Although
numerous computational systems facilitate music-making, a phenomenological anal-
ysis grounded in philosophical discourses on agency, embodiment, and instrumental-
ity suggests that an instrument must fulﬁll three criteria: expressivity, interface design,
and real-time interaction. By situating these concepts in electronic music, the work elu-
cidates how an AI-driven instrument transcends a mere technical artifact, fostering a
dynamic dialogue between human and machine.
2. development of controllable deep learning models.
• Introducing an Innovative Generative Model. The study proposes a novel deep learning
architecture optimized for expressive real-time audio synthesis. Drawing inspiration
from Realtime Audio Variational autoEncoder (RAVE) [44] and the Fader Networks
paradigm [195], it integrates perceptually grounded timbral descriptors into the gener-
ative process. An adversarial confusion criterion disentangles salient timbral features
from the latent space, reintroducing them as explicit inputs to the decoder. This
enables continuous, real-time manipulation of sonic characteristics, echoing the tactile
interaction of traditional synthesizers.
• Attribute & Timbre Transfer. By introducing cross-domain timbral and attribute transfer,
the model allows musicians to morph between sounds in perceptually meaningful
ways, enhancing expressivity and expanding avenues for real-time exploration. This
approach broadens the creative range in electronic music performance.
3. real-time embedded implementation.
• The “Neurorack” Synthesizer. This work pioneers the ﬁrst Eurorack-format deep learn-
ing synthesizer, integrating neural audio synthesis into a constrained embedded en-
vironment. The Neurorack employs a lightweight deep learning model capable of
real-time audio generation and nuanced timbral control, running on a NVIDIA Jetson
Nano to balance computational efﬁciency and latency. Designed to interface with stan-
dard CV signals, it ensures compatibility with existing modular systems. The result
bridges traditional hardware practices with contemporary computational techniques,
demonstrating that deep learning can harmonize with established workﬂows in elec-
tronic music.


<!-- ===== page 36 ===== -->

1.3 thesis orchestration
15
4. philosophical reflections on artificial creativity.
• Creativity, Learning, and the Limits of AI. By tracing the historical concept of creativity
and whether it can be learned, this study juxtaposes Gautian imitation and rule ar-
guments with Boden’s threefold taxonomy of combinational, exploratory, and trans-
formational creativity [30, 31, 119]. While AI can plausibly emulate the ﬁrst two, we
argue that transformational creativity, reliant on intentionality, emotional resonance, and
cultural embeddedness, remains distinctly human.
• AI’s Impact on the Creative Process. Evaluating AI’s role across the stages of the Wallas
model of creativity [321], the research reﬁnes Amabile’s model for electronic music
composition, highlighting how AI alters the creative workﬂow. Central to this adap-
tation is embodied subjectivity, a construct that concentrates the essential attributes
of transformational creativity. This adaptation exhibits two fundamental challenges:
the shifting notions of authorship and the risks of over-automation in the creative
process.
• Ontological Inquiry.
We critically examine how generative AI reconﬁgures artistic
agency, authorship, and the ontology of creativity. Arguing that AI constitutes more
than a mere tool, it posits a profound paradigm transformation that recasts artists
as creators and even curators, supplanting embodied artistic labour with a form
of meta-creativity. Drawing on critical theory and philosophy, the study interrogates
whether AI-enabled creativity can sustain artistic transcendence or remains bound by
pre-inscribed structures. Ultimately, it enriches discourse on algorithmic aesthetics,
digital culture, and the evolving frontiers of artistic autonomy.
1.3.2
Methodological Approach
The convergence of philosophical discourse, technical development, and practical testing
underpins the multilayered methodology used in this dissertation. At the broadest level, the
literature analysis guides the conceptual grounding of the study, integrating historical and
philosophical sources on music with cutting-edge research in AI-based audio. We adopt a
predominantly interpretivist epistemological stance, recognizing that knowledge about cre-
ativity, especially within artistic domains, cannot be fully captured through exclusively
quantitative or purely objective means.
Rather, creativity emerges as a dynamic phe-
nomenon shaped by individual experiences, social contexts, and evolving cultural norms.
From an ontological perspective, the study aligns with a constructionist view, suggesting that
the reality of creative processes is co-constructed by social actors, theoretical frameworks,
and material conditions. In other words, creativity is neither an isolated, purely subjective
force nor a wholly external entity; it is manifested and understood through the interaction
of human agents and their sociotechnical environments.
Building on this conceptual backdrop, this dissertation proceeds through a combination
of interviews2. The interviews, conducted with artists, philosophers, and psychologists,
offer ﬁrst-hand accounts of how creative practices are conceived, performed, and critically
examined. By capturing experiential insights on artistic agency, philosophical reﬂections
on technology, and psychological perspectives on motivation and perception, these dia-
logues highlight the lived realities of creativity. All interviews adhere to ethical guidelines,
ensuring the privacy and intellectual property of the participants while situating the re-
search in a diverse, context-speciﬁc viewpoints.
2 More on the conducted interviews in Appendix B


<!-- ===== page 37 ===== -->

16
introduction
Concurrently, systematic prototyping translates theoretical possibilities into functional
tools. Neural audio models, embedded synthesizers, and user interface designs are de-
veloped, reﬁned, and tested to evaluate their responsiveness, expressivity, and alignment
with real-world performance contexts. This process validates or challenges the conceptual
assumptions about what ought to be possible within human–machine creative collabora-
tions. In turn, it demonstrates what can be achieved when philosophical insights converge
with technical expertise.
The methodological progression thus spreads out cumulatively, inviting the reader to
trace a path from conceptual underpinnings to fully realized instruments. While a the-
oretical framework delineates the boundaries of what is theoretically plausible, concrete
prototyping provides a tangible demonstration of how emerging technologies can be inte-
grated into artistic practice. Finally, reﬂective analysis captures the multifaceted ways in
which musicians adapt or respond to these tools, revealing new potentials and unforeseen
limitations that arise from real-world implementation.
1.3.3
Overview of the Thesis
Although each chapter explores a distinct aspect of the research, together they create a
continuous narrative. The cycle between theory, practice, and empirical feedback aims to
present a nuanced portrait of how technological mediation, philosophical discourse, and
artistic experimentation coalesce to shape creative expression.
Chapter 2: From Creativity to Instrumentality sets the stage by tracing the emergence
of avant-garde and electronic music, culminating in the digital era and the advent of AI-
mediated creativity. This historical perspective reveals how the digital turn reconﬁgured
artistic practice and the underlying concepts of creativity. The chapter then reﬁnes classi-
cal models of the creative process for electronic music, positioning the act of sound design,
central to our study, within the broader creative workﬂow. Finally, it establishes a phe-
nomenological framework to differentiate tools from instruments, articulating three essen-
tial criteria: expressivity, interface design, and real-time interaction, that guide the subsequent
development of AI-driven musical systems.
Chapter 3: State of the Art surveys the evolution of audio synthesis, highlighting the
transition from analog techniques to deep learning-based methods. It outlines fundamen-
tal deep learning architectures and clariﬁes how they form the foundation of advances in
neural audio synthesis. The chapter also identiﬁes challenges crucial to this research, in-
cluding real-time performance constraints and the need for effective control mechanisms.
These insights inform the design decisions addressed in later chapters.
Chapter 4: Expanding Control focuses on increasing expressivity in neural audio synthe-
sis through perceptually meaningful timbral descriptors. By disentangling key attributes
from the latent space and reintroducing them as interactive continuous parameters, the
proposed deep learning model offers a more immediate and intuitive connection to sound.
This approach aims to reconcile the precision of computational methods with the spon-
taneity of live performance.
Chapter 5: Neurorack translates these theoretical and technical insights into a concrete
musical instrument: a physical Eurorack-format synthesizer, integrating a lightweight
deep learning architecture into a modular hardware ecosystem. Balancing computational
efﬁciency, low latency, and tactile control, the Neurorack demonstrates how AI-driven syn-
thesis can coalesce with established electronic music practices, preserving the immediacy
and dynamism that characterize traditional instruments.


<!-- ===== page 38 ===== -->

1.3 thesis orchestration
17
Chapter 6: Artiﬁcial Creativity concludes by examining the broader philosophical and
cultural implications of AI-mediated composition. It situates generative techniques within
historical discourse on authorship, agency, and intentionality, probing whether machine-
generated music expands or fundamentally revises conventional notions of artistry. Ethical
and cultural concerns, including potential homogenization and shifting conceptions of au-
thorship, are critically assessed. This closing chapter thus underscores how the technologi-
cal, conceptual, and artistic dimensions of the thesis collectively inform our understanding
of creative practice in the digital age.


<!-- ===== page 39 ===== -->



<!-- ===== page 40 ===== -->

2
F R O M C R E AT I V I T Y TO I N S T R U M E N TA L I T Y
Creativity remains an inherently contested and elusive concept, positioned at the inter-
section of philosophy and psychology. Within the speciﬁc domain of musical expression,
creativity is further complicated by the integration and mediation of advanced technolo-
gies. This chapter situates itself at precisely this convergence, addressing a critical episte-
mological and practical issue central to this thesis: the development of innovative musical
instruments that utilize AI technologies without diminishing the artist’s creative autonomy.
The primary purpose here is therefore to interrogate and articulate the concept of musi-
cal creativity within the context of electronic music production and digital innovation. The
advent of electronic music and computational technologies provokes us to reconsider our
foundational assumptions about creativity. What speciﬁc forms of creativity emerge when
technological mediation becomes central to musical expression, and how do these differ
from traditional artistic paradigms?
Several critical research questions guide this chapter’s inquiry: What exactly constitutes
musical creativity and how does it diverge from broader notions of artistic or cognitive
creativity? How has the advent of electronic and digital music reshaped our philosophical
understanding of creativity? Crucially, what distinguishes a musical instrument from a
mere technological tool and under what conditions does a device attain instrumentality,
particularly when infused with AI capabilities?
Given the vast historical and conceptual landscape encompassed by the notion of cre-
ativity, clear boundaries are necessary. This chapter will speciﬁcally concentrate on musi-
cal creativity within electronic music, particularly as shaped by technological innovations
from early electronic pioneers through contemporary digital and algorithmic paradigms.
While it draws on historical, philosophical, and psychological perspectives, it refrains from
exhaustive historical documentation, opting instead to establish a robust conceptual and
theoretical framework necessary for subsequent practical and technological explorations.
The signiﬁcance of this chapter lies in its philosophical rigour and conceptual innovation.
By reﬁning and adapting classical models of creativity, especially Amabile’s componential
theory, within the speciﬁcities of electronic music and AI-mediated contexts, the chapter ad-
dresses a notable gap in current discourse. In addition, by establishing clear philosophical
criteria - expressivity, interface design, and real-time interaction - that distinguish instru-
ments from mere tools, the analysis clariﬁes the fundamental conditions necessary for a
technological artifact to foster genuine creative agency. In doing so, it provides critical
conceptual tools that inform and legitimize the subsequent technological developments at
the heart of this dissertation.
Structurally, this chapter unfolds in three closely related sections. The ﬁrst one (Sec-
tion 2.1) charts the historical evolution of musical creativity through the lens of electronic
music, from early avant-garde experiments to techno and onward to the contemporary
digital age. The second (Section 2.2) critically explores the nature of creativity itself, offer-
ing a philosophically nuanced adaptation of classical creative models speciﬁcally tailored
19


<!-- ===== page 41 ===== -->

20
from creativity to instrumentality
to electronic music composition. Central to this discussion is the concept of sound de-
sign, understood as both a creative and technological nexus of composition, performance,
and sonic experimentation.
Finally, the third section (Section 2.3) delves into the phe-
nomenological essence of musical instruments, rigorously differentiating them from mere
technological artifacts. Here, the chapter articulates an ontological framework that fore-
grounds expressivity, intentionality, and embodiment as foundational criteria, ultimately
establishing philosophical clarity around what constitutes a genuine instrument in the era
of digital and AI-mediated creativity.
2.1
musical creativity: from electronic pioneers to the digital age
Before exploring how digital technology has reshaped our relationship with music, it is
crucial to examine the historical disruptions that preceded it. The radical shifts introduced
by electronic music paved the way for a redeﬁnition of creativity itself, setting the stage for
the digital transformations that followed. By tracing this trajectory, we can better under-
stand the underlying mechanisms that continue to shape contemporary musical creativity.
Here, we focus on how the advent of electronic music effectively broke with established
conventions and redeﬁned the very concept of what constitutes “musical,” then trace its
evolution into modern forms such as techno. For the purposes of this dissertation, the
term ’techno’ is employed as an umbrella term encompassing a range of electronic music
subgenres that share certain features, such as repetitive rhythmic structures and synthetic
timbres. Several scholars adopt this broader usage of the term to account for overlaps in
production techniques, aesthetic inﬂuences, and cultural contexts [42]. By exploring these
developments, we establish a foundation for understanding the subsequent transforma-
tions in creativity brought about by digital technology.
2.1.1
Emergence of Electronic Music and Avant-Garde
One of the most signiﬁcant revolutions in the history of music appeared after World War
II with the rise of avant-garde compositional approaches. Fueled by the trauma and in-
trospection that followed the war, a generation of composers found themselves seeking
musical languages unshackled from the perceived constraints of the past. With the ad-
vent of electronic, concrete, pointillist, aleatory, and spatial music, dodecaphonism, while
still revolutionary in its own right, slowly came to be considered as part of a ’classical’
lineage. The gap between these newer forms and their immediate predecessors was im-
mense, as the abandonment of conventional diatonic and chromatic systems effectively
rendered many known musical foundations obsolete. Indeed, in a powerful declaration of
artistic rupture, Pierre Boulez famously proclaimed in 1954, “Schoenberg is dead,”[35, pp.
265-273.]1 signaling a decisive step away from the twelve-tone row, and the beginning of
our study.
2.1.1.1
Radical Freedom
The emergence of electronic music epitomized the most radical gesture within this avant-
garde movement: the invitation to compose sound itself according to the composer’s own
will. Historically, composers were bound by established tonal systems, instrument-speciﬁc
limitations, and centuries-old performance traditions. Electronic music dismantled these
1 First published in a 1954 article.


<!-- ===== page 42 ===== -->

2.1 musical creativity: from electronic pioneers to the digital age
21
conventions, decoupling the musical structure from the constraints of acoustic instrumen-
tation and the standardized western tonal framework. According to Edgar Varèse’s famous
dictum that music is ’organized sound’ [330, pp. 151–170.], electronic composers took this
principle to its logical extreme, seeking not merely to reorganize pitches and rhythms, but
to invent entirely new sonic material. This was more than a technical revolution; it con-
stituted a philosophical one. The physical properties of sound—waveforms, frequencies,
harmonics, and envelopes—became the genuine basis of musical composition, enabling
experiments that bypassed all prior aesthetic norms.
In this sense, electronic music allowed for a tabula rasa approach, in which composers
reconﬁgured noise into musical language - or, in some cases, discarded the notion of lan-
guage entirely. They could craft sounds that bore no perceptual linkage to established
instruments, thus erasing any preexisting expectation of timbre or harmonic function. Cit-
ing the work of Stockhausen, who famously merged sine waves, ﬁltered noise, and ma-
nipulated tape recordings into his pieces, Jonathan Harvey argues that this move to raw
sound heralded a ’new music for a new ear’, challenging the ontological boundaries of
what listeners deemed music [140].
2.1.1.2
Blurred Borders Between Composer and Material
Beyond the technical dimension, the conceptual shift was enormous. Previous centuries
had built elaborate systems to transform raw sound into structured forms, systems that
conferred identity on works through tonal harmony, rhythmic patterns, and notation-
based interpretation. Electronic music endeavored to start at the root, encouraging chance
processes and often eliminating the distinction between sound as a neutral medium and
composition as an imposed structure. Pierre Schaeffer’s pioneering work on musique con-
crète, for example, emphasized the inherent qualities of recorded sounds themselves - the
objet sonore - to the extent that the sounds dictated their own forms rather than conforming
to a composer’s pre-existing harmonic blueprint [282]. In so doing, he arguably elevated
the material to the status of co-author, bridging the divide between composition and raw
perception. From a philosophical standpoint, this shift resonates with the critique of the hy-
lomorphic schema by Gilbert Simondon [300]. Simondon underscores that matter and form
are not discrete entities: the former is never a blank slate, and the latter always carries
the seed of material speciﬁcity. In electronic music, similarly, ’raw’ sonic material already
harbors structural properties, such as spectral textures, transients, and timbral nuances,
that feed directly back into compositional choices, effectively blurring the line between
imposing form and receiving it from the sonic material itself.
This conceptual turn allowed for an almost boundless aesthetic freedom, although it
came with its own paradox. While intending to break entirely from historical traditions,
composers inevitably grappled with the question of how to structure, contextualize, or
even listen to these new sounds without relying on the prior cultural frameworks they had
ostensibly repudiated. The tension between absolute novelty and the need for some orien-
tation proved a fertile ground for philosophical debate. Theodor W. Adorno, for instance,
might have viewed such radical breaks with tradition as simultaneously liberatory and
precarious, cautioning that unchecked utopian impulses could risk producing a new form
of alienation if listeners lacked hermeneutic reference points [2].
2.1.1.3
Transformation of Listening and Perception
Although electronic music disrupted established archetypes, it also demanded that lis-
teners alter their perception. Audiences were no longer expected to identify chords or


<!-- ===== page 43 ===== -->

22
from creativity to instrumentality
thematic motifs; instead, they were invited to explore newly minted timbres and sonic
shapes. For example, Helmut Lachenmann’s concept of musique concrète instrumentale re-
deﬁned how instrumental sounds could be perceived, not as gestures tied to traditional
performance practices, but as raw sonic phenomena [194]. Although his approach remains
purely acoustic, his emphasis on separating sounds from their conventional associations
resonates with the challenge of electronic music to habitual listening modes.
Within this novelty matrix, the conceptual underpinnings of what we call ’musical cre-
ativity’ underwent a dramatic expansion. The composer’s role was no longer merely that
of an architect designing harmonic progressions, but also of a craftsman molding the sub-
stance of the sound itself. This shift placed sonic materiality front and center, recasting the
meaning of composition as an investigative, exploratory pursuit rather than a notational
or theoretical exercise.
2.1.1.4
The Return of Structure
Interestingly, the notion of absolute creative freedom has not long remained the only cur-
rency in electronic music. As the avant-garde spirit evolved toward the last decades of
the 20th century, popular offshoots of electronic experimentation, such as techno, began to
reintroduce patterns and repetition. Repetitive loops, cyclical grooves, and the pursuit of
hypnotic immersion through dance culture marked a philosophical shift from purely free
composition to an organized pulse intended to transform collective listening experiences.
What emerges is a broader tension within electronic music between the desire for unfet-
tered sonic exploration and the need for recognizable patterns that permit listener immer-
sion. Early ﬁgures like Schaeffer and Stockhausen hammered at the boundaries of what
audiences could conceive as music, whereas techno composers harnessed the new tech-
nologies to redeﬁne dance ﬂoors and communal experiences. Consequently, the “eman-
cipation of sound”, while theoretically boundless, revealed an underlying push-and-pull
between freedom and form – a dialectic that continues to animate debates on musical
creativity.
While the avant-garde movement sought to dismantle existing musical conventions, elec-
tronic music did not simply break away from structure, it also created new ways of orga-
nizing sound. The emergence of techno illustrates this evolution, where repetition, rather
than harmonic development, becomes the principal means of musical construction. Unlike
its avant-garde predecessors, which often embraced radical sonic unpredictability, techno
reintroduces form through cyclicality, fostering a different kind of immersive experience.
This shift from structural dissolution to structured repetition marks a crucial turning point
in the history of electronic music.
2.1.2
Depths of Resonance in Techno
Techno has often been framed as a return to structure through repetition, yet its cyclic
rhythms and persistent loops are not a mere resurgence of traditional musical forms.
Rather, these loops engender a non-linear, immersive experience rooted in cyclical tem-
porality. In the following, we explore how repetitive techno frameworks transform listen-
ing experiences, reconﬁgure embodiment on the dance ﬂoor, and mirror broader social
tensions and philosophical inquiries in late modernity.


<!-- ===== page 44 ===== -->

2.1 musical creativity: from electronic pioneers to the digital age
23
2.1.2.1
The Transformative Loop: Trance, Repetition, and Temporality
A deﬁning feature of techno is its unwavering commitment to the loop. Through steady
pulses and iterative motifs, it guides listeners to states sometimes likened to ’trance’ or
’ecstasy’. This trance-like immersion, however, is far from novel in the history of music.
Throughout cultures around the world, from the polyrhythms of West African drumming
ensembles to the Suﬁpractice of dhikr, repetition has been integral to evoking altered states
of consciousness. Yet, in techno, the loop is fundamentally reimagined via electronic tools:
drum machines, sequencers, and synthesizers produce endlessly repeating structures, pro-
jecting an industrialized aesthetic that juxtaposes the organic with the mechanical.
Such repetition actively resists the teleological trajectories typical of Western classical
music, where chord progressions and thematic development move forward to a resolu-
tion. Instead, techno loops dwell in cyclical time, inviting listeners to surrender to the
continuous “now” of the groove. By virtue of this relentless repetition, the music blurs
the distinctions between anticipation and arrival, collapsing the beginning–middle–end
framework into an immersive continuum [217]. One outcome is a heightened focus on mi-
crovariations: minuscule shifts in sonic texture, subtle additions or removals of percussive
layers, or barely perceptible manipulations of ﬁlters. Rather than being monotonous, these
loops allow the listener to detect and savor ﬂeeting transformations within a stable pulse.
Gilles Deleuze and Félix Guattari’s notion of the “refrain” [103] highlights techno’s loops
as territorial acts. According to them, the refrain territorializes a zone of order amid chaos,
a rudimentary form that listeners cling to even as the music remains open-ended. Thus,
repetitive structures function as a ’sonic territory’, introducing a tangible sense of place,
although one perpetually in ﬂux.
The listener becomes immersed in the interplay be-
tween the stability of the loop and the potential for subtle variation, forging a tension
that propels the music forward. In this way, techno underscores a paradox: the loop both
anchors (through repetition) and destabilizes (through microvariation), contributing to a
soundscape of perpetual potentiality. Agamben’s contemplations on potentiality and in-
operativity offer a profound philosophical lens for understanding this unique architecture
of techno [5].
Agamben deﬁnes potentiality as the ability not to actualize, preserving
the possibility of an event without resolving it into action. This notion resonates aurally
with the inﬁnite loops of techno, which eschew classical musical resolutions and cadences.
Techno’s structural repetition embodies this state of potentiality, suspending the listener
within a loop that resists closure and instead opens up endless opportunities for new in-
terpretations and experiences. The repetitive framework does not merely stabilize but also
remains dynamically unﬁnished, perpetually inviting the exploration of unactualized pos-
sibilities. In this way, music itself enacts Agamben’s philosophical vision: sound does not
reach a deﬁnitive culmination, instead unfolding as an ongoing inquiry into its own latent
potentials [5].
2.1.2.2
Embodied Experience and Timbral Immersion
Thus, techno seems to be deﬁned by two main components. Firstly, an emphasis on timbre,
which heightens its non-linear character and shifts the focus from harmonic or melodic
progression to nuanced sonic textures.
Drawing on Pierre Schaeffer’s concept of objet
sonore [282], techno-composers treat raw sound itself as malleable material, manipulated
through ﬁlters, digital synthesis, and audio processing2. As music bypasses traditional
harmonic narrative, the timbre becomes the main vehicle for creative expression, often
2 Rrose’s track Waterfall for instance exempliﬁes this approach to techno. It can be listen here: https://ninon-
io.github.io/research/manuscript


<!-- ===== page 45 ===== -->

24
from creativity to instrumentality
enveloping listeners in thick, layered atmospheres [262]. This emphasis on timbre, coupled
with repetitive patterns, engenders what Reynolds labels hyperstasis, a state in which time
appears suspended and the listener remains immersed in an eternal present.
This immersion is not conﬁned to the auditory realm. In clubs - epitomized by the
mythical Berghain3 in Berlin - the techno bass frequencies resonate through the ﬂoors,
walls, and bodies of the crowd: the music there is really felt, not just heard, with powerful
and adequate sound systems. Sound and touch are combined and become one, resulting
in an overtly haptic experience that transforms music into a kind of physical force transcend-
ing auditory perception. For Deleuze and Guattari, the body becomes a ’desiring machine’
intricately implicated with the vibrations of sound [103]; through repeated beats and lay-
ered synthesizer textures, the boundary between the sound source and the listener begins
to dissolve. Expanding on this notion, Deleuze and Guattari argue that the body is tra-
versed by ﬂows of intensities: sensory, emotional, and energetic, rather than being a ﬁxed
and stable entity. Their concept of a ’body without organs’ (BwO) designates a dynamic
plane of intensities, sometimes likened to an ’egg’, in which the usual organization of the
body is temporarily undone. In a techno context, relentless pulsation becomes a territory
that anchors dancers in a collective rhythm, while microvariations in texture and timbre
directly affect the ’molecular’ dimension of the body. The incessant bass throb and the
shifting sonic details seem to erode the boundaries of subjective identity, dissolving listen-
ers into a continuum of sensations that is simultaneously infra-subjective and paradoxically
cosmic in scope. The trance or ecstatic sensation reported by many techno enthusiasts may
stem precisely from this dissolution of the conventional self into a pulsating realm of in-
tensities, which Deleuze and Guattari describe as the desiring machine at work, where
emotion, physicality, and the collective sonic environment all interpenetrate. Kodwo Es-
hun similarly describes this phenomenon as a ’rhythmic cyborgism,’ wherein the dance
ﬂoor experience melds human corporeality with the machinic logic of the sequencer [98].
Yet this dissolution is not simply an abstraction; rather, it resonates on a deeply primor-
dial level, reactivating an experience inscribed in the earliest stages of human existence.
The conditions of the club environment - darkness, heat, the saturation of the body in
rhythmic pulsation - bear an uncanny resemblance to the intrauterine state, where the
fetus, submerged in amniotic ﬂuid, encounters the world primarily through sound and
vibration. The Beats Per Minute (BPM) of techno, typically ranging between 120 and 150
BPM, closely mirrors the fetal heartbeat, which, in the absence of visual and tactile input,
structures the ﬁrst perceptual experiences of temporal rhythm. Psychotherapist Valérie
Salvy has drawn parallels between the Berghain experience and this prenatal condition,
emphasizing how the sonic immersion in the club reproduces a mode of being where time
is measured not by external chronology but by the organic pulsation of life itself. In this
sense, the dissolution of subjectivity on the dance ﬂoor is not merely a loss but a return -
an ontological regression that does not annihilate the self but instead suspends its habitual
structuring, allowing dancers to inhabit a mode of existence that is at once archaic and
hyper-contemporary.
The embodied dimension of techno is also susceptible to broader anthropological inter-
pretations. Victor Turner’s concept of communitas articulates the sense of collective limi-
nality experienced by individuals who, freed from conventional social roles, coalesce into
a transient community [314]. In clubs and festivals, the repetitive pulse of techno and the
penetrating bass lines facilitate the dissolution of personal identity into a communal rhythm,
allowing dancers to inhabit a space of mutual recognition that transcends typical hierar-
chies [271]. Within this environment, the collective effervescence of the dance ﬂoor not
3 https://www.berghain.berlin/en/


<!-- ===== page 46 ===== -->

2.1 musical creativity: from electronic pioneers to the digital age
25
only fosters communal bonding but provides an avenue for emotional release and identity
experimentation.
2.1.2.3
Techno as Philosophical and Social Mirror
While the early avant-garde of electronic music strove for absolute creative freedom by
annihilating tonal reference points, techno reintroduces structure through rhythmic loops,
though it does so in a way that critiques the very societal constructs it mirrors. Mark
Fisher’s [106] posits that repetitive machine-like techno frameworks parallel the mech-
anized routines of late capitalist societies, where daily grind and industrial landscapes
engender alienation.
Detroit, the birthplace of techno (in its traditional term), stands
as a vivid symbol of this interplay. Once a thriving automotive hub, it became a post-
industrial frontier of abandoned factories and economic hardship. Amid these conditions,
the Belleville Three (Juan Atkins, Derrick May, Kevin Saunderson) pioneered a form of
electronic music that both absorbed and reﬂected the industrial atmosphere of the city
and post-Fordist tensions.
Bernard Stiegler’s work on technics and time [307] provides a broader framework to un-
derstand how technology shapes human temporality and memory, albeit his main focus
lies in exploring how socio-technical changes restructure our experience of the future.
Rather than suggesting that techno causes new temporal modes outright, one could say,
more in line with Stiegler, that techno captures and reﬂects contemporary transformations
in socio-technological life. Indeed, as with the punk ’no future’ ethos that Stiegler evokes
[307, Chap. 1.], techno’s looping aesthetic may express a greater emphasis on the present,
avoiding the tension-resolution arcs of classical music that suggest future-directed expec-
tation. The result is a paradoxical temporal experience: repetitive loops project a sense
of stasis or a perpetual ’now’, even as they generate a driving momentum that seems
to accelerate time. This duality - a presence replete with micro-variations, yet lacking a
clear trajectory - resonates with broader post-industrial realities, wherein social systems
perpetually reinvent themselves in the absence of a stable forward horizon.
Bernard Stiegler’s notion of technics and time [307] adds another dimension: repeti-
tive loops in techno can distort or reshape temporal perception, momentarily collapsing
the distance between the past, present, and future.
Stiegler examines how technology
reshapes human experience temporally and through memory, structuring perception in
ways that inﬂuence how time is lived and felt. Techno’s repetitive loops and mechanical
beats exemplify this dynamic, offering a temporal experience where time both stands still
and accelerates. The recurring patterns of the music create a sense of both stagnation
and motion, forging a paradoxical engagement with time that feels at once liberating and
conﬁning. This interplay between motion and stillness, between repetition and novelty,
mirrors Stiegler’s broader insights on the technological mediation of human temporality,
highlighting techno as a process and product of emergent possibilities constrained by its
looping framework.
Beyond its temporal inﬂections, techno also operates as a site of emotional and collective
immersion. Robin [271] explores how the relentless rhythmic cycles of techno foster a
state of heightened intensity, where individuality dissolves into the collective pulsation
of the dance ﬂoor. This oscillation between connection and alienation reﬂects a broader
condition of technologically mediated experience. On the one hand, the dancer’s surrender
to repetitive rhythms can feel like a loss of agency, as the uniform pulse absorbs individual
identity. On the other, it enables a profound sense of communal transcendence, offering a
temporary yet powerful escape from the rigid structures of modern life.


<!-- ===== page 47 ===== -->

26
from creativity to instrumentality
Robin even draws a comparison between techno music and ancient Bacchanalian rituals,
which transcend social boundaries through dance, rhythm, and collective ecstasy [271].
He relates this to Michel Foucault’s concept of heterotopia [109], which clariﬁes how spaces
such as Berghain function as ’other places’ where normative social roles and conventions
are renegotiated or suspended. Freed from mundane constraints, dancers can explore alter-
native forms of social interaction, identity expression, and collective embodiment. Techno
thus emerges as an artistic practice embedded in a broader social critique, one that subverts
dominant capitalist routines even while reproducing certain machinic aesthetics.
Taken together, the aesthetic and structural qualities of techno reveal deep philosophical
tensions. The tension between freedom and repetition suggests a dialectical relationship
with its avant-garde predecessors, while the rich timbral and bodily dimensions point to
a new form of creativity grounded in emergent properties of sound itself and multisen-
sorial experiences. Simultaneously, the genre’s industrial backdrop speaks to a reciprocal
dynamic with technological evolution and socio-economic frameworks, illustrating how
music both shapes and is shaped by the environments from which it originates. Techno
thus embodies a duality: it acts as a mirror to the alienation of contemporary society,
reﬂecting the mechanized routines of late capitalism, while simultaneously serving as a
counterpoint - an arena where shared intensity and collective experience offer the possi-
bility of liberation. This dissolution of individual identity into the rhythm of the collective
creates a space where emotional release and identity experimentation ﬂourish, mediated
by the very technological processes that structure its soundscapes.
Far from merely a
dance-oriented offshoot of electronic music, it serves as a compelling lens for understand-
ing how timbre and repetition can become vehicles of both aesthetic innovation and collec-
tive self-transcendence. In doing so, techno opened the way to broader debates on musical
form, creative agency, and the ways in which technology mediates human experience.
Although techno redeﬁned how music could function within a performance space, it
remained deeply linked with physical and material constraints - hardware synthesizers,
drum machines, and club environments. The transition to digital technologies, however,
introduced an entirely new paradigm: music production became increasingly detached
from the physicality of traditional instruments and performance spaces, shifting toward
more software-based creativity. The digital age not only expanded the possibilities for
composition and distribution, but also reconﬁgured the very notion of artistic authorship
and collaboration.
2.1.3
The Digital Age
From the sweeping rise of personal computing to the ubiquity of smartphones and social
media, the digital age has revolutionized the ways in which individuals produce, share, and
consume creative works. At its core, this transition has been fueled by rapidly advancing
computing power, breakthroughs in AI, and the rise of global networked communication
platforms. Where once artists and innovators were constrained by physical distance, lim-
ited resources, and institutional barriers, they now ﬁnd themselves positioned in a vast
virtual landscape brimming with collaborative possibilities. The ramiﬁcations for art, mu-
sic, design, literature and beyond have been profound, reshaping both the processes and
the philosophical underpinnings of creative practice.


<!-- ===== page 48 ===== -->

2.1 musical creativity: from electronic pioneers to the digital age
27
2.1.3.1
Virtual Rhizome
A deﬁning hallmark of the digital age is its radical expansion of accessibility and reach in
creative endeavors. Novel software tools - ranging from sophisticated audio workstations
to multilayered image editing suites - have democratized artistic production, drastically
reducing the need for expensive equipment or specialized training. While analog meth-
ods once required physical studios, rare materials, or gatekeeper-driven infrastructures
(e.g., publishing houses, record labels, galleries), digital platforms now enable real-time,
borderless exchange. Websites such as SoundCloud4 or Bandcamp5 have become global
stages where creators and audiences intermingle, offering near-instant feedback loops that
accelerate both iterative reﬁnement and collective inspiration.
Crucially, these developments are not mere conveniences, but transformative vectors
reshaping the very nature of art making. Lev Manovich [215], argues that digital technolo-
gies disrupt earlier distinctions between author and audience, fostering a ’hybrid space’
where individuals become both producers and consumers of content. This collapse of tradi-
tional hierarchical roles has prompted a fresh wave of cross-cultural and cross-disciplinary
collaborations. Projects are conceived and executed by dispersed teams that use cloud-
based systems, interactive forums, and social media networks to coordinate tasks, share
ideas, and crowdsource input. Such participatory models ﬁnd resonance in Henry Jenkins’
idea of ’convergence culture’, in which media consumers become active participants in the
shaping, remixing and co-creation of material [168].
Moreover, the digital shift has catalyzed new modes of creative expression that transcend
established categories. The multidisciplinary arts, which integrate music, video, coding,
and performative elements, thrive in virtual spaces where geographic and institutional
barriers recede, amplifying the spirit of experimentation. These hybrid art forms defy
conventional boundaries, revealing a vibrant interplay of aesthetic genres. Philosophically,
this phenomenon recalls the concept of ’rhizome’ by Deleuze and Guattari, in which cre-
ative innovation emerges through a decentralized network of interconnected nodes rather
than through linear progressions [103]. As artists enter collaborative ’rhizomatic’ relation-
ships, the digital sphere becomes an environment that continuously spawns novel ideas
through processes of open-ended communication.
2.1.3.2
AI Emergence: A Glimpse at the Challenge
The most seismic development in the digital age arguably lies in the ascendancy of AI. Ma-
chine learning, natural language processing, and neural networks have, in many respects,
made AI an active collaborator in creative domains previously considered the exclusive
province of human ingenuity. This leap is epitomized by the work of David Cope, whose
’Emily Howell’ software composes music by analyzing vast corpora of existing compo-
sitions and generating new pieces that echo or even synthesize stylistic norms [62]. In
systematically deconstructing the patterns underlying various musical pieces, Cope’s algo-
rithms challenge the assumption that aesthetic intuition must be uniquely human.
The philosophical stakes of attributing creativity to non-human agents have led to an-
imated debates across multiple ﬁelds, from cognitive science to law. On one side, critics
invoke Searle who posits that syntactical manipulation of symbols does not equate to gen-
uine understanding, implying that AI-based composition or design is ultimately devoid
of meaningful intentionality [294]. On the other side, proponents suggest that expanding
our concept of creativity to include machine processes might reveal deeper insights into
4 https://soundcloud.com
5 https://bandcamp.com/


<!-- ===== page 49 ===== -->

28
from creativity to instrumentality
the nature of human innovation itself. Anna Jordanous, for instance, proposes a rigorous
evaluative framework in which systems must demonstrate novelty, value, and surprise to
be considered genuinely creative [170]. When AI-generated works successfully fulﬁll these
criteria, eliciting a similar aesthetic and cognitive involvement as human creations, the on-
tological distinction between ’human-only’ and ’machine-driven’ creativity becomes less
clear.
In the musical arena, these AI contributions challenge long-held beliefs about composers’
authorship and the emotive potential of sound. If, for example, a neural network crafts
a captivating symphony, can it be said to “feel” or “intend” anything similar to the emo-
tional experience of a human composer? Such questions suggest a broader shift in our
cultural understanding of art: while emotional authenticity, autobiographical resonance,
and human intuition remain cherished virtues, the digital age pushes us to contemplate
art outcomes in relation to both human and machine capabilities. As AI systems increas-
ingly surpass human capacities for pattern recognition and data synthesis, the boundary
between the art of the possible and the art of the humanistic becomes porous, forcing us
to re-evaluate the foundational assumptions about creative agency.
2.1.3.3
Future of Creative Ecologies
The rise of AI-centric creative platforms also alters the social and economic structures that
underpin the arts. Digital platforms such as GitHub6 and open-source communities have
accelerated collaborative and iterative development in ﬁelds ranging from generative mu-
sic to visual art. In these environments, coders, artists, and AI models all contribute to
works that are in perpetual ﬂux: updated, remixed, and reﬁned by a ﬂuid network of con-
tributors. As Linda Candy and Ernest Edmonds discuss in their seminal work, computa-
tional systems can function not merely as passive tools but as co-creators, increasing human
creativity and pioneering new forms of artistic expression [47]. Such hybrid partnerships
complicate traditional notions of intellectual property, authorship, and ownership: Who
’owns’ a collaborative piece if the generative models themselves have made substantive,
autonomous contributions?
Philosophical inquiries into authorship, such as Roland Barthes’ provocative ’death
of the author’ thesis, are of renewed urgency in the context of AI-driven collaborations.
Barthes argued that once a text is published, its meanings belong to the interpretive com-
munity rather than to the writer [16]. Extending this logic to machine-generated works, we
might question the primacy of singular authorship in an era where creative labor can be
distributed across human and non-human agents alike. Similarly, Michel Foucault’s ques-
tion ’What is an Author?’ [108] resonates powerfully here: in a world where creativity can
be partially automated, the identity of the “author” becomes more fragmented, diffuse,
and collaborative than ever before. This change not only disrupts entrenched economic
models of copyright, but also reconﬁgures the symbolic value placed on individual genius
and personal expression.
Against this backdrop, ethical considerations arise regarding the shape of future creative
ecologies.
While AI might democratize certain processes, it could also privilege those
who have the resources and technological ﬂuency to harness machine learning algorithms
effectively. Issues of algorithmic bias, data privacy, and socio-economic inequality surface
whenever systems are trained on proprietary datasets or skewed information. Developers
and artists thus confront a dual mandate: push the frontiers of technology-driven creativity
while ensuring that ethical frameworks guide the deployment and ownership of these
6 https://github.com/


<!-- ===== page 50 ===== -->

2.2 shaping musical creativity
29
new tools. The synergy between human imagination and machine computation should
be steered not only by the pursuit of novel outputs but also by the aspiration toward
inclusivity, equity, and responsible innovation.
The digital age has profoundly reshaped both the environment in which artists operate
and the conceptual foundation of creativity itself. Digital tools and global communication
networks offer unprecedented opportunities for collaboration, eroding traditional power
dynamics, and opening new avenues of artistic inquiry. Simultaneously, the advent of AI
has provoked fundamental debates about the nature of authorship, originality, and agency,
challenging longstanding assumptions about the uniquely human quality of creative acts.
As this dissertation explores the ramiﬁcations of these technological shifts, particular em-
phasis will be placed on how AI not only broadens the possibilities for creative expression,
but also compels us to forge new philosophical and ethical frameworks. The blurring of
boundaries between human and machine creativity does not simply threaten established
norms; it revitalizes the inquiry into what it means to create, innovate, and ultimately to
be human.
The fast evolution of musical creativity compels us to take a closer look at the very
concept of creativity itself. If music is no longer bound by the constraints of physical
instruments or even human intuition alone, then what remains at the core of creative
expression? The next section investigates this question by dissecting creativity as a process,
highlighting both its historical conceptualizations and its implications for electronic music
composition today.
2.2
shaping musical creativity
Modern music continues to evolve at the intersection of technological innovation and artis-
tic vision, yet the concept of creativity itself remains surprisingly elusive. How do com-
posers craft genuinely novel works, and to what extent are these inventions shaped by
broader cultural and technological dynamics? Although the historical progression from
early electronic experimentation to digital-age hybridity shows that music-making has
never been a purely individual endeavour, the deeper question persists: What is the fun-
damental nature of creativity, and how does it manifest within electronic music? Ulti-
mately, how does creativity manifest itself in an era where digital expression is becoming
increasingly intangible, and through what mediums can it take shape?
This section addresses these questions by moving beyond the narrower claim that new
sonic possibilities alone deﬁne originality. It ﬁrst investigates the philosophical underpin-
nings of creativity, including the age-old tension between invention and tradition. It then
explores how social contexts, ethical considerations, and broader notions of novelty and
value complicate simple deﬁnitions. The inquiry likewise examines the creative process,
highlighting models that range from linear, stage-based descriptions to cyclical frame-
works that emphasize unpredictable moments of insight and iterative revision. Finally,
it shifts to electronic music composition speciﬁcally, illustrating how material resources,
technologies, and collective practices shape not only the sounds that emerge but also the
conceptual frameworks composers use to judge what counts as innovative or valuable.
Section 2.2.1 begins by tackling the conceptual core of creativity, tracing how scholarly
and philosophical accounts balance the ideals of originality, social signiﬁcance, and ethical
resonance. Subsection 2.2.2 then examines the mechanics of the creative process, ques-
tioning conventional stage-based theories and proposing more nuanced, cyclical views.
Finally, Section 2.2.3 outlines how these perspectives can be adapted for electronic compo-


<!-- ===== page 51 ===== -->

30
from creativity to instrumentality
sition, where production tools, collaborative networks, and cultural trends all interact to
shape compositional outcomes.
2.2.1
What is it ?
Creativity is often heralded as the singular mark of artistic genius, yet its exact meaning
and boundaries prove difﬁcult to pinpoint. Philosophers have long stressed that creativity
cannot be reduced to mere technical skill or random inspiration, raising a fundamental
tension: is it primarily the production of something novel, or must it also carry a certain
measure of worth? This section investigates how creativity transcends straightforward
deﬁnitions of originality by interweaving factors such as social validation, moral consider-
ations, and the unpredictable nature of insight.
2.2.1.1
The Core: Novelty and Originality
Creativity, with its complex and abstract nature, often slips through our ﬁngers when
we try to pin it down. The term ’creative’ can be applied to three different entities: a
person, a process, or a product, often reﬂecting the ingenuity of the originator. Identifying
the fundamental subject to which the concept of creativity is applied is challenging. Its
elusive nature makes it difﬁcult to delineate clearly from related notions such as originality,
genius, imagination, and talent. Its dynamic character invites continual reﬂection and
reevaluation, underscoring the nuanced understanding required to fully grasp its scope.
One of the earliest and most globally accepted deﬁnitions of creativity originates from
Immanuel Kant. In his "Critique of Judgment" [173, (§46)], Kant deﬁnes genius as the
capacity to produce works that are both original and exemplary. This foundational concept
signiﬁcantly inﬂuenced the Romantic Era’s approach to art and thought, emphasizing the
emotional depth and individual creative spirit of artists celebrated for transcending con-
ventional norms. Consequently, originality is often seen as a fundamental component of
creativity. Typically equated with novelty, originality requires that an idea or product be
not only unusual or unique but also a departure from established knowledge, advanc-
ing into new territories and forging connections between present and future possibilities.
Without this element of newness and uncertainty, creations may be perceived as mere
extensions of existing forms, lacking the essence of true creativity.
Margaret Boden expands on different types of novelty - "psychologically creative" (P-
creative) and "historically creative" (H-creative) [30].
This distinction emphasizes that
while something may be new to the individual (P-creative), it may not necessarily be
new to humanity (H-creative). Each category highlights a distinct aspect of novelty, af-
ﬁrming that creativity must always exhibit some form of psychological novelty, though
not necessarily historical novelty. Building on this framework, Maria Kronfeldner deepens
the discussion by shifting the focus from novelty alone to the underlying causal process of
creativity [191]. According to her, it is insufﬁcient for a work to simply differ from the
norm; its creation must entail a process that showcases originality, where the outcome is
not merely a reproduction but something distinctly novel in its conception.
2.2.1.2
Value and Relevance of Creative Outputs
Critiques of conventional deﬁnitions of creativity, such as those put forward by Teresa Am-
abile [10], argue that an exclusive focus on originality and novelty overlooks the broader
scope of creativity. These critiques emphasize the importance of incorporating value and


<!-- ===== page 52 ===== -->

2.2 shaping musical creativity
31
relevance into our understanding. For an endeavour to be genuinely creative, it must not
only introduce something novel but also resonate with relevance and provide discernible
value. This perspective aligns with Robert Sternberg and Todd Lubart’s deﬁnition of cre-
ativity as the ability to produce work that is both novel and appropriate [306]. Building
on this, Cattell, Butcher, and Heinelt introduced terms such as pseudocreativity and qua-
sicreativity [275] to describe outputs that, despite their novelty, lack substantial worth or
effectiveness, highlighting the need for meaningful impact.
Historical perspectives, such as Josiah Royce’s insights, [273] emphasize "valuable in-
ventiveness" in blending traditional habits with novel stimuli. Similarly, Arthur Koestler’s
theory of bisociation [186] describes creativity as the intersection of two previously un-
related frames of reference. Unlike associative thinking, which connects ideas within the
same conceptual framework, bisociation occurs when a person links elements from distinct
domains, leading to unexpected insights. His model suggests that creative breakthroughs
often emerge when contrasting perspectives or knowledge systems are brought together
in a way that produces novel and valuable outcomes.
The manifestation of creativity across different domains is further explored through
Howard Gardner’s theory of multiple intelligences [117], which posits that intelligence is
not a single, uniﬁed cognitive ability but rather a collection of distinct modalities through
which individuals process information and solve problems.7 Gardner’s framework under-
scores that creativity is not a monolithic trait, but rather manifests differently depending
on the type of intelligence that an individual excels at.
Expanding on the social aspects of creativity, Mihaly Csikszentmihalyi’s systems model
[pp. 51-54.][69] provides a framework for understanding how creative work gains recog-
nition and value. According to this model, creativity is not an isolated act but emerges
through the interaction of three key components: (1) the individual, who generates an
idea or artifact; (2) the domain, which represents the existing knowledge and conventions
within a particular ﬁeld (e.g., music, science, or literature); and (3) the ﬁeld, composed
of experts or gatekeepers (such as critics, curators, or scholars) who evaluate and legit-
imize creative contributions. Whether an idea is deemed creative depends not only on its
intrinsic qualities but also on its acceptance and validation by this broader system. This
model also suggests that creativity is inherently embedded in social contexts, meaning
that moral judgments about creativity are also socially constructed. What is considered
"valuable" or "ethical" creativity is not absolute but shaped by collective evaluation within
a given society and historical moment. For example, a technological breakthrough may be
celebrated in one context but condemned in another if its applications are deemed harm-
ful. This perspective reinforces the idea that creativity’s meaning and impact cannot be
assessed in isolation but must be understood through the interplay of individual ingenuity,
disciplinary norms, and societal values.
This moral dimensions of creativity introduce another layer of complexity. Discussions
on dark creativity [65] challenge the assumption that all creative outputs must be morally
positive, raising the question of whether creativity should be deﬁned solely by its novelty
and effectiveness or whether ethical considerations should be integral to its assessment.
Some argue that creativity can be considered instrumentally valuable even when used
for unethical purposes - for instance, sophisticated cybercrime techniques or manipulative
propaganda demonstrate high levels of creativity while serving morally questionable ends.
7 Gardner originally identiﬁed seven types of intelligence, later expanding the model to include additional cat-
egories. These include: linguistic intelligence, logical-mathematical intelligence, musical intelligence, bodily-
kinesthetic intelligence, spatial intelligence, interpersonal intelligence, intrapersonal intelligence, naturalistic
intelligence (added later)


<!-- ===== page 53 ===== -->

32
from creativity to instrumentality
2.2.1.3
Surprise and Spontaneity
Traditionally, creativity has been deﬁned as the fusion of novelty and utility. However,
many scholars argue that these criteria are too restrictive. Boden, for instance, empha-
sizes that genuine creativity hinges on the ability to change perspectives by introducing
something unforeseen. She asserts that creativity involves generating ideas or artifacts
that are new, surprising, and valuable [31, Chap. 2.]. This element of surprise challenges
our current understanding, prompting us to reconsider our assumptions in light of new
discoveries. By incorporating surprise and spontaneity, we gain a more comprehensive
understanding of creativity, recognizing how unexpected insights can lead to profound
shifts in knowledge and perception. Spontaneity, in parallel, is essential for fueling those
moments of insight that no amount of deliberate planning can fully anticipate. Maria Kro-
nfeldner believes that spontaneity in idea generation is crucial for creative breakthroughs
[191]. If the ﬁnal outcome of a project could be precisely envisioned from the start, she
argues, we would miss out on the true sense of discovery. In a similar vein, Berys Gaut
suggests that when people engage in creative activities without tightly controlled planning,
they enable the emergence of unexpected paths and solutions [118].
These ideas echo longstanding philosophical traditions: Plato’s notion of divine madness
in the Phaedrus treats creativity as a kind of inspired fervor [61], while Kant credits artis-
tic genius to the spontaneous ’free play’ of imagination of the mind, unencumbered by
predeﬁned rules [173]. Bergson’s élan vital captures a similar dynamic essence, portray-
ing creativity as a vital force that propels life forward [25]. Nietzsche likewise highlights
the power of creativity to disrupt and transcend established norms, setting the stage for
entirely new ways of thinking [233].
A common thread linking these discussions of surprise and spontaneity is unpredictabil-
ity. Departing from ingrained expectations frees the creator to uncover alternative per-
spectives and solutions, yet surprise typically emerges from external stimuli, while spon-
taneity springs from an internal readiness to deviate from predictable paths. Although
spontaneity is often celebrated, it is not without critique. Edward de Bono’s theory of
lateral thinking advocates a more structured approach, demonstrating that non-traditional
yet purposeful strategies can systematically generate inventive solutions [74]. The concept
of ’effective surprise’ by Jerome Bruner further reﬁnes this view, asserting that creative
surprises must carry meaning and resonance rather than serving as mere novelty [40].
Against this backdrop, John Dewey’s pragmatist outlook in Art as Experience conceptual-
izes creativity as a natural outcome of human interaction with the environment, revealing
that spontaneity is a response to real-world challenges rather than a mystical gift [81].
The broader acceptance of creativity as a widespread capacity in the modern period
ﬁnds further support in contemporary work, including Csikszentmihalyi’s concept of
’ﬂow’, where deep focus and intrinsic reward often pave the way for unplanned insights
that are hallmarks of the creative process [68]. Taken together, these perspectives illustrate
that while originality and effectiveness remain vital to creative work, surprise and spon-
taneity are indispensable ingredients: they introduce the unpredictable sparks and liberate
creators from rigid expectations, thereby expanding the boundaries of what is possible.
The philosophical inquiry into creativity reveals a multilayered concept shaped by en-
twined elements of novelty, relevance, and societal validation. Novelty lies at the core
of creativity, yet it cannot stand alone without some form of worth - moral, cultural, or
practical - to ensure genuine signiﬁcance. Equally important is the crucial role of unpre-
dictability: sudden, revelatory insights frequently open avenues that mere planning cannot
foresee. While these components may appear disparate, they illustrate a broader dynamic


<!-- ===== page 54 ===== -->

2.2 shaping musical creativity
33
in which creativity is neither reducible to a single trait nor wholly ineffable. Instead, it
appears to be an evolving dialogue between the innovative impulse and the frameworks
that confer signiﬁcance upon the unexpected.
This perspective helps refute overly romantic accounts of genius by situating creativity
within a complex interaction of personal predispositions, external inﬂuences, and moral
stakes. Yet, we still face the same question: how do these nuanced elements translate
into the day-to-day processes through which creative ideas are formed and reﬁned? The
following section (2.2.2) tackles this issue by examining classical and contemporary models
of the creative process, focusing on how ideas emerge, develop, and eventually become
recognized as innovative contributions.
2.2.2
The Creative Process
If creativity involves more than the spontaneous appearance of brilliant ideas, how pre-
cisely do such ideas take shape over time? Traditional accounts frequently suggest a lin-
ear progression, from preparation to the eventual ’eureka’ moment, yet empirical and
philosophical critiques alike point to a more complex and recursive reality. This section
examines how diverse models of the creative process illuminate crucial aspects of idea
generation and reﬁnement, while also exposing the limitations of frameworks that fail to
capture real-world complexities.
The discussion begins with traditional models, outlining how stage-based approaches
emerged from the introspections of mathematicians and early psychologists, who iden-
tiﬁed distinct moments such as incubation and illumination. Then it contrasts these linear
schemas with cyclical models, demonstrating that many practitioners and scholars now em-
phasize iterative feedback loops and the constant reshaping of partial insights. Finally, we
take a closer look at how preparation, incubation, illumination, and veriﬁcation function
in tandem, highlighting both the strengths and the oversights of this popular four-stage
structure. Through these analyses, we aim to provide a deeper reﬂection on how real
creative work often refuses neat categorization.
2.2.2.1
Traditional Models
Creativity is increasingly understood as a naturally occurring phenomenon rather than a
gift bestowed by higher powers, marking a decisive move away from the Platonic notion of
divine inspiration. Instead of being ’breathed into’ human minds by the gods, creativity is
now seen to arise from ordinary, if often complex, cognitive processes. This contemporary
stance invites key questions about the mental operations involved: How do new ideas
surface? How do individuals form new conceptual categories based on what they perceive?
And through what mechanisms do these perceptions transform into innovative results?
While the formation of new concepts can count as creative, many of the most compelling
expressions of creativity go well beyond straightforward conceptual generation. Recogniz-
ing that “the creative process” is not a monolithic entity but rather an amalgamation of
multiple interlocking stages clariﬁes why creativity can manifest itself in such diverse
forms. Over the past century, philosophers and psychologists have advanced two contrast-
ing views on the creative process. Idealist theorists maintain that once an idea is fully
formed in the mind, the creative process is essentially complete, regardless of whether the


<!-- ===== page 55 ===== -->

34
from creativity to instrumentality
idea is ultimately carried out. The so-called “Croce-Collingwood” theory,8 often linked to
this viewpoint, stresses that creativity is fundamentally a mental event [280].
Opposing them are ‘Action’ theorists, who argue that real-time interactions with mate-
rials, along with the ongoing demands of a project, play a pivotal role in creativity. In
their view, the best ideas often arise only after the creative work has begun, necessitating
continual revision and adjustment. This more dynamic and iterative understanding of
the creative process aligns closely with contemporary thinking, which underscores how
creation evolves in tandem with real-world practice.
A number of stage-based models have sought to capture these nuances. One of the
most prominent is drawn from the reﬂections of the mathematician Henri Poincaré on
his own breakthroughs, which suggested that creativity unfolds in four phases: prepara-
tion, incubation, illumination, and veriﬁcation [252]. Preparation entails deliberate effort and
problem-solving with established methods; incubation involves temporarily putting aside
the problem, allowing the subconscious mind to work behind the scenes; illumination de-
scribes the sudden burst of clarity or insight; and veriﬁcation is where the validity of that
insight is tested and reﬁned.
Graham Wallas, inﬂuenced by Poincaré, proposed a similar model that moves through
the same four stages, but places an added emphasis on the unconscious thought processes
that characterize the incubation period [321]. Wallas’ framework, which merges conscious
effort with subconscious reﬂection, has greatly informed later research on creativity, high-
lighting how non-conscious processing can yield unexpected answers. Figure 1 illustrates
these stages, and they are revisited in more detail in 2.2.2.3.
Preparation
Incubation
Illumination
Verification
Figure 1: Traditional Model of the Creative Process from Wallas [280].
Further reﬁning these ideas, the Geneplore model condenses creativity into two primary
steps: generation (forming initial ideas) and exploration (elaborating and reﬁning them)
[105]. This distinction resembles the scientiﬁc concepts of ’discovery’ (when ideas are ﬁrst
conceived) and ’justiﬁcation’ (when those ideas are tested and expanded). Psychologists
often invoke a similar four-stage progression: preparation, incubation, insight, and veriﬁ-
cation - mirroring Wallas’ approach [280]. During preparation, individuals gather informa-
tion and immerse themselves in related areas; incubation follows, letting these inputs be
organized and recombined unconsciously. The insight stage is the notorious ’aha’ moment
when a breakthrough crystallizes, and veriﬁcation involves shaping that breakthrough into
a coherent and applicable form.
2.2.2.2
From Linear to Cyclical Models
Although classic stage-based, linear accounts laid essential groundwork, they have since
been largely replaced by cyclical models that more accurately mirror the interactive and
non-linear character of creativity. Today’s perspectives describe the creative process as
involving repetitive interlinked loops of idea generation, critique, revision, and renewed
exploration, inﬂuenced by various motivational and contextual factors [274]. In contrast
8 Named after Benedetto Croce and R.G. Collingwood, who highlighted the mental origins of creativity, empha-
sizing the inward formation of ideas and emotions rather than their tangible execution. Croce portrayed art as
the expression of individual intuition and feeling, beyond purely logical or empirical conﬁnes. Collingwood,
meanwhile, saw art as a means for clarifying and communicating personal experiences and emotions.


<!-- ===== page 56 ===== -->

2.2 shaping musical creativity
35
to a neat progression of discrete steps, this cyclical viewpoint acknowledges the layered
complexity of creativity, the interplay of numerous causal forces, and the essential role of
repeated trial and error.
Criticisms of linear models are centered on their tendency to oversimplify. By suggest-
ing that the creator moves neatly from one phase to the next, these models discount how
real-world creative ventures frequently double back and skip ahead. They also often over-
look external inﬂuences - such as feedback, social context, and environmental constraints
- that vitally shape the work. However, cyclical models are not beyond reproach. Some
argue that imposing any framework on creativity risks reducing the spontaneity and un-
predictability that are its hallmarks. Others wonder whether these iterative models truly
apply across all domains, from the arts to scientiﬁc exploration, or whether different ﬁelds
have distinct patterns of creative activity.
2.2.2.3
Common Steps and Their Meanings
Despite the shift toward nonlinear approaches, the four components originally highlighted
by Wallas remain useful for understanding how creativity unfolds in practice. Below, these
stages are explored in more detail, along with their broader relevance to various creative
ﬁelds.
preparation.
Substantial creative innovation rarely emerges without a deep immer-
sion in a relevant area. Rather than being purely innate, creative achievements are built on
familiarity and expertise gained over years, a notion summarized by John Hayes’ ’ten-year
rule’ [142]. This preparation ensures a broad intellectual foundation and helps creators
identify which boundaries can be stretched. It does not mean that knowledge automat-
ically translates into creativity; rather, it provides a platform from which new lines of
thought can spring forth.
Creative progress is inherently cumulative, building upon prior knowledge and discov-
eries. However, overreliance on existing frameworks can stiﬂe innovation by reinforcing
habitual thinking [301]. A balance must be struck: sufﬁcient domain ﬂuency to identify
and reﬁne new possibilities, but not to the extent that one becomes conﬁned by estab-
lished norms. Weisberg also points out that while creativity typically emerges from what
precedes it, it must also transcend those foundations in signiﬁcant ways [306].
In the realm of electronic music, for example, preparation spans mastery of musical
theory, ear training, and technological proﬁciency. Without this foundation, even novel
ideas risk being underdeveloped or overlooked.
incubation.
The incubation stage is often misunderstood, yet it plays a vital role by
allowing subconscious mental processes to reorganize and combine ideas in unexpected
ways. Poincaré described this as the work of a “subliminal self” [252]. William James
likened it to “a seething cauldron of ideas” [164], an image that vividly captures the rest-
less, unpredictable collisions of thought that occur below the surface of active awareness.
Associationist theories - advanced by Alexander Bain and later by Sarnoff Mednick -
propose that new ideas emerge from the combination of existing concepts in new ways,
particularly during incubation, when the mind is not restricted by immediate tasks [224].
J.P. Guilford’s research on convergent and divergent thinking similarly underscores the
importance of less structured open-ended mental processes to foster innovation [132].
Donald T. Campbell’s Blind Variation and Selective Retention (BVSR) (Blind Variation
and Selective Retention) offers an additional perspective, suggesting that many creative


<!-- ===== page 57 ===== -->

36
from creativity to instrumentality
ideas begin as random, trial-and-error outputs before they are selectively honed [45]. This
element of randomness is partly supported by neuroscience studies on the Default Mode
Network (Default Mode Network (DMN)), which becomes active in a relaxed or daydream-
ing state and spontaneously generates new associations [18].
Capturing incubation in a laboratory or research setting is notoriously difﬁcult, given its
elusive and unpredictable character. Insights can surface at seemingly random intervals:
during a leisurely walk, in the shower, or while preoccupied with an unrelated task. How-
ever, some thinkers have attempted to harness this uncertainty by deliberately inducing
near-sleep or trance-like states to court ﬂashes of insight. Thomas Edison and Salvador
Dalí famously used “micro-naps,” holding an object that would fall and wake them the
moment they drifted off, thus savouring the brief cognitive window between wakefulness
and sleep [188].
illumination.
Illumination is where all that hidden work surface dramatically as a
direct insight -sometimes described as the ’eureka’ moment - where the solution or concept
emerges in clear focus. Gestalt psychologists, notably Max Wertheimer, examined these
sudden leaps of understanding in terms of perceiving new structures or patterns [331]. The
reorganization of mental elements enables people to tackle problems from novel angles,
effectively leaving behind rigid assumptions.
This revelatory experience often feels effortless, surfacing with a rush of certainty and
creative energy. Although the moment of insight seems immediate, it is, in most cases, the
culmination of extensive unconscious and conscious effort.
verification.
A ﬁnal myth worth dispelling is that recognized innovators produce
only world-changing concepts. In truth, great minds arrive at countless ﬂawed or mediocre
ideas, and collaborative input is almost always essential for reﬁnement. Veriﬁcation, there-
fore, is the stage in which people assess the practicality, originality and relevance of an
idea, using domain-speciﬁc knowledge to decide whether the idea has genuine merit or
needs further adjustment.
Keith Sawyer’s ’productivity theory’ contends that the success rate of creativity increases
with the total volume of ideas generated [280], a view supported by Dean Simonton’s
historiometric ﬁndings showing a strong correlation between proliﬁc output and notable
achievements [301]. Many “eureka” moments do not withstand rigorous scrutiny, making
this ﬁltering phase indispensable.
Once an idea survives evaluation, it undergoes elaboration, during which raw insights
are shaped into workable products, be they mathematical proofs, artistic works, or musical
compositions. In fact, externalizing ideas is critical as it allows creators to ofﬂoad cognitive
demands onto sketches, prototypes, recordings, or other tangible media.
This exploration of creativity as process reveals vital tensions and convergences: classi-
cal stage-based theories shed light on how curiosity, incubation, and revelation manifest,
yet they rarely capture the iterative spirals of real-world creative pursuits. The cyclical
approach, on the other hand, underscores how a spark of insight can emerge from trial, er-
ror, and the recombination of ideas in contexts ranging from scientiﬁc discovery to artistic
composition.
Yet these theoretical models remain somewhat abstract unless applied to concrete do-
mains. Contemporary electronic music composition requires cognitive ﬂexibility and im-
mersion but also involves technology as both constraint and catalyst. How do these tech-
nological factors shape each stage of idea generation and reﬁnement? And in what ways
do they introduce new conceptual and philosophical concerns about authorship, collab-


<!-- ===== page 58 ===== -->

2.2 shaping musical creativity
37
oration, and tool-mediated innovation?
The next section (2.2.3) tackles these inquiries,
adapting established models to the unique realities of electronic music and illuminating
how the technological environment both enhances and complicates creative practice.
2.2.3
Adaptation for Electronic Music Composition
Electronic music composition occupies a unique niche at the juncture of artistic expres-
sion and technical innovation.
Rather than relying on acoustic instruments and long-
established notation systems, composers in this domain harness synthesizers, Digital Au-
dio Workstations (DAW) software, and advanced signal processing methods to forge novel
sonic landscapes. This technological dimension profoundly reshapes the creative process:
composers must not only grapple with traditional concerns such as form, structure, and
thematic development, but they also assume the role of sound designers, experimenting
with raw audio material and expanding what is sonically possible.
However, standard frameworks for understanding creativity, whether linear or cyclical,
often prove insufﬁcient in capturing the rich interplay between human ingenuity and so-
phisticated tools that typiﬁes electronic music. Many existing models foreground cognitive
and motivational elements without fully accounting for the role of technology as both a
constraint and a catalyst. In electronic music, every sonic alteration, sample manipulation,
or effect routing can spark new directions, reinforcing the notion that creative processes
are deeply linked with the material and digital resources at hand.
In examining how these insights might connect with broader theoretical perspectives, it
is helpful to consider the work of Gisèle Brelet, who explored the poetics underlying musi-
cal creation. Brelet argued that at the heart of any musical work lies an aesthetic imperative
that orients the composer’s choices to speciﬁc forms [37]. She distinguished between two
creative attitudes: an empiricist approach, characterized by hands-on exploration of the
raw sonic material, and a formalist approach, which prioritizes the deliberate shaping and
structuring of that material. In particular, Brelet believed that these dual modes ultimately
converge in a unifying dialogue between matter and form, underscoring that music “lives
and grows according to its own momentum.” [114] She further suggested that once the cre-
ative impulse of a composer becomes active, it soon becomes channeled into a structural
constraint framework. For Brelet, art is ultimately ’form’, possessing its own vitality apart
from the personal or expressive concerns of individual artists.
With this duality of empiricism and formalism in mind, we can see why systems theo-
ries of creativity, such as Teresa Amabile’s Componential Model (see 2.2.3.1), offer valuable
starting point for conceptualizing electronic music composition. The framework of Ama-
bile weaves together cognitive, motivational and contextual elements, all of which are
crucial for understanding creative endeavors. However, in the case of electronic music,
additional layers emerge; the most important being the synergy between the composer
and the ever-evolving technological tools (see 2.2.3.2). Recognizing this synergy, we adapt
Amabile’s concepts to propose a model speciﬁcally tuned to electronic music (see 2.2.3.3).
Here, the phase Response Generation becomes pivotal, as it involves the iterative creation
of musical ideas, the design of sonic textures, and the testing of new production tech-
niques. This focus not only highlights the complex processes through which composers
produce their works but also offers a foundation for devising next-generation instruments
that enhance and expand upon this creative potential. Our goal is both theoretical and
practical: to reﬁne existing creativity models so that they reﬂect the day-to-day realities
of electronic composers, and to offer concrete insights that could shape the tools enabling
future musical expression.


<!-- ===== page 59 ===== -->

38
from creativity to instrumentality
2.2.3.1
Systems Theory and Amabile’s Componential Model
Teresa Amabile’s Componential Theory of Creativity [9, 10] is notable among systems-oriented
frameworks for its comprehensive view of how cognitive skills, motivational forces, and
social contexts converge to produce creative work. This multifactor perspective aligns well
with the practice of electronic music, where technological evolution, community feedback,
and personal expertise often blend during the creative process.
The Amabile model posits that creativity emerges from the integration of three personal
components - domain-relevant skills, creativity-relevant processes, and task motivation - along-
side one external component, social environment [9, 10]. These components, illustrated in
Figure 2, offer a structured way to examine both internal and external elements that shape
artistic innovation.
Building Up
and/or
Reactivating
Store of
Relevant
Information
and Response
Search
Memory and
Immediate
Environment
to Generate
Response
Possibility
Test Response
Possibility
Against
Factual
Knowledge
and Other
Criteria
Internal
Stimulus
External
Stimulus
End
End
Return to 
1, 2, 3 or 4
Attainment of Goal
(Success)
No Reasonable 
Response Possibility
Generated (Failure)
Some Progress
 Toward Goal
Task Motivation
Domain-Relevant
Skill
Creativity- Relevant
Processes
OR
1.
Problem or Task
Identification
2.
Preparation

3.
Response
Generation
4.
Validation &
Communication
5.
Outcome
Increase or Decrease
Social
Environment
Figure 2: Amabile’s componential theory of creativity [9]. Broken lines indicate the inﬂuence of par-
ticular factors on others; the thick green arrows reﬂect the principal steps in the creative
process. Only primary inﬂuences are represented.
Domain-Relevant Skills. The knowledge and technical competencies required to work ef-
fectively in a particular ﬁeld. In electronic music, these skills gather formal music theory,
proﬁciency in synthesis and sampling, programming know-how, and an understanding
of diverse genres. Because the discipline is so ﬂuid - incorporating everything from spec-
tral manipulation to algorithmic composition - musicians must frequently update their
domain-speciﬁc abilities to exploit emerging technologies.
Creativity-Relevant Processes. Cognitive and personality traits that promote new thinking,
such as openness to experimentation, tolerance for ambiguity, and the ability to take risks.
In electronic composition, these traits manifest themselves in the willingness to push sonic
boundaries, explore unconventional workﬂows, or question standard practices in produc-
tion and performance. This exploratory mindset is often what sets groundbreaking com-
positions apart from routine ones.
Task Motivation. The intrinsic drive that motivates people to engage in an activity for its
inherent enjoyment or challenge, rather than for external rewards. Intrinsic motivation is
particularly pivotal in electronic music, where a single track can involve extensive sound
design, meticulous editing, and iterative testing. Passion for the craft often sustains the
composer through the technical hurdles and lengthy revision cycles that characterize this
domain.


<!-- ===== page 60 ===== -->

2.2 shaping musical creativity
39
Social Environment. the external conditions and the cultural environment surrounding the
creative individual.
In electronic music, the social environment can take many forms,
including online communities, local performance scenes, and collaborative networks that
share techniques, feedback, and technological developments. Supportive social structures,
ranging from coproduction sessions to workshops, are known to spur innovation, while
unsupportive or overly judgmental environments can hamper creative exploration.
The framework of Amabile is especially relevant to the composition of electronic music.
First, the heuristic nature of the tasks of electronic music (such as creating a new sound or
developing an unconventional beat pattern) ﬁts well with the model’s emphasis on open-
ended problem solving. Second, electronic music workﬂows typically involve rapid cycles
of trial, error, and iteration, aligning with the theory’s notion that creativity arises from
multiple components working in concert rather than from a single ﬂash of inspiration.
Third, the social environment dimension speaks directly to the vibrant communities that
shape electronic music culture. Given the democratizing power of modern production
tools, composers often rely on shared resources, such as online tutorial platforms, plugin
forums, or sample libraries, each of which can spark fresh ideas and support advanced
experimentation.
2.2.3.2
Electronic Music Composition Workﬂow
To adapt the Amabile model, we should also take into account the versatile nature of Elec-
tronic music composition, uniting artistic creativity with specialized technological skills. A
typical electronic music workﬂow involves several interlinked phases. Although they often
occur in a ﬂuid and iterative manner, outlining them helps clarify the speciﬁc challenges
and opportunities facing composers in this domain.
sound design and exploration.
Composers begin by sculpting original timbres,
often through a combination of sampling and synthesis. During this phase, the focus is
on free-form experimentation: adjusting oscillator waveforms, tweaking ﬁlter settings, or
layering samples to generate novel textures. This process can spark compositional ideas,
as unexpected sonic discoveries may dictate the direction of an entire piece.
composition and arrangement.
Once a palette of sounds has been established,
composers arrange these elements into coherent musical structures. Working in a DAW
allows nonlinear editing, so that melodies, harmonic layers, and rhythmic motifs can be
ﬂexibly introduced, removed, or rearranged. This iterative approach encourages active re-
ﬁnement, fostering a dialogue between emergent ideas and the evolving musical narrative.
recording and tracking.
When live instruments, vocal performances, or acoustic
elements are incorporated, recording becomes integral to the workﬂow. Capturing perfor-
mances via Musical Instrument Digital Interface (MIDI) controllers or microphones enables
the blending of organic timbres with electronic textures.
This fusion demands skillful
synchronization to ensure that each layer complements the evolving sonic framework.
editing and mixing.
The mixing phase involves meticulous attention to details such
as balancing volumes, applying equalization, and incorporating effects. Here, composers
draw on engineering principles to establish clarity and sonic depth, working to preserve
the artistic vision while optimizing how each track sits within the overall mix. Strategic
manipulation of spatial and dynamic elements can dramatically alter the ﬁnal aesthetic.


<!-- ===== page 61 ===== -->

40
from creativity to instrumentality
mastering.
Mastering adds a ﬁnal layer of polish. By standardizing loudness levels,
reﬁning frequency spectra, and ensuring compatibility across playback systems, the com-
poser secures a consistent listening experience. Mastering thus bridges the gap between
an isolated studio production and the diverse contexts in which audiences will encounter
the music.
distribution and performance.
After mastering, the work is distributed through
digital platforms, live sets, or DJ performances. Composers may also engage with au-
diences and peer communities, collecting feedback that can inform subsequent creative
decisions. This cyclical exchange underscores the ongoing relationship between creators,
technology, and listeners. The emphasis of electronic music on real-time sound manipu-
lation, algorithmic generation, and interactive systems can blur the distinctions between
composing, performing, and producing. This conﬂuence of roles requires a ﬂexible model
of creativity, one that takes into account iterative experimentation and technological me-
diation. Moreover, as new tools and platforms continuously emerge, composers face both
enhanced creative possibilities and an ever-evolving set of technical demands.
The ﬁnal outcome of an electronic music production is inextricably tied to both the
technical infrastructure and the collaborative networks that shape it. On a practical level,
the speciﬁc gear available to the composer can profoundly inﬂuence the sonic qualities of
a piece. At the same time, the breadth of expertise required at each stage underscores
the collective nature of the process. Mastering, for instance, is often entrusted to a sepa-
rate specialist, introducing an interpretive dimension that may profoundly affect the ﬁnal
product. Some composers also rely predominantly on large sample libraries rather than
on generating their own sounds. Such approaches foreground the selection, layering, and
arrangement of existing materials, highlighting a different yet equally valid mode of explo-
ration. It is, in fact, rare for a single individual to oversee every step given the considerable
diversity of proﬁciencies involved. This collaborative context further expands when com-
posers incorporate feedback from live performances, DJ sets, or online platforms, making
electronic music not merely an iterative endeavour, but an inherently interdependent one.
Across this spectrum, electronic music is both shaped by technological resources and
enriched by the expertise of multiple contributors. Against this backdrop, our research
aims to situate the development of a new instrument squarely within this creative process,
clarifying its role, and delineating precisely how it supports and enhances the evolving
practices of electronic music production.
2.2.3.3
Our Model of the Creative Process for Electronic Music
Building upon Amabile’s Componential Model of Creativity, Figure 3 proposes an adapted
framework speciﬁcally tailored to the domain of electronic music composition.
When recontextualizing Amabile’s model, we introduced several modiﬁcations to align
with the distinctive realities of this ﬁeld. First, External Stimulus has been visually de-
emphasized (grayed out) to reﬂect the fact that, although some producers respond to com-
missions or commercial tasks, most are driven by a strong intrinsic motivation: artists are
typically fueled by the thrill of sound experimentation and personal expression—persistence
in the face of technical hurdles stems from an authentic desire to mold new timbres, shapes,
and textures. Even when tasks become laborious (such as ﬁne-grained editing or extended
rendering sessions), a sense of immersion in the creative endeavour, the ﬂow [68], sustains
engagement. In the context of electronic music, this persistence is especially relevant given
the multiplicity of tools and the iterative nature of sound design. Moreover, in the context


<!-- ===== page 62 ===== -->

2.2 shaping musical creativity
41
Building Up and/or Reactivating
Store of Relevant Information and
Response
Search Memory and Immediate
Environment to Generate
Response Possibility
Test Response Possibility
Against Creative Criteria
Internal
Stimulus
External
Stimulus
End
End
Return to
1, 2, 3 or 4
Success
Failure
Some Progress
 Toward Goal
Task Motivation
Domain-Relevant
Skill
Creativity- Relevant
Processes
OR
1.
Task Identification
2.
Preparation
3.
Response Generation
4.
Validation
6.
Outcome
Social
Environment
Feedback Loop
5.
 Communication
Technical Skills
Selecting Instruments
Assembling Libraries...
Sound Design
Recording
Exploration
Composition
&
Arrangement
Edit
Mix
Master
Peer reviews,
Audience Reaction,
Online Communities
Increase or Decrease
Figure 3: Our adaptation of Amabile’s componential theory of creativity [9]. Broken lines indicate
the inﬂuence of particular factors on others; the thick green arrows reﬂect the principal
steps in the creative process.
of electronic music, Step 1 has a particular depth: Amabile’s ’intrinsic motivation princi-
ple of creativity’ becomes evident when composers begin to manipulate new synthesizer
modules or layering experimental audio effects (activities more fully realized in Step 3).
In contrast, extrinsic pressures, such as rigid commercial expectations or highly competitive
scenes, can stiﬂe risk-taking. However, as reﬁned versions of the theory indicate, certain
external motivators (e.g., constructive feedback or research resources) can enhance creative
performance if provided in a supportive, non-controlling manner [10].
Intrinsic motivation remains a driving force.
Second, new technologies play a crucial role in three primary stages of our revised model:
Preparation (Step 2), Response Generation (Step 3), and Validation (Step 4). Electronic com-
posers frequently engage with specialized software, sample libraries, or novel hardware
solutions during these phases, underscoring the technology-intensive nature of the prac-
tice.
Third, we have chosen to split “Validation” and “Communication” to better differentiate
the editing, mixing, and mastering stages from the earlier ’Response Generation’ phase.
Although editing or mixing may sometimes spark new ideas, these processes are primarily
aimed at reﬁning, evaluating, and shaping what has already been created, rather than
generating novel musical material. As mentioned above, it is quite rare - and for some,
not even advisable - for the same person to handle both mixing and mastering. These
two steps require specialized expertise, often distinct equipment, and a specially treated
acoustic environment.
For this reason, the completion of the mixing/editing phase marks a signiﬁcant mile-
stone in the creative process, and preparing a track for mastering necessitates its own val-
idation step. To symbolize this distinction, we deliberately introduce a conceptual bound-
ary (represented by ||) between the Edit/Mix block and the Mastering block.
When


<!-- ===== page 63 ===== -->

42
from creativity to instrumentality
mastering begins, it typically signiﬁes that the response generation phase was at least par-
tially satisfactory, and revisiting earlier steps becomes infrequent. These two ﬁnal stages
demand particular expertise and a highly critical ear, making each of them a distinct valida-
tion process. Rather than exploring new musical directions, they are designed to conﬁrm
that the piece aligns with the artistic vision of the composer and meets professional stan-
dards.
creativity-relevant processes in electronic music.
Electronic music pro-
duction frequently involves exploratory boundary-pushing strategies. As Emmerson and
Landy discuss [89], these approaches expand or redeﬁne the limits of traditional composi-
tion and rely on several creativity-relevant processes.
• Divergent Thinking and Experimentation. Composers often generate multiple solutions
or ideas through open-ended exploration of software, hardware, and recording tech-
niques. This freedom to experiment underlies much of the innovation.
• Risk-Taking. Electronic music composers frequently adopt unconventional or untested
methods, ranging from unusual signal processing chains to novel performance se-
tups, which can lead to unexpectedly original results and groundbreaking or genre-
defying work.
• Tolerance for Ambiguity. Electronic composition can be unpredictable, especially when
layering diverse plug-ins, modular synth patches, or algorithmic processes; therefore,
composers beneﬁt from comfort with uncertain results.
• Iterative Listening and Reﬂexive Practice. Composers use listening as a feedback loop
to reﬁne and transform their works. Each round of editing or re-synthesis can spark
new ideas, leading to iterative cycles of creative development.
social environment.
The electronic music scene thrives on collective networks and
ﬂuid collaborative practices, aligning with observations by Born [32] regarding the social
dimensions of music. In this domain, the social environment involves:
• Collaborations. Working with fellow artists, including co-producers, vocalists, or vi-
sual designers, can shape the aesthetic outcome.
• Community Support. Online forums, social media, and workshops offer spaces for
exchanging ideas, receiving feedback, and staying informed about emerging tech-
nologies.
• Cultural Trends. Attention to evolving genres and styles not only informs creative
decisions, but also builds mutual awareness within the listener and peer community.
These social factors encourage experimentation, providing validation and resources that
can spark ever more inventive solutions.
This research is placed in the Response Generation phase, with particular emphasis on
sound design (highlighted in red in Figure 3). By positioning our instrument in this core part
of the workﬂow, we aim to show how targeted tools can support composers in devising
fresh timbres and textures.
Placing the theories of creativity in dialogue with the everyday practices of electronic
music reveals a domain in which compositional choices and technological affordances are


<!-- ===== page 64 ===== -->

2.3 essence of musical instruments
43
core components. The mastery of domain-relevant skills, an openness to experimenta-
tion, and sustained intrinsic motivation remain crucial, yet the presence of ever-evolving
software and hardware reconﬁgures each step. At the same time, social interactions can
amplify or hinder inventive outcomes.
By reﬁning Amabile’s Componential Model, introducing technology as an active partic-
ipant, and highlighting the iterative nature of creative workﬂows, this adaptation clariﬁes
why electronic music represents such a compelling site for studying creativity in action.
It also underscores how compositional agency, far from resting solely in the composer’s
mind, emerges through ongoing negotiation with both technological and social constraints.
These observations set the stage for the forthcoming examination of AI tools in Section 6,
where questions about authorship, agency, and the ethics of machine-generated material
come to the fore.
The inquiry thus evolves beyond human–technology interactions in
sound design to include the broader and often contentious domain of machine creativity
and its implications for art.
To ground our investigation, we turn to two conceptual perspectives that will inform
both our research and the development of our instrument. First, we explore ontological
distinctions to differentiate tools from instruments, clarifying their respective roles in the
creative process. Second, we adopt a phenomenological approach to examine how composers
engage with these technologies in practice. These frameworks provide a foundation for un-
derstanding the evolving relationship between human creativity and machine assistance.
2.3
essence of musical instruments
Musical instruments embody far more than mere mechanisms for sound generation; they
constitute critical intersections of philosophical inquiry, cultural expression, and embod-
ied cognition. Their signiﬁcance extends beyond functional utility, incorporating profound
symbolic and phenomenological dimensions. This section examines what distinguishes
musical instruments from ordinary tools, explores the instrument as a formative medium
shaping artistic practice and reception, and critically engages the temporal dualities intrin-
sic to musical experience. These conceptual tensions underscore why an instrument is not
simply an object of use, but an active mediator of artistic identity and cultural meaning.
2.3.1
Instrumental Edge: Distinguishing Tools from Instruments
2.3.1.1
Ontological Distinctions: Purpose and Being
A foundational distinction between everyday tools and musical instruments emerges from
their fundamentally divergent purposes. Tools primarily serve practical ends, optimized
for efﬁciency and predictability - hammering a nail exempliﬁes the instrumental logic of
utility. Musical instruments, however, embody expressive and creative objectives, inviting
open-ended experimentation rather than standardized execution. This distinction shapes
their broader perception, culturally positioning instruments as meaningful entities rather
than mere objects. Instruments thus mediate human perceptual and cognitive experiences,
inﬂuencing one’s sense of the environment and identity within it [162]. Furthermore, mu-
sical instruments are often culturally embedded, symbolically resonating with collective
identities, histories, and values, thereby deepening their signiﬁcance beyond functionality
[232].


<!-- ===== page 65 ===== -->

44
from creativity to instrumentality
2.3.1.2
Expressivity: Articulating Artistic Agency
Expressivity critically differentiates instruments from ordinary tools, deﬁning their capac-
ity to mediate between artistic intent and realized interpretation. Unlike tools that produce
consistent and reproducible outcomes, instruments inherently offer interpretative ﬂexibil-
ity, accommodating subtle nuances reﬂective of individual artistic intention, technical ex-
pertise, and emotional expression. For instance, the piano allows performers signiﬁcant
latitude in tonal coloration and emotional nuance, varying dramatically with subtle dif-
ferences in touch and technique [126]. Instruments thus support a dynamic interplay of
intentionality and interpretation, continuously reﬁned through real-time feedback loops.
This iterative, spontaneous process aligns with the reﬂective practice of simultaneous eval-
uation and adjustment known as reﬂection-in-action [289]. Furthermore, instruments facili-
tate deeply immersive experiences, epitomized in the psychological concept of ﬂow, where
practitioners become intensely absorbed in creative activity, transcending distractions and
self-consciousness [67]. Instruments thus not only mediate technique but foster emotional
resonance, embedding artistic action within deeply personal contexts.
Expressivity appears to be more than an aesthetic ﬂourish; it drives the collaborative
relationship between the musician, the instrument, and the audience. To understand this
triad more fully, we next consider how an instrument becomes a genuine extension of self,
involving not only technique but also embodiment and a close cognitive bond between
performer and artifact.
2.3.1.3
Embodiment: Instruments as Extensions of the Artistic Self
The phenomenological depth of musical instruments is further revealed through their ca-
pacity to extend and embody cognitive and physical faculties of performers. In philosoph-
ical terms, this phenomenon exempliﬁes the extended mind hypothesis, wherein external
artifacts integrate seamlessly into cognitive processes, effectively expanding the bound-
aries of mental activity [54]. However, this applies speciﬁcally to artifacts that externalize
mental capacities such as memory, belief, or reasoning. For example, a digital sequencer of-
ﬂoads complex rhythmic structures from working memory, allowing the artist to focus on
expression rather than computation, illustrating how intuitive interfaces enable cognitive
extension.
Instrument design, particularly critical within electronic music, must thus harmonize
human cognitive and physiological constraints with digital processes, actively shaping
artistic practice and expressive possibilities [211]. By reducing cognitive load, intuitive in-
terfaces foster new forms of musical expression, allowing musicians to focus on creativity
rather than navigating technical constraints. Interface design actively deﬁnes the possi-
bilities and limitations of electronic music-making, reinforcing that instruments are not
neutral but co-determine artistic practice.
Mastering an instrument involves developing ﬁne motor skills, muscle memory, and an
intimate understanding of the capabilities and nuances of the instrument. This skill de-
velopment transforms the relationship between the artist and the instrument. As Maurice
Merleau-Ponty discusses in Phenomenology of Perception [226], the instrument becomes in-
tegrated into the musician’s body schema. It is no longer perceived as an external object
but as part of the self, enabling seamless expression of intent.
This embodiment is not only physical, but also emotional and cognitive. The tactile and
auditory feedback of the instrument can elicit emotional responses, both in the performer
and the audience, enhancing the expressive power of the performance. The instrument


<!-- ===== page 66 ===== -->

2.3 essence of musical instruments
45
becomes a medium through which the artist can communicate complex emotional states
and ideas that might be inexpressible only through words.
Furthermore, the concept of "enactive perception" by Alva Noë [235] suggests that per-
ception is a kind of skillful activity. In the context of playing an instrument, the musician
actively engages with the instrument and the environment, perceiving and acting in a
continuous loop that shapes their experience and the resulting music. In contrast, tools
typically do not foster this level of embodiment. Their interfaces are designed for efﬁ-
ciency and practicality, not for facilitating a deep connection or expression. The use of
a tool remains a means to an end, rather than an end in itself, lacking the transformative
potential inherent in the use of an instrument.
Beyond these core distinctions, several other factors further distinguish an instrument
from a tool.
Instruments invite playfulness and exploration; they provide a space for
experimentation without a predetermined outcome, allowing artists to discover new pos-
sibilities and innovate. Tools, on the other hand, are used with speciﬁc goals in mind,
leaving little room for open-ended exploration. Finally, playing with an instrument can be
a transformative experience for both the performer and the audience. The act of creating
music can alter the artist’s state of consciousness and evoke profound emotional responses.
Instruments allow for improvisation and personal interpretation, enabling artists to infuse
their individuality into the performance. This capacity for personalization is a key aspect
of artistic expression.
Having established the unique place of instruments as more than tools, we can now
investigate how these expressions unfold within the larger concept of medium, addressing
the material and technological contexts that shape musical practice.
2.3.2
Notion of Medium
If instruments extend artistic expression beyond mere utility, they do so not only as ’tools
of execution’ but also as mediums that shape creative intent. While a musical instrument
provides the interface for sound production, the medium encloses the broader material or
technological environment through which music is created and perceived. The distinction
is subtle but crucial: an instrument is an active agent in performance, while the medium
deﬁnes the conditions and constraints within which that performance unfolds [211, 223].
This distinction is particularly evident in electronic music, where digital interfaces me-
diate the interaction between the performer and the sound. A violin, for instance, directly
couples human gesture with acoustic resonance, whereas a MIDI controller requires map-
ping and interpretation through software, making the digital medium an integral part of
the artistic process [211]. Instruments provide the means of interaction, but the medium
determines how that interaction is materialized and received.
This section explores how the notion of medium shapes musical creativity, considering
its role in both artistic production and audience perception. In what ways might the medium
impose constraints or afford new creative directions?
How does it inﬂuence both the
physical engagement of the musician and the sonic result experienced by the listener?
2.3.2.1
Understanding Medium in Traditional Art Forms
In traditional art forms, the medium has often been considered a neutral vessel to convey
artistic intent. However, philosophers and theorists have long argued that the medium sig-
niﬁcantly inﬂuences the content and reception of art. Marshall McLuhan famously stated,


<!-- ===== page 67 ===== -->

46
from creativity to instrumentality
"The medium is the message," [223] suggesting that the characteristics of the medium itself
shape the societal and psychological impact of the artwork.
McLuhan’s perspective posits that media are extensions of human senses and faculties,
amplifying and transforming our capabilities. He writes, "All media are extensions of some
human faculty - psychic or physical" [223]. In this view, the medium does not simply
transmit information, but actively alters the scale, pace, and pattern of human affairs.
For example, the invention of the printing press not only facilitated the dissemination of
information but also transformed societal structures by enabling widespread literacy and
the spread of ideas.
This concept is further elaborated by Ralon [259] who interpret McLuhan’s notion of me-
dia as extensions that "amplify or accelerate existing processes," acting as transformative
technologies that deﬁne cultural and cognitive paradigms. According to McLuhan, each
culture and epoch is characterized by its unique media environment, which conditions
its mental paradigms. In visual arts, for instance, the choice of medium, be it oil paints
or bronze, governs possibilities for texture, depth, and emotional resonance. New tech-
nologies not only redeﬁne, but could also diminish or even erase the ’aura’ of an artwork
by detaching it from its unique time and place of origin [23]. Mass reproducibility even
strips traditional works of their singular authenticity, transforming their mode of reception.
Thus, the properties of a medium can dramatically alter the essence and perception of art.
2.3.2.2
Conceptualizing Medium in Contemporary Creative Practices
Contemporary art forms, especially those involving digital technologies, have broadened
traditional deﬁnitions of medium. McLuhan’s assertion that the context itself changes with
each technological shift [223] suggests that new media environments challenge the bound-
aries between creator, artwork, and audience. Ihde’s perspective on how instruments and
technologies modify perception is particularly relevant here: tools are not neutral but fun-
damentally shape the way we engage with and interpret reality [162].
In electronic music, for instance, digital interfaces and software-based instruments foster
novel modes of sound generation and manipulation but may also distance performers from
physical, tactile interaction. Such shifts can enable unprecedented forms of expression
while simultaneously raising questions about the role of embodied performance in music.
2.3.2.3
Reﬂections on the Relationship Between Artist, Medium, and Audience
The triad relationship between artist, medium, and audience is central to discussions in
the philosophy of art and aesthetics, particularly regarding how artistic intent is shaped by
the materials and technologies available, and how audiences engage with works through
various mediations.
Martin Heidegger’s concept of technology as a mode of revealing (aletheia) [146] pro-
vides a broader philosophical lens through which to consider these dynamics. He intro-
duces the notion of enframing (Gestell), describing how technology imposes a particular
ordering of reality, sometimes obscuring more fundamental ways of being. In the context
of music, one could argue that technological mediation simultaneously expands artistic
possibilities while altering how music is experienced and understood.
Walter Benjamin’s concern that mechanical reproduction could dilute the ’aura’ of an
artwork remains relevant here, where music can be easily distributed and modiﬁed [23].
We could ask ourselves how this translates to a contemporary world where listeners can
stream an inﬁnite amount of recorded music. Finally, McLuhan’s observation that ’We
shape our tools and then our tools shape us’ [223] highlights the reciprocal relationship


<!-- ===== page 68 ===== -->

2.3 essence of musical instruments
47
between humans and their instruments or technologies. In music, the chosen medium
constrains or enables certain creative directions, inﬂuencing both what is produced and
how audiences interpret it.
2.3.2.4
Focus on Music and Performance
In music, the medium directly shapes the sound world and the degree of performer/au-
dience interaction. Over the past century, new forms of musical expression have emerged
with the introduction of recording techniques, electronic instruments, and digital produc-
tion tools. Pierre Schaeffer’s musique concrète exempliﬁes how recorded sounds can be
recontextualized to create compositions beyond the scope of traditional instrumentation
and emphasizes the medium’s capacity to transform perceptions of sound [281].
John Cage’s experimental compositions further illustrate the medium’s inﬂuence on cre-
ativity. His famous piece "4’33"" reveals the ambient sounds of the environment as part
of the musical experience [43]. Cage’s exploration questions the deﬁnitions of music and
silence, emphasizing the medium’s role in framing artistic expression. Don Ihde’s concept
of instrumental realism explores how instruments are not just tools but mediators that shape
our interaction with sound [162]. In electronic music, the design of digital interfaces affects
how musicians engage with their instruments, affecting expressivity and the embodiment
of performance.
In electronic music, these mediators include both hardware and software, each provid-
ing distinct constraints and opportunities for creativity. Thor Magnusson points out that
such constraints can actually encourage innovation by giving artists a clear framework for
exploration [211], making them active participants in the creative process.
Meanwhile, the medium through which audiences receive music - live performance,
streaming platforms, or virtual reality - affects their perception and emotional engage-
ment. Digital distribution may broaden access and foster global communities, but it also
prompts debates about artistic authenticity and the commodiﬁcation of music. Are these
developments eroding the unique aura of live performance or creating new forms of com-
munal interaction? Such questions remain central to understanding the complex role of
the medium in shaping artistic and cultural landscapes.
The medium in music is far from neutral. As new technologies continue to transform
creation and reception, artists face novel constraints, opportunities, and ethical dilemmas.
We now turn to another deﬁning aspect of musical experience: the role of time, in both
the extended arc of skill development and the immediate temporal engagement of perfor-
mance.
2.3.3
Duality of Time in Music
Time exerts a profound inﬂuence on the creative process, particularly within music. It
manifests itself along two distinct, yet interrelated axes: the extended temporal arc of artis-
tic growth and the immediate temporal domain of performance, perception, and cognition.
Rather than merely serving as a backdrop against which sound occurs, time constitutes the
fundamental structure of musical experience and expression. Philosophers and theorists
have long emphasized that musical time engages perception, memory, and consciousness
in ways that transcend pure chronology. Across long spans, practice fosters both techni-
cal reﬁnement and the emergence of an individual artistic voice; in the ﬂeeting present,
instantaneous feedback and responsiveness enable a performer to enter a state of creative


<!-- ===== page 69 ===== -->

48
from creativity to instrumentality
ﬂow. But how do these two temporal dimensions, one stretching over years, the other
condensed into the moment, co-exist to shape the unique nature of musical art?
2.3.3.1
Philosophical and Psychological Perspectives on Time
Time is at the core of the musical experience. From the way listeners apprehend consec-
utive tones to the sense of continuity performers establish, music both structures and is
structured by temporal perception. The mind retains past tones, lives in the present note,
and anticipates what comes next, weaving discrete moments into a coherent temporal ﬂow
[161]. This dynamic interplay between immediate memory (retention), awareness of the
present tone (primal impression), and expectation of future tones (protention) generates the
sense of unity fundamental to musical perception.
Such a phenomenological framework resonates with later philosophical inquiries. Henri
Bergson’s notion of duration asserts that real creativity unfolds within the indivisible ﬂux of
lived time [24]. Although Bergson approaches time as a continuous ﬂow resisting purely
quantitative boundaries, Husserl’s speciﬁc analysis of musical examples helps us to see
how this ﬂow becomes palpable in performance and listening. Through melody’s unfold-
ing, performers and listeners enact Bergson’s emphasis on dynamic, evolving conscious-
ness, demonstrating that music itself can be a microcosm of lived, rather than merely
measured, time.
These philosophical explorations continued into the twentieth century. Susanne Langer
maintained that the essence of music does not lie in explicit meaning, but in the creation
of a “virtual time” through which listeners apprehend the dynamic structure of their own
subjective life. “Music makes time audible, and its form and continuity sensible,” she
writes, likening musical organization to the organic shape of consciousness [196, p.110].
Claude Lévi-Strauss takes a related position, describing how music ’catches and folds
back time’ [204, p.24], creating a feeling of suspended temporality. Stravinsky, for his part,
famously notes that music is ’a certain organization in time, a chrononomy’ [309, Ch. 1,
p. 21], thus emphasizing the role of composition and performance in the formation of
raw duration into coherent structures. Gisele Brelet, building on Bergson while modifying
his emphasis on ’amorphous becoming’, argues that the temporal form of music reveals
the interior duration of consciousness constructively [37]. Rather than simply provoking
emotional responses, music becomes a means of illuminating the fundamental modalities
by which consciousness navigates time.
These philosophical considerations are closely aligned with the psychological notion of
ﬂow [68]. In a state of ﬂow, the boundaries of self-consciousness and the strictures of clock-
time recede, allowing a person to become thoroughly immersed in the present activity.
Musicians and listeners alike can be drawn into the temporal fabric of music, its tensions,
resolutions, anticipations, and echoes, so that the ordinary sense of time is replaced by a
more ﬂuid, experiential continuum. Through this fusion of phenomenological insight and
psychological investigation, music emerges as a domain where lived time manifests itself
in its most palpable, creative form.
2.3.3.2
The Temporal Dimension of Skill Acquisition
Just as immediate temporal experience shapes listener perception, long-term commitment
to time is essential to the artistic mastery of the performer. Developing technical skill,
interpretative nuance, and an individual voice requires prolonged and deliberate prac-
tice. Anders Ericsson’s concept of deliberate practice insists on sustained, focused effort
to achieve superior performance [96]. Such dedication over thousands of hours reﬁnes not


<!-- ===== page 70 ===== -->

2.3 essence of musical instruments
49
only technical prowess but also the creative intuition needed for innovation. Vygotsky’s
zone of proximal development suggests that true learning occurs when individuals are
challenged slightly beyond their current capabilities, and this incremental growth inher-
ently requires temporal investment [320].
The popular discussion of the “10,000-hour rule” [122] exempliﬁes this theme, even if
the speciﬁc number has been debated. The underlying principle remains that extended
periods of focused effort are indispensable.
Over time, musicians assimilate countless
inﬂuences and reﬁne their sense of style while embedding cognitive and emotional frame-
works that shape their creative intuition. In Brelet’s perspective, this long arc of practice
fuses with the musician’s interior sense of time, thus solidifying both technical skill and
interpretative depth [37]. In this sense, skill acquisition is a temporal sculpting of the self,
a progressive reﬁnement that integrates perception, memory, intellect, and creativity.
In the context of electronic or digital instruments, the designs should consider the evolv-
ing temporal engagement of the musician [211]. If interfaces are too simplistic, they cease
to challenge the performer over time, potentially stunting artistic growth.
In contrast,
systems that are too intricate can overwhelm newcomers. Striking a balance allows instru-
ments to serve both as accessible entry points and as robust environments for virtuosic
development. Viewed this way, instrument design is itself a temporal art, calibrating short-
term usability and long-term creative horizons.
2.3.3.3
Real-Time Feedback in Musical Expression
Although extended temporal investment nurtures expertise, the immediacy of live per-
formance is equally signiﬁcant. During a performance, musicians rely on instantaneous
auditory and tactile feedback to modify phrasing, experiment with nuance, or engage in
improvisation. In other words, real-time responsiveness is a critical prerequisite for cre-
ative ﬂow: any delay in auditory feedback can fracture concentration, interrupting the
performer’s ability to adapt [68].
The musician must be able to respond to the sound immediately as it emerges, a require-
ment that grows even more challenging in the domain of electronic music, where digital
latencies can fragment temporal unity. Hence, minimal latency is key to preserving the
temporal precision indispensable for musical interaction [169]. For the performer to feel
fully present and expressive, the instrument must respond as swiftly as one’s own limbs.
The perception-action cycle [115] thereby emerges as a linchpin in both performance and
listening. In real time, the musician’s practiced skills combine with moment-by-moment
adjustments, while the audience experiences the spontaneous unfolding of these decisions.
Within experimental or avant-garde contexts, chance procedures and improvisatory el-
ements further illustrate how musical form may only crystallize during the act of perfor-
mance [37, p.99]. Rather than relying on a ﬁxed, precomposed structure, the music arises
from the lived, real-time involvement of the performer and listener. This approach aligns
with Bergson’s emphasis on qualitative ﬂowing time, contrasting with the structured a
priori conceptions characteristic of Kantian epistemology.
If each moment in performance holds its own sacredness, free from the constraints of
linear progression, then music becomes an immediate expression of Dionysian becoming,
rather than a narrative or teleological structure. Lévi-Strauss’ idea of ’folded time’ resur-
faces, granting a sense of temporal suspension, while Schloezer regards such works as
transcending linear succession, presenting a uniﬁed structure apprehended in an almost
timeless manner [283, p.29–30].


<!-- ===== page 71 ===== -->

50
from creativity to instrumentality
To conclude, philosophical traditions highlight how time undergirds perception, con-
sciousness, and creative freedom. Modern psychological and aesthetic frameworks further
illuminate how music reconﬁgures experience, making the temporal dimension newly tan-
gible.
On the one hand, the long temporal arc of dedicated practice underlies mastery, allowing
a musician to grow from novice to expert over extended periods of attentive effort. On the
other hand, the ﬂeeting, immediate present is where creativity truly manifests itself, as
performers respond instantaneously to sound and gesture. Instruments and systems must
therefore be designed with an understanding of both the patient accumulation of skill and
the urgent demands of real-time feedback.
In bridging these scales of time, music reveals its unique power: it can sculpt conscious-
ness, unify self and world, and transcend the ordinary ﬂow of hours and minutes. The
duality of time, stretched over a lifetime of practice and concentrated in the ephemeral
instant of performance, lies at the heart of musical creativity. In these temporal tensions
and harmonies we ﬁnd the essence of the capacity of music to move us, deepen our under-
standing, and illuminate the ineffable dimensions of human experience.
2.4
conclusion
2.4.1
Scope of the Research
This chapter presents an examination of the philosophical foundation of music, creativity,
and the essence of musical instruments. In our investigation into the history of musical
creativity and by examining the creative process, we sought to understand the fundamen-
tal elements that contribute to the creation of music and the role of instruments within
this process. Our investigation was motivated by the understanding that to create a new
type of musical instrument, especially one that relies on cutting-edge technology like deep
learning, we must ﬁrst analyze and understand what musicality and creativity are.
After a historical review of the evolution of musical creativity, we deﬁne the term of
creativity itself. We then presented traditional and contemporary theories of the creative
process, highlighting the evolution from linear models to more dynamic systems-based
approaches. The analysis of Amabile’s Componential Theory of Creativity [9] yielded a strong
framework that we have adapted for electronic music, combining environmental, cognitive,
and motivational elements and providing important insights into the intricate interactions
that encourage creativity. This theoretical foundation is essential as we aim to innovate
in the design of musical instruments that not only incorporate advanced technologies but
also preserve and enhance the creative agency of musicians.
Furthermore, we investigated the distinctions between tools and instruments, empha-
sizing the ontological differences rooted in purpose, expressivity, and embodiment. By
understanding that instruments serve as mediums for artistic expression and extensions
of the self, we recognized the critical importance of designing instruments that facilitate
deep engagement, real-time interaction, and intuitive control. These considerations are
pivotal in ensuring that new instruments can support the nuanced and emotive aspects of
musical performance.


<!-- ===== page 72 ===== -->

2.4 conclusion
51
2.4.2
Key Findings
Three crucial components were shown to be necessary for an instrument to be considered
musical and creatively stimulating: expressivity, real-time interaction, and careful interface
design.
expressivity
emerged as a key element that captures the ability of the instrument to
convey a wide range of emotions, ideas, and nuances. An expressive instrument responds
dynamically to the intention of the musician, allowing for personal interpretation and the
addition of unique ﬂair to each performance. This capacity for personalization and emo-
tional resonance is what transforms an instrument from a mere tool into a medium of
artistic communication.
interface design
plays a signiﬁcant role in bridging the gap between the musician
and the technological complexities of modern instruments. An intuitive interface aligns
with human physiological and cognitive abilities, reducing the cognitive load and allowing
musicians to focus on expressive aspects rather than technical operation. In the context
of electronic music and instruments incorporating deep learning technologies, careful con-
sideration of the interface is essential to ensure accessibility and to support the musician’s
creative process effectively.
real-time interaction
was identiﬁed as crucial to facilitate immersive ﬂow states
that are characteristic of peak creative experiences. The immediacy of feedback enables mu-
sicians to adjust and reﬁne their performance instantaneously, which fosters a continuous
dialogue between the artist and the instrument. This temporal dimension is key not only
for live performance, but also for the iterative process of composition and experimentation,
where spontaneity and responsiveness can lead to unexpected creative breakthroughs.
These ﬁndings underscore the importance of designing musical instruments that priori-
tize the musician’s experience and creative needs.
2.4.3
From Theory to Practice
Building on the theoretical foundations established in this chapter, the subsequent sections
of this thesis will dive into the practical realization of these concepts through technologi-
cal development. Chapter 3 presents a state-of-the-art review of deep generative models,
providing an overview of the current landscape and identifying the opportunities and chal-
lenges associated with integrating these models into musical instruments. In Chapter 4,
we focus on the control mechanisms of generative models, exploring how musicians can
interact with and shape the outputs of these models in a meaningful way. By developing
control strategies that align with the principles of expressivity and intuitive interaction, our
goal is to empower musicians to harness the creative potential of deep learning technolo-
gies fully. Chapter 5 introduces the development of an interface designed speciﬁcally for
musicians to engage with our deep learning-based synthesis module within the Eurorack
format. This interface embodies the insights gained from our examination of the instru-
mental edge, providing a tangible platform for musicians to explore new sonic territories
while maintaining the tactile and immediate experience that is fundamental to musical
expression. Finally, our previous work on model compression and real-time processing is
detailed in the Appendix C. It addresses the technical hurdles of embedding deep learning
models within the constraints of musical hardware.


<!-- ===== page 73 ===== -->

52
from creativity to instrumentality
Through this progression, our aim is to demonstrate how theoretical considerations of
musicality, creativity, and instrument design can inform and enhance technological inno-
vation. By grounding our technological developments in a deep understanding of the
creative process and the needs of musicians, we strive to contribute to the evolution of
musical instruments in a way that respects and extends the rich traditions of musical ex-
pression. Our goal is not merely to introduce new tools but to contribute to the ongoing
dialogue about the role of technology in music and to expand the possibilities for artistic
expression, fostering environments where musicians can continue to innovate and connect
deeply with their art. As we move forward into the technical realms of deep generative
models, these insights will guide our approach, ensuring that the instruments we create
are not only technologically advanced, but also aligned with the core values of musical
expression. Through this synthesis of theory and practice, we hope to contribute meaning-
fully to the ﬁeld of music technology and to inspire new avenues for creative exploration
in music.


<!-- ===== page 74 ===== -->

3
S TAT E O F T H E A RT
In this chapter, we establish the foundation for our research by presenting the theoreti-
cal framework and past studies that shape our thesis, crucial to understanding the ad-
vances discussed later on. First, we outline the fundamental concepts of audio synthesis
(Section 3.1), then explore neural audio synthesis (Section 3.2). This investigation cov-
ers an analysis of fundamental machine learning principles (Section 3.2.1), optimization
techniques (Section 3.2.2), the architecture of neural networks, followed by deep neural
networks (Sections 3.2.3 and 3.2.4), leading to a discussion on deep generative models
(Section 3.2.5). After this introduction, we address the challenges inherent in neural audio
synthesis (Section 3.3). This includes the presentation of common problems encountered
in this ﬁeld (Section 3.3.1), focusing on two critical challenges pertinent to this research:
the limitations of real-time models (Section 3.3.2) and the development of effective control
mechanisms (Section 3.3.3).
3.1
audio synthesis
3.1.1
Introduction
3.1.1.1
Scope and signiﬁcance of audio synthesis
Audio synthesis can be deﬁned as the process of generating artiﬁcial sounds. It combines
the technical components of signal processing with the creative side of producing unique
and expressive sounds. Pioneers like Max Mathews, whose groundbreaking work [220] set
the path for acknowledging the important role of technology in sound generation, have
had a tremendous impact on this ﬁeld. In his seminal paper [219], Mathews introduces
a groundbreaking concept: the use of computers as musical instruments, which opens
up new possibilities for music production.
This idea is clearly demonstrated in early
electronic music pieces1 that show how combining technology and creativity has opened
up new possibilities for sonic creativity.
Later, Smith [302] examines the role of audio synthesis in driving technological progress
in the modern era. The combination of audio synthesis and technology impacts a range
of areas, including gaming, communication devices, and interactive media. The impor-
tance of audio synthesis goes beyond just making sounds and composing music; it plays
a key role in creating the immersive and interactive experiences that characterize today’s
technological world.
3.1.1.2
Historical Overview
When looking back at the history of creating music with sound synthesis, a wide range
of revolutionary instruments can be found, which have greatly impacted how we hear
1 Audio examples are available here: https://ninon-io.github.io/research/manuscript
53


<!-- ===== page 75 ===== -->

54
state of the art
and experience sound.
One of the ﬁrst electronic musical instruments was Thaddeus
Cahill’s Telharmonium, developed in the early twentieth century [329].
This innovative
device created music by sending electrical signals through telephone lines, pioneering
experimentation with electronic sound production. In 1920, Léon Theremin introduced
the eponymous Theremin, an early electronic instrument that operates without physical
touch. Controlled through the proximity of the player’s hands to antennas, the Theremin
generates distinctive and otherworldly sounds [123]. This creation represents a signiﬁcant
achievement in the advancement of electronic music and sound synthesis methods. Clara
Rockmore, a renowned Theremin virtuoso, showcased the expressive capabilities of the
instrument in performances such as The Art of the Theremin2.
Moving forward to the 1960s, the analog period saw the introduction of Robert Moog’s
synthesizer.
Trevor Pinch and Frank Trocco provide insightful information about this
period of profound change [247]. Moog’s synthesizer brought about a groundbreaking
change in sound design, completely transforming the music production scene.
Using
voltage-controlled oscillators, ﬁlters, and ampliﬁers, allowing unprecedented control over
sound parameters. Wendy Carlos’s famous album Switched-On Bach2 showcased the sig-
niﬁcant inﬂuence of the Moog synthesizer on classical and popular music.
The late 1970s and early 1980s marked a pivotal transition from analog to digital syn-
thesis. The Fairlight CMI (Computer Musical Instrument), introduced in 1979 [315], was
one of the ﬁrst digital sampling synthesizers. It enabled new control of digital samples,
transforming the ﬁeld of sound production by allowing musicians to record, manipulate,
and play back sounds with unprecedented ﬂexibility. This innovation signiﬁcantly im-
pacted genres such as pop and electronic music, where sampling became a foundational
element. During the same era, Yamaha DX7, released in 1983, popularized Frequency Mod-
ulation (FM) synthesis - a method developed by John Chowning at Stanford University in
the 1970s [53]. The DX7 became one of the most commercially successful synthesizers,
known for its distinctive electric piano and bell-like sounds that deﬁned much of the 1980s
music [315]. Its affordability and versatility made digital synthesis accessible to a wider
range of musicians.
Simultaneously, Institut de Recherche et Coordination Acoustique/Musique (IRCAM) in
Paris emerged as a leading center for music technology research. Founded by composer
Pierre Boulez in 1977, IRCAM focused on the intersection of music and technology, par-
ticularly in digital signal processing and computer music [50]. Notable contributions in-
clude the development of the 4X real-time digital signal processor, which allowed complex
sound transformations during live performances [207]. IRCAM also played a crucial role in
the development of musical software. Miller Puckette’s creation of Max in the mid-1980s
provided composers and performers with an interactive graphical programming environ-
ment [256].
Max enabled real-time manipulation of musical data, leading to the later
development of Max/MSP3, which incorporated audio signal processing and became a
cornerstone in electronic and computer music composition.
The introduction of MIDI in 1983 revolutionized electronic music by standardizing com-
munication between instruments and devices [267]. MIDI allowed for synchronization and
control across different equipment, facilitating more complex and integrated music pro-
duction setups. Entering the digital era, Curtis Roads’s signiﬁcant work [267] highlighted
advanced digital synthesis techniques, such as granular synthesis and microsound. His
research expanded the possibilities of sound design, enabling the creation of new textures
and timbres through the manipulation of tiny sound fragments.
2 Audio examples are available here: https://ninon-io.github.io/research/manuscript
3 https://cycling74.com/


<!-- ===== page 76 ===== -->

3.1 audio synthesis
55
As a result of technology advancements, producers and musicians are able to create
entirely new electronic genres and uncover unique soundscapes.
The development of
technology through synthesizers highlights the signiﬁcance of audio synthesis and allows
for a wider involvement in music composition.
3.1.1.3
The Modular Renaissance
trends and innovation.
The resurgence of modular synthesis in recent years has
spurred signiﬁcant advancements and innovations, driven by both technological develop-
ments and a growing community of enthusiasts. One of the most notable trends is the
integration of digital technology into modular systems. Modern modules increasingly in-
corporate microprocessors and Digital Signal Processing (DSP) capabilities, expanding the
range of possible sounds and functions beyond what is achievable with purely analog cir-
cuits. Digital modules can implement complex algorithms for synthesis techniques such
as wavetable synthesis, FM and granular synthesis.
This integration of digital technol-
ogy enables modules to host multiple functionalities, often with the ability to update the
ﬁrmware for new features, thus improving versatility.
Another signiﬁcant trend is the development of hybrid systems that combine the warmth
and unpredictability of analog circuits with the precision and ﬂexibility of digital control.
These systems leverage the strengths of both technologies, providing users with enhanced
analog sound generation and processing with digital modulation sources, parameter stor-
age, and recall capabilities. Additionally, digital integration has made polyphony much
more accessible. In purely analog systems, achieving polyphony required physically mul-
tiplying modules to increase the number of voices, which led to signiﬁcant costs, space
constraints, extensive cabling, and complex management. Hybrid approaches mitigate
these challenges by enabling polyphonic implementation through digital control, making
advanced synthesis more efﬁcient and ﬂexible while preserving the sonic characteristics of
analog circuits.
The software integration of modular synthesizers has also become increasingly promi-
nent. Virtual modular environments, such as VCV Rack4, allow users to simulate modular
systems within a computer, providing a cost-effective and accessible platform for experi-
mentation. These software solutions often emulate real-world modules and can interface
with hardware systems via MIDI or CV-to-Universal Serial Bus (USB) interfaces. This inte-
gration facilitates hybrid setups where hardware and software modules coexist, offering
expanded possibilities for sound design and performance.
The resurgence of modular synthesis in contemporary music is partly attributed to its
adoption by high-proﬁle artists and its presence in popular genres. Electronic musicians in
ambient, techno, experimental, and even mainstream pop genres have embraced modular
systems for their unique sonic capabilities and performative qualities. This visibility has
inspired a new generation of musicians to explore modular synthesis, contributing to its
growing popularity. The modular synthesis community is characterized by a strong Do It
Yourself (DIY) ethos and collaborative spirit. Enthusiasts share knowledge, designs, and
creative techniques through online forums, social media groups, workshops, and events
such as Superbooth5. Open-source hardware and software projects encourage users to
build their own modules, customize existing designs, or contribute to collective projects.
This collaborative environment fosters rapid innovation, as ideas and advances spread
quickly within the community. Moreover, the development of performance-oriented mod-
4 https://vcvrack.com/
5 https://www.superbooth.com/en/


<!-- ===== page 77 ===== -->

56
state of the art
ules reﬂects a focus on live interaction and playability. Modules with touch interfaces,
expressive controllers, and ergonomic designs enhance the performative aspect of modu-
lar synthesis, making it more accessible and engaging to live audiences.
Manufacturers continue to push the limits of what is possible within the modular for-
mat. Recent innovations include modules that incorporate machine learning algorithms,
probabilistic sequencing, and real-time audio analysis. However, the integration of deep
learning for waveform synthesis into modules represents a cutting-edge development, and
to our knowledge, has not been achieved.
analog vs.
digital debate.
Within the modular synthesizer community, a long-
standing and often passionate debate centers around the merits of analog versus digital
systems. This discussion touches on aspects of sound quality, expressiveness, reliability,
and philosophical approaches to music creation. It also reﬂects a natural human tendency
to resist change and adhere to established practices, a topic brieﬂy explored in Chapter 2.
Analog systems are revered by many for their perceived warmth, character, and organic
qualities. Proponents argue that analog circuits, particularly in oscillators and ﬁlters, pro-
duce richer and more authentic sound due to the continuous nature of analog signals
and the subtle imperfections inherent in electronic components. The unpredictability and
slight variations in analog modules can introduce a degree of expressiveness and liveli-
ness that some musicians ﬁnd appealing. Advocates of analog systems often emphasize
the importance of authenticity and hands-on control. The tactile experience of interacting
directly with physical components, without digital intermediaries, is considered integral to
the creative process. Analog modules typically respond in a ﬂuid and immediate manner,
which can be crucial for real-time performance and sound manipulation. However, analog
systems also have limitations. They can be susceptible to issues such as tuning instability
due to temperature ﬂuctuations, component aging, and power supply variations. Analog
modules may lack the precision and recall capabilities of digital systems, making it chal-
lenging to reproduce exact settings or sequences. Additionally, purely analog setups may
require a larger number of modules to achieve certain functionalities, leading to increased
cost and physical space requirements.
In contrast, digital systems offers signiﬁcant ﬂexibility and expanded capabilities. Digital
modules can implement complex algorithms that are impractical or impossible to realize
with analog circuitry alone. This includes advanced synthesis methods, extensive mod-
ulation options, and multifunctional modules that can be reconﬁgured through software
updates or menu systems. Digital modules provide precision in control and parameter
adjustments, with high-resolution encoders and the ability to store and recall presets. This
can be advantageous in both live performance and studio settings, where consistency and
repeatability are desired. Digital technology also enables features such as synchronization
with external devices, integration with DAW, and incorporation of visual interfaces for en-
hanced usability. Critics of digital systems often point to a perceived lack of warmth or
expressiveness compared to analog counterparts. Some purists argue that digital sound
generation can be too clean or sterile, lacking the nuanced imperfections that give ana-
log systems their character. There is also concern that navigating menus and parameter
screens in digital modules can interrupt the creative ﬂow, detracting from the immediacy
of hands-on control.
The introduction of technologies such as deep learning into modular synthesizers rep-
resents a further step into the digital realm. Although these advances open up new possi-
bilities for sound synthesis and manipulation, they can also intensify the debate between
analog and digital proponents. Deep learning-based modules, such as the Neurorack, can


<!-- ===== page 78 ===== -->

3.1 audio synthesis
57
generate complex and evolving sounds that are difﬁcult to achieve with traditional ana-
log circuits. However, they rely heavily on digital computation and may lack the tactile
immediacy valued by analog enthusiasts.
This evolution reﬂects a broader philosophical tension between embracing technological
progress and preserving traditional methods. As discussed in Chapter 2, there is a natural
human tendency to resist change, especially when it challenges established norms and
practices. In the context of modular synthesis, some musicians may view the increasing
digitalization of modules as a departure from the foundational principles of the art form.
However, embracing innovation does not require abandoning traditional practices; they
are not mutually exclusive. The integration of digital technology, including deep learning
algorithms, does not necessarily diminish the value of analog systems, but rather expands
the palette of tools available to artists.
By thoughtfully combining analog and digital
elements, musicians can explore new sonic territories while maintaining the hands-on,
exploratory spirit of modular synthesis.
Ultimately, the choice between analog and digital systems - or a combination thereof -
is a personal one, inﬂuenced by the musician’s artistic goals, workﬂow preferences, and
sonic ideals. The ongoing debate enriches the modular synthesis landscape by fostering
diversity in instruments and encouraging innovation across technological boundaries.
3.1.2
Fundamentals of Audio Synthesis
In order to fully comprehend deep neural synthesis, it is important to ﬁrst introduce the
traditional methods of audio synthesis. In addition, a part of our research focuses on
modular synthesizers based on these traditional methods.
Thus, this section provides
basic knowledge of audio synthesis, establishing a baseline for comparing innovations.
3.1.2.1
Basic Principles of Audio Synthesis
Audio synthesis uses oscillatory principles, electronic circuitry, and mathematical manip-
ulation of electric voltages to generate sound waves that simulate acoustic signals. At
the core of sound creation are oscillators, mathematical functions denoted by x(t) that pro-
duce widely used and basic waveforms such as sine, square, triangle, and sawtooth. They
constitute the fundamental building blocks of sound manipulation:
x(t) = A · xwave(ωt + φ),
(1)
where ω is the angular frequency, A, denotes amplitude, φ is the phase shift.
While basic oscillators can provide essential waveforms for sound synthesis, more ad-
vanced applications often require dynamic control over oscillator properties to create richer
and more complex sounds. Voltage-Controlled Oscillator (VCO) are a speciﬁc type of oscil-
lator whose frequency (or other properties) can be controlled by an external voltage. The
voltage input allows real-time modulation of the oscillator’s output.
filters
Filters are cornerstones of audio synthesis for shaping and reﬁning sound by
selectively modifying some frequency content. Low-pass, high-pass, band-pass, and notch
ﬁlters are commonly employed to attenuate or emphasize speciﬁc frequency ranges. They
alter the amplitude and phase of different frequency components in the audio signal and
play a vital role in sculpting the timbre, removing unwanted frequencies, and introducing
dynamic changes to the sound.
The application of ﬁlters is widespread, contributing


<!-- ===== page 79 ===== -->

58
state of the art
to the richness and complexity of the produced audio. The synthesis process includes
mathematical models of ﬁlters, described by transfer functions such as H(f):
Xout(f) = H(f) · Xin(f)
Here, Xout(f) and Xin(f) denote the output and input spectra, respectively.
Seminal works such as [256] offer a deeper mathematical understanding, while hands-
on applications in tools like Pure Data6 or hardware synthesizers help translate theoretical
equations into tangible sonic experiences.
3.1.2.2
Synthesis Methods
There are a wide array of methods to create, shape, and reﬁne sound. These methods are
deeply rooted in mathematical principles and offer diverse possibilities for sonic explo-
ration.
additive synthesis
Additive Synthesis is the process of merging separate sine waves,
each representing a speciﬁc harmonic element, to create intricate sounds. Jean-Claude
Risset’s important contribution [266] lays the foundation for understanding this method,
demonstrating how the combination of various sine waves can result in a substantial level
of harmonic complexity. Adjusting the amplitude and frequency of individual elements in
additive synthesis enables precise control over the timbre.
subtractive synthesis
Subtractive Synthesis manipulates sound through the ﬁlter-
ing of harmonically rich waveforms. This method uses ﬁlters to remove speciﬁc frequen-
cies from the original signal, creating unique sounds and tones. This technique is preva-
lent in analog and digital synthesizers, as detailed in [276], emphasizing how the careful
removal of frequencies can create a wide variety of sound characteristics.
am synthesis
Amplitude Modulation (AM) Synthesis involves varying the amplitude
of a carrier signal (xcarrier(t)) based on the amplitude of a modulating signal (xmod(t)). The
process is mathematically represented as:
xAM(t) = [1 + m · xmod(t)] · xcarrier(t),
(2)
where m is the modulation depth. This technique creates sidebands around the carrier
frequency that introduce new harmonic content and alter the timbre of the sound. It is
widely used for effects such as tremolo.
fm synthesis
Firstly introduced by John Chowning7 [53], FM Synthesis modulates the
frequency of a carrier waveform (fc) using a modulating waveform (fm). This technique
is recognized as particularly efﬁcient for creating complex and evolving sounds by gener-
ating rich spectra and diverse timbres that are challenging to achieve with traditional syn-
thesis methods. FM gained widespread recognition in electronic music, notably through
its implementation on the Yamaha DX7 synthesizer.
6 https://puredata.info/
7 Audio examples are available here: https://ninon-io.github.io/research/manuscript


<!-- ===== page 80 ===== -->

3.1 audio synthesis
59
It can be expressed by:
xFM(t) = cos (2πfct + I · sin(2πfmt)) ,
(3)
where:
• I is the modulation index that controls the intensity of the frequency modulation.
• fm is the modulating frequency that determines the rate at which the carrier fre-
quency fc is varied.
This modulation process allows for dynamic and complex sound textures, making it a
powerful tool for sound designers and musicians seeking versatile and expressive sonic
possibilities.
wavetable synthesis
Introduced by Max Mathews in the late 1950s with MUSIC
II [219] and further developed by Wolfgang Palm with the PPG Wave synthesizers in
the 1980s, Wavetable Synthesis cycles through pre-recorded waveforms stored in tables to
vary and modulate the selected sound. This method allows for seamless tone shifts by
interpolating between different waveforms, providing rich and evolving timbres.
granular synthesis
Originally conceptualized by Dennis Gabor and later devel-
oped musically by Iannis Xenakis [269] and Curtis Roads [268], Granular Synthesis8 breaks
down sound into tiny fragments called grains. These grains, typically ranging from 1 to
100 milliseconds, are then transformed in terms of pitch, duration, and amplitude, and
recombined to create unique and complex sound textures.
This approach enables the
creation of sounds that evolve over time in ways not possible with traditional synthesis
methods.
concatenative synthesis
Concatenative Synthesis involves assembling sound by
concatenating small segments of recorded audio, called units, selected from a large database
based on speciﬁc target features [293].
Unlike Granular Synthesis, which manipulates
grains often in real-time without concern for the speciﬁc content, Concatenative Synthesis
focuses on matching desired attributes like pitch, timbre, or phonetic content. This method
is widely used in speech synthesis and has applications in music for creating realistic or
hybrid sounds by drawing from extensive sound libraries.
sampling
Sampling is the process of recording segments of sound from existing audio
sources and reusing them in new compositions. This method gained prominence with the
advent of digital samplers like the Fairlight CMI in the late 1970s. Sampling allows for
the replication of real instruments and sounds, enabling musicians to incorporate a wide
variety of timbres without the need for physical instruments. It has become a foundational
technique in genres such as hip-hop and electronic music.
physical modeling synthesis
Physical Modeling Synthesis uses mathematical mod-
els to simulate the physical properties of musical instruments [302]. By replicating the be-
haviors of strings, air columns, membranes, and other components, this method produces
highly realistic sounds that respond dynamically to performance gestures. Early examples
include the Karplus-Strong algorithm for string sounds [175] and more complex models
8 Audio examples are available here: https://ninon-io.github.io/research/manuscript


<!-- ===== page 81 ===== -->

60
state of the art
developed at institutions like IRCAM9 and Stanford. Physical modeling allows for expres-
sive control and nuance, making it a powerful tool for sound designers and composers
seeking authenticity.
other synthesis methods
In addition to the aforementioned techniques, other syn-
thesis methods such as Wave Shaping, Vector, and Spectral (FFT-based) Synthesis also
contribute signiﬁcantly to sound design. Wave Shaping Synthesis alters simple waveforms
through non-linear processing to create new harmonics and complex timbres, often used
in distortion and modulation effects. Vector Synthesis, popularized by synthesizers like the
Sequential Circuits Prophet VS and Yamaha SY77, enables real-time blending of multiple
waveforms via a joystick or vector interface, allowing performers to create evolving tex-
tures seamlessly. Spectral Synthesis manipulates the frequency spectrum of sounds using
Fourier Transform techniques, providing precise control over each frequency component
and facilitating the creation of unique, evolving timbres suitable for sound morphing and
hybrid sound creation.
3.1.3
Limitations
While the various synthesis techniques discussed offer a rich palette of sounds and have
signiﬁcantly shaped the electronic music landscape, they also present inherent limitations.
One of the primary challenges lies in the difﬁculty in accurately reproducing the complex
timbres and expressive nuances of acoustic instruments and natural sounds. Traditional
synthesis methods often rely on predeﬁned algorithms and parameter adjustments, which
can make it challenging to capture the subtle variations and dynamic articulations present
in organic sounds. Even with physical modeling synthesis, which aims to simulate the
physical properties of instruments, achieving a high level of realism requires complex
modeling and deep expertise in both acoustics and signal processing.
Moreover, creating new and unique sounds using traditional synthesis can be a complex
and time-consuming process. Sound designers and musicians must manually manipulate
numerous parameters, often through trial and error, to achieve the desired outcome. This
complexity can be a barrier for those who may not have extensive technical knowledge,
limiting accessibility and creative exploration.
Another limitation lies in the control interfaces commonly used with synthesizers, such
as MIDI keyboards and controllers. While these interfaces have evolved over time, they
may not provide the same level of expressiveness and intuitive control found in acoustic
instruments like violins or saxophones. This can restrict the performer’s ability to con-
vey emotion and nuance in their music. Although innovative controllers like the ROLI
Seaboard10 or synthesizers such as the Haken Continuum11 offer enhanced expressive ca-
pabilities, they are not yet widely adopted and may present a steep learning curve or cost
barriers.
Furthermore, traditional synthesis methods are generally static and lack the ability to
learn from data or adapt to new musical contexts.
They do not incorporate the vast
amounts of audio data available today, which limits their ability to generate sounds that
reﬂect the diversity and complexity of real-world audio.
These limitations have prompted the exploration of new approaches to sound synthesis.
In particular, Deep Learning (DL) techniques offer the potential to overcome some of these
9 https://forum.ircam.fr/projects/detail/modalys/
10 https://roli.com/
11 https://www.hakenaudio.com/


<!-- ===== page 82 ===== -->

3.2 neural audio synthesis
61
challenges by leveraging large datasets to model complex sound patterns and behaviors.
DL models can learn to generate audio that captures the intricate details and expressive-
ness of natural sounds, opening up possibilities for more realistic and adaptable synthesis.
Additionally, these models can facilitate more intuitive control mechanisms, as they can be
trained to respond to a wide range of inputs and performance gestures.
In the following sections, we will explore state-of-the-art developments in neural audio
synthesis, examining how DL algorithms are revolutionizing the way we create and interact
with synthesized sound.
3.2
neural audio synthesis
3.2.1
Machine Learning
3.2.1.1
Problem statement
One of the foundational deﬁnitions in ML, put forth by Mitchell, delves into the concept of
a computer program’s learning process. This deﬁnition states that "A computer program is
said to learn from experience E with respect to some class of tasks T and performance measure P, if
its performance at tasks in T, as measured by P, improves with experience E." 12. This notion sets
the stage for the ﬁeld of ML to harness the power of learning from real-world examples
and phenomena, depending on the speciﬁc nature of the experience E, the tasks T, and the
performance measure P as shown in Figures 4.
T
P
E
Measure
Improve
Process
Figure 4: Mitchell paradigm.
In a typical ML scenario, the experience E encompasses data
organized into pairs (x, y), where each input data point x be-
longs to a certain input space X and is associated with an
expected output y from an output space Y. Here, x and y
together form a training example, which constitutes a funda-
mental building block of the learning process. The task T
within this context is similar to a mathematical function Fθ
that operates on input data x and produces an output y. This
function, often parameterized by θ, represents the ability to
transform input data into meaningful output.
ML Model
Approximate the task
?
Given task
Natural Process
Figure 5: Machine
learning
approximation.
The performance P of a program assesses its effectiveness
in solving the designated task T, relying on both its perfor-
mance on known training examples and its ability to gener-
alize to new and unseen data (x ∈X). This generalization is
crucial, as it demonstrates the algorithm’s ability to analyze
new input data and make relevant predictions (y ∈Y). Its
success is measured by this capability to make informed de-
cisions on unseen data, extending its understanding beyond
the training examples encountered.
In the context of ML, the primary objective is to understand
and represent the connection between certain inputs (often
intricate and multi-dimensional) denoted as x within the set
X, which is a subset of the Euclidean space RX, and the cor-
responding outputs y within the set Y, which is a subset of the Euclidean space RY. This
relationship is described using a collection of data examples designated as D, which is
made up of pairs (x1, y1), . . . , (xN, yN).
12 T.M. Mitchell, Machine Learning, McGraw-Hill, (1997)


<!-- ===== page 83 ===== -->

62
state of the art
To achieve this understanding, a model is created, represented by the function fθ within
a function group F. The function fθ relies on parameters θ from a parameter space Θ
to approximate the underlying relationship between inputs and outputs. In the learning
process of ML, the parameters θ of the function fθ are adjusted to achieve the most accurate
approximation of the task. The goal is to ﬁne-tune θ so that fθ generates outputs ˆy close
to the actual outputs y, expressed mathematically as
fθ(x) = ˆy ≈y.
(4)
Within this framework, a model is deﬁned by the combination of the parameterized function
with its parameters.
3.2.1.2
Basic deﬁnitions
The ﬁeld of machine learning encompasses various types of learning processes, which
are determined by the nature of the process and the data we want to work with. This
distinction is largely based on how we guide this learning process through annotations
associated with the output set y.
supervised learning:
In supervised learning, a common method is to use datasets
that already have labels assigned to the data. The main goal is to create models that can
predict an output y using input data x. This learning is divided into two main categories:
classiﬁcation and regression. In classiﬁcation tasks, the goal is to link the input x with a
particular class or category y, with y belonging to a speciﬁed group of categories denoted
as {1, . . . , m}. On the other hand, regression tasks focus on predicting a real number or
a vector output y ∈Rm. In contrast to classiﬁcation, regression focuses on predicting
continuous values instead of separate categories.
unsupervised learning:
In unsupervised learning, there is no predeﬁned predic-
tion target y to guide the learning process. Instead, the models aim to directly identify
the underlying patterns and structures within a set of input data x. Typical tasks falling
under unsupervised learning include clustering, representation learning, and generative
modeling.
semi-supervised learning:
Semi-supervised Learning (SSL) combines supervised
and unsupervised methods by using labeled and unlabeled data within a dataset X for
training. In cases of limited labeled data, this approach uses a small number of labeled
samples with a larger amount of unlabeled data for training purposes. The goal of the
model is two-fold: it aims to uncover the true distribution of examples x while also utiliz-
ing the paired data (x, y) to predict pseudo-labels for the unlabeled data points. Through
the utilization of both labeled and unlabeled data, SSL frequently leads to the develop-
ment of models that exhibit enhanced generalization towards unseen data, outperforming
purely supervised techniques. The ﬂexibility of semi-supervised learning allows its use in
different ﬁelds, leading to progress in tasks like classiﬁcation and regression.
self-supervised learning:
This type of learning involves models that gain knowl-
edge from the data autonomously, without the need for external labels. Models generate
their own supervision signals by performing pretext tasks within the dataset, such as pre-
dicting missing parts or understanding relationships between data elements. The objective
is to acquire representation of the input data, capturing high-level features. This approach


<!-- ===== page 84 ===== -->

3.2 neural audio synthesis
63
is beneﬁcial with limited labeled data, as it leverages abundant unlabeled data, and the
learned representations often transfer effectively to various tasks. However, the creation
of useful pretext tasks and the potential expenses of computational resources are major
drawbacks to take into consideration.
reinforcement learning:
Unlike supervised or unsupervised learning, Reinforcement
Learning (RL) focuses on agents that learn to make a sequence of decisions by interacting
with an environment. The goal of RL is for the agent to learn an optimal policy that max-
imizes the cumulative reward over time. In this framework, there is no direct guidance
provided by labeled data. Instead, the agent receives feedback in the form of rewards
or penalties based on the actions it takes. [311] deﬁne RL as a learning process in which
agents seek to maximize long-term rewards through trial and error, making it distinct from
supervised and unsupervised approaches.
3.2.1.3
Main Component of machine learning
ML algorithms are typically deﬁned by three main components: (1) model selection, which
entails determining the parametric function, (2) the loss function, which evaluates the qual-
ity of the model, and (3) an optimization method, used to identify optimal parameters.
1. model selection.
Model selection is a crucial step in establishing a machine learn-
ing system, involving the important decision of selecting a speciﬁc parametric function to
serve as the model. This decision fundamentally shapes how the model interacts with and
interprets the data. The initial step involves deﬁning a family F of parametric functions
capable of approximating the relationships between X and Y. The model parameters θ
play a key role in determining the appropriate relationship, serving as control levers that
govern the structure of the model and its capacity to adapt to the complexities of the data.
2. loss function.
The loss function plays a crucial role in evaluating the predictive
performance of the model by measuring the disparity between the predicted outputs and
the actual ground truth. It provides a systematic method for assessing how well the model
is performing. To gauge the quality of the learned function fθ ∈F, we deﬁne a function
denoted as L, quantifying the error between the predictions and the real values in the
original output space Y:
L = LX,Y : Θ →R.
(5)
A lower value of L indicates that the model predictions are more accurate, showing
better performance. Therefore, the selection and creation of the loss function have a major
impact on the learning process by guiding the model towards ideal parameter settings that
minimize prediction errors.
3. optimization method.
The optimization method is considered an important step
in improving the model parameters for optimal performance. The main goal is to reduce
the loss function in order to improve the model’s predictive accuracy. Our goal is to ﬁnd
the optimal parameter values for our model, represented as f∗
θ ∈F, by minimizing the
loss function on the training data. The mathematical expression of this optimization task
is as follows:
θ∗= arg min
θ∈Θ
LX,Y(fθ(xi), yi).
(6)


<!-- ===== page 85 ===== -->

64
state of the art
The optimal parameter set θ∗is typically approximated through an iterative process that
progressively reduces the loss function. The update rules control how the parameters θn
change to generate θn+1 in this iterative process. Speciﬁc hyper-parameters can inﬂuence
the model’s behavior, but they are distinct from θ and are not considered in the optimiza-
tion problem.
A major hurdle in machine learning is to choose the right learning algorithm based on
the unique characteristics and dimensions of the problem. This choice has implications
for algorithm complexity and memory requirements (as discussed in Section 3.2.2.2). In
particular, factors such as the size of the dataset (n), the input dimension (d) with x ∈Rd,
and the dimensionality of the output space (m) are important considerations, although the
dimensions of inputs and outputs are often determined by the data and the task at hand.
3.2.1.4
Evaluation and losses
The evaluation of the quality of the model, denoted as fθ(x), is achieved using a loss
function. Given an input data point xi and predicted output ˆyi = fθ(xi), the loss function
is formally deﬁned as L : ( ˆy, y) ∈R × Y 7−→R, where it takes the predicted value
ˆy corresponding to the true data value y and computes the discrepancy between them.
Consequently, the choice of the loss function depends on the speciﬁc nature of the learning
task.
mean square error
In the context of regression tasks, where fθ : Rd →R, the
commonly employed loss function is the Mean Squared Error (MSE) loss, expressed as
L(y, ˆy) = ( ˆy −y)2.
(7)
cross-entropy
For classiﬁcation tasks, where the function maps to a discrete set of
values f : Rd →{1, · · · , m}, a prevalent choice is the Cross-Entropy Loss, deﬁned by
L(y, ˆy) = −
X
i
yi log( ˆyi).
(8)
For binary classiﬁcation problems where each instance belongs to one of two classes
(0 or 1) the Binary Cross Entropy (BCE) is used, where y is the true label and ˆy is the
predicted probability that the instance belongs to class 1,
L( ˆy, y) = −
h
y log( ˆy) + (1 −y) log(1 −ˆy)
i
.
(9)
The loss function serves as a measurement to evaluate how modiﬁcations in model
parameters affect its overall performance. However, in order to optimize these parameters
using these data automatically, a specialized optimization process is required.
3.2.2
Optimization in Machine Learning
In order to minimize the predeﬁned loss function, we need to train the model by optimiz-
ing its parameters. To do so, optimization algorithms play an important role in exploring
the high-dimensional parameter space to ﬁnd the optimal set of parameters that yield the
best model performance.


<!-- ===== page 86 ===== -->

3.2 neural audio synthesis
65
3.2.2.1
Gradient descent
gradient descent
Among various optimization techniques, one fundamental and
widely used is GD [33]. It is a ﬁrst-order iterative optimization algorithm that seeks to ﬁnd
a local minimum of a differentiable function given an initial starting point [71]. It operates
by iteratively adjusting the model parameters in the opposite direction of the gradient of
the loss function with respect to those parameters. The key intuition is to move towards
the steepest decrease in the loss, effectively descending the gradient.
Mathematically, given a parameter vector θ and a differentiable loss function LX,Y, the
update rule for gradient descent is deﬁned as follows:
θn+1 = θn −η∆θLX,Y(θn).
(10)
The gradient of LX,Y corresponds to a vector in the parameter space θ indicating the
direction in which the loss function LX,Y increases the most.
Therefore, in geometric
terms, the update rule involves adjusting each parameter θ in a direction that reduces the
value of the loss function by a step proportional to the hyper-parameter η, known as the
learning rate.
Selecting the right learning rate is essential for the optimization process to reach conver-
gence. An excessively small learning rate can cause slow convergence, whereas an overly
large rate can lead to divergence. The impact of various values of η on the optimization
outcomes is visually illustrated in Figure 6, emphasizing the algorithm’s responsiveness
to this hyperparameter.
Too low
Too high
Adequate
Figure 6: Impact of different values of the learning rate on the convergence of GD.
stochastic gradient descent
In cases where the loss function is convex and prop-
erly tuned, convergence is swift and straightforward. However, real-world scenarios often
involve highly non-convex loss functions with multiple local minima, providing no the-
oretical assurances of reaching the global minimum. To mitigate the risk of converging
to a local minimum, one can assess the loss over individual examples, denoted as Lxi,yi,
and perform updates separately for each example. This approach, known as Stochastic
Gradient Descent (SGD), involves using a single training sample xi at each iteration of the
GD process to explore a wider range of parameter values. The update rule for SGD is given
by:
θn+1 = θn −η∆θLxi,yi(θn).
(11)
It is important to note that the GD algorithm corresponds to computing the mean of the
Stochastic Gradient Descent over the entire training dataset, as the overall loss is deﬁned
as:


<!-- ===== page 87 ===== -->

66
state of the art
L(θ) =
N
X
i=1
Lxi,yi(θ).
(12)
GD necessitates the computation of derivatives for all terms in the sum before updating
the parameters, which can be computationally expensive with large datasets. In contrast,
SGD is capable of decreasing the loss value without computing derivatives for the entire
dataset. However, since the gradient may vary signiﬁcantly for each example, it is common
practice to employ successive partitions Xj=1,··· ,B of the dataset and apply the update rule:
θn+1 = θn −ηδLXj,Yj
δθ
(θn).
(13)
This method, referred to as Mini-Batch Gradient Descent (MSGD), allows for paralleliza-
tion to accelerate the computation of GD. The subsets Xj are called mini-batches, and going
through all mini-batches of a dataset is known as an epoch. The use of mini-batches strikes
a balance between the computational efﬁciency of GD and the faster convergence of SGD,
making MSGD a commonly employed optimization technique in machine learning.
The empirical beneﬁts of using SGD over traditional gradient descent are evident in
avoiding suboptimal minima. However, this change leads to potential instabilities when
optimizing. Notably, the widely used Adam optimization procedure [181] introduces an
adaptive momentum to the update rule. This often results in improved and accelerated
convergence compared to regular SGD, making Adam a popular option in different opti-
mization situations.
3.2.2.2
Model selection
The choice of the family of parametric functions F from which the model is selected is a
crucial hyperparameter and the key to the success of the machine learning approach. The
capacity sets an implicit upper limit on the complexity of the underlying true function
f that the model can effectively capture and closely related to its expressive capability.
More complex tasks often require a well-suited function fθ or a model with substantial
capacity. It is worth emphasizing that while underparameterization can adversely affect
a model’s performance, overparameterization may lead to challenges in generalization,
posing a delicate balance in determining the appropriate capacity for optimal results.
For example, we can deﬁne increasingly complex families of parametrized functions.
First, the simplest constant predictor: Fc : fθ = b, θ = {b}.
Then, the family of linear predictors: Fl : fθ(x) = wx + b, θ = {w ∈Rd, b ∈R}.
Finally, the polynomials of degree p: Fp : fθ = b + a1x + · · · + apxp, θ = {ai, b}.
Approximation families
Resulting approximations
Constant
Linear
Square
Polynomial
Ground Truth
Training Points
Figure 7: Different order for function families and their resulting approximations. Dots represent
data points, continuous lines are the approximations while the dotted lines symbolize the
ground truths.


<!-- ===== page 88 ===== -->

3.2 neural audio synthesis
67
As illustrated in Figure 7, there are inclusion relationships between the function families:
Fc ⊂Fl ⊂Fp. The capacity of each family, denoted as capacity, characterizes its ﬂexibility
and can be roughly quantiﬁed by counting the number of trainable parameters (cardinality
of θ).
capacity(Fp) > capacity(Fl) > capacity(Fc).
(14)
To achieve optimal generalization properties, it is important to carefully select and adjust
the capacity of the family for a speciﬁc task. If the model’s complexity greatly exceeds that
of the problem, it is at a higher risk of overﬁtting. Hence, it is crucial to carefully calibrate
the model’s capacity to prevent both underﬁtting and overﬁtting risks. These factors will
also be crucial in grasping the idea of overparameterization.
3.2.2.3
Underﬁtting, overﬁtting, generalization and regularization
As previously shown, the complexity of the model signiﬁcantly affects the quality of the
solution. If the model is too simplistic for the task, it results in underﬁtting, where it fails
to capture the underlying structure. This can be addressed by reducing the complexity
of the data through feature selection or noise removal. Conversely, it may seem logical
to increase the complexity of the model. However, a model that is too complex with a
plethora of degrees of freedom may end up overﬁtting to the training data. While such
a model may perform well on training data, it struggles to generalize and produces inac-
curate predictions on unseen samples. Overﬁtting is a common issue that arises when a
complicated model with a large number of parameters is trained on a limited amount of
data. The concepts are depicted in the context of 2-dimensional classiﬁcation in Figure 8.
Underfit
Overfit
Optimal Capacity
Figure 8: Depending on their complexities, models can tend to underﬁt (left), overﬁt (middle) or
have an adequate capacity for the problem (right).
The factors just discussed focus on the crucial idea of generalization, which refers to a
model’s ability to accurately predict outcomes on new, unseen test data. To avoid overﬁt-
ting and promote successful generalization, it is typical to utilize a cross-validation method
that splits the dataset into three separate subsets: train, validation, and test sets. This par-
titioning plan, shown in Figure 9, displays several functions throughout the model devel-
opment process. Firstly, the predictor fθ is trained using the optimization method with
the training set Dtrain to obtain ˆfθ(Dtrain). Following this, the validation dataset Dvalid
helps to assess how well the predictor fθ generalizes, thus avoiding overﬁtting by estimat-
ing performance on new data. Ultimately, the model’s ﬁnal performance is assessed using
the test set, allowing comparisons to be made across various models.
Regularization techniques address overﬁtting concerns by mitigating high-variance is-
sues and minimizing test error. Adding a regularization term to the loss function reduces


<!-- ===== page 89 ===== -->

68
state of the art
Train Set
Train 
Set
Valid
Set
Test Set
Training
Predicting
Epochs
Underfit
Overfit
Test
Valid
Train
Figure 9: Separating the dataset in order to alleviate overﬁtting.
the parameter values, preventing overﬁtting to the training data.
The augmented loss
function is expressed as:
LX,Y,λ(θ) = LX,Y(θ) + λR(θ).
(15)
Here, R typically denotes an lp-norm on the parameter space, and λ acts as a meta-
parameter regulating the strength of regularization. When Θ ≈RK, the lp-norm is deﬁned
as:
∥θ∥p =
X
k = 1K |θk|p 1
p .
(16)
Commonly, l2 or l1 norms are employed, with l1 regularization inducing sparse param-
eters, where only a few exhibit signiﬁcant values, and the rest approach zero, while l2
regularization yields uniformly low-value parameters.
3.2.2.4
Probabilistic Interpretation
This section presents a probabilistic framework for interpreting the machine learning
paradigm, which is especially beneﬁcial when dealing with generative models (see Sec-
tion 3.2.5). Expanding on the basic concepts covered in the earlier sections, we consider
a dataset of examples D = {(xi, yi)}N
i=1 that links an input space X to an output space
Y. From a probabilistic standpoint, we deﬁne x and y as random variables, focusing on
modeling the joint probability:
p(x, y; θ) = p(x, y | θ).
(17)
The objective remains to estimate the parameters θ for a given model fθ. In this prob-
abilistic formulation, we predict new inputs x under the resulting model, expressed as
p(y | x).
The essential components from previous discussions persist, but are now deﬁned within
the probabilistic framework. The model speciﬁes a family of probabilistic functions pθ ∈P
that delineate the relationship between x and y. The learning algorithm adjusts the param-
eters θ to ﬁt this speciﬁc relationship, while the inference algorithm leverages the model to
derive the posterior p(y | x∗, θ) over the output space.
For estimating the parameters of this statistical model, the maximum likelihood principle
is widely employed [28]. The likelihood is deﬁned as the joint density function of the data
given the parameters θ. The principle of maximum likelihood seeks the values of the
parameters θ that maximize the probability of the observed data. Assuming that the input


<!-- ===== page 90 ===== -->

3.2 neural audio synthesis
69
data xi are independent and identically distributed (i.i.d.) random samples, we express the
likelihood as follows.
L(θ) = p(y, x; θ) =
N
Y
i=1
p(yi, xi; θ).
(18)
To simplify computation, the logarithm is commonly applied to this equation. Thus, the
loss is deﬁned as the negative log-likelihood of the data:
l(θ) = −
N
X
i=1
log p(yi, xi; θ).
(19)
The maximum likelihood method facilitates ﬁnding the set of parameters ¯θ under which
the data are most likely.
3.2.3
Neural Networks
In this section, we brieﬂy introduce the basic principles of artiﬁcial neural networks, their
training, and interpretations (Section 3.2.3.1). We then discuss the properties that distin-
guish recent deep learning approaches from traditional networks (Section 3.2.4). Finally, we
introduce convolutional and recurrent architectures that will be used throughout our work
(Sections 3.2.4.1 & 3.2.4.2).
3.2.3.1
Artiﬁcial Neural Network
A Neural Networks (NN) is deﬁned as a group of connected units named neurons organized
in layers. The output value of a neuron is called its activation and depends on a set of
parameters, and on the values of the other neurons to which it is connected. Originally
inspired by biological neurons, McCulloch and Pitts proposed a ﬁrst mathematical model
in 1943 [222] in which each neuron performs a non-linear transformation of inputs x ∈RN,
such that
o = φ
 N
X
i=1
wixi + b
!
,
(20)
where φ is a non-linear activation function, xi
=
{x1, x2, ..., xN} is the input vector,
wi = {w1, w2, ..., wN} is the vector of weights and b the bias term. In seminal works, the
function used for φ is the sigmoid activation, or the hyperbolic tangent (tanh) (see Table
1). A signiﬁcant limitation of these two functions is their saturation for large input values,
causing the gradient to approach nearly zero. This undesirable behavior hinders the ability
of the network to learn effectively, as elaborated in Section 3.2.3.2.
Various commonly used activation functions documented in the literature are presented
in Table 1.
Additionally, the Softmax function, f(x)i =
exi
P
j exj , is typically used in the output layer
for multiclass classiﬁcation tasks. It transforms the output logits into normalized proba-
bilities that sum to one, facilitating the interpretation of the network’s predictions as class
probabilities.
To form a complete Artiﬁcial Neural Networks (ANN), simple non-linear functions are
composed to create a more complex, non-linear approximator. The initial layer represents
the input, the ﬁnal layer is the output, and the intervening layers are termed hidden. The


<!-- ===== page 91 ===== -->

70
state of the art
Name
Function
Characteristics
Sigmoid
fσ : x →1/(1 + e−x)
Common for binary classiﬁcation
Squashes values to (0, 1).
Tanh
σ : x →(e2x −1)/(e2x + 1)
Maps input values to (-1, 1)
Helps with zero-centered gradients.
ReLU
σ : x →max(0, x)
Effective for the vanishing gradient problem.
Leaky ReLU
σ : x, α →max(αx, x)
Addresses the dying ReLU problem allowing
a small negative slope for negative inputs.
Swish
σ : x →x/(1 + e−x)
Smooth, non-monotonic activation function.
Table 1: Some usual activation functions.
size of a layer is determined by its number of neurons, while the depth of the network
corresponds to the number of layers. Figure 11 illustrates a standard connectivity structure,
where neurons between adjacent layers have full pairwise connections, but no connections
within the same layer.
Neuron
Hidden Layers
Input
Depth
Ouput
Figure 10: Deﬁnition of a neuron (left) inside a feed-forward neural network (right).
In a feed-forward network (Multi-Layer Perceptron (MLP)) with depth L, each layer l is
represented as a vector hl ∈RMl, where Ml is its size. For 0 < l < L, the layer parameters
consist of a weight matrix Wl ∈MMl,Ml−1(R) and a bias term bl ∈RMl. The activation
of its m-th unit is given by hl
m = φ
 Wl
mhl−1 + bl
m

, where φ is the non-linear activation
function.
Following our previous notations, we can see that each layer is parameterized by a set
Θ = {W, b} of weights and biases. Overall, the parameters of the network are
θ =
L
[
l=1
θl with θl = {Wl, bl} .
(21)
Hence, following our formal deﬁnitions, NN can also be seen as parameterized functions
fθ : X →Y acting as an approximator to produce an expected answer ˆy to each input x
ˆy ≈y = fθ (x) .
(22)
To minimize the difference between the output of the network ˆy and the desired output
y, we can employ the iterative process of Gradient Descent (refer to Section 3.2.2.1). This in-


<!-- ===== page 92 ===== -->

3.2 neural audio synthesis
71
volves iteratively reducing the approximation error by deﬁning the optimization problem
as follows:
f∗
θ = argmin
θ
, L(ˆy, y),
(23)
where L is a loss function, which measures our approximation error (Section 3.2.1.4).
3.2.3.2
Backpropagation
A NN computes a complex function as a composition of simpler functions. Backpropagation
efﬁciently calculates the gradient of a NN by recursively applying the chain rule of deriva-
tion. For a series of layers indexed from l = 0 to L + 1, where hL+1 is the output and h0 is
the input, the gradient with respect to a parameter θ in layer k is given by
δhl
δθ (θ) =
δhl
δhl−1 (hl−1(θ))δhl−1
δθ
(θ).
(24)
For a speciﬁc parameter θk in layer k,
δLX,Y
δθ
(θk) =
L+1
Y
r=k
δhr
δhr−1 (hr−1(θk)).
(25)
As depicted in ﬁgure 11, in the forward pass the outputs of layers k to L + 1 are computed.
In the backward pass, these values are evaluated in the derivative, applying backpropaga-
tion recursively from the end to the beginning. Efﬁcient backpropagation techniques are
detailed in [203].
Forward
Backward
Figure 11: Computational graph for the forward and backward pass.
3.2.4
Deep Neural Networks
Recently, NN have become widespread, driven by the expansion of the deep learning ﬁeld.
While fundamentally relying on the same core theoretical principles, deep learning allows
for an increased depth of networks. The success of modern deep learning is underpinned
by two crucial factors. Firstly, leveraging extensive datasets with millions of samples con-
tributes to variance reduction. Secondly, expansion of neural network parameters, made
possible by substantial computing power from GPU clusters, minimizes biases. The in-
creased depth enables the learning of hierarchical features and complex representations,
enhancing the model’s capacity to capture intricate relationships within the data [200].
However, this pursuit of increased depth brings numerous challenges. One problem is
the occurrence of vanishing gradients [22], where gradients decrease signiﬁcantly when mov-


<!-- ===== page 93 ===== -->

72
state of the art
ing back through many layers during backpropagation. This issue poses a severe obstacle
to convergence [163]. Furthermore, this method results in the paradox of "overparameter-
ization," where state-of-the-art models often have more parameters than the sample size
[14], potentially causing overﬁtting to the training data (see Section 3.2.2.3).
To counteract these challenges, regularization techniques (see Section 3.2.2.3) prevent
memorization of datasets and have been identiﬁed as crucial to ﬁnding optimal solutions
by simplifying the optimization process [7], improving the generalization capacity of NN
and the training process. We brieﬂy introduce the most successful strategies that differen-
tiate modern deep techniques from traditional NN approaches.
advanced activation functions.
Modern architectures usually utilize activation
functions such as Rectiﬁed Linear Unit (ReLU) and its variants (see Table 1). ReLU mitigates
issues such as vanishing gradients and accelerates convergence by allowing the model to
learn more efﬁciently [230]. It improves generalization and speeds up training by avoiding
saturation as sigmoid units, helping to improve the ﬂow of gradients [190].
weights initialization.
This regularization method affects the performance of neu-
ral networks throughout training, guarantees steady convergence, and addresses issues re-
lated to gradients. Notably, He [143] and Xavier/Glorot [125] initialization are commonly
used methods. He initialization is beneﬁcial for ReLU-based activations as it initializes
weights by sampling random values from a Gaussian distribution. Xavier initialization
is designed for tanh and sigmoid activations to maintain a consistent activation variance
throughout layers.
batch normalization.
Batch normalization [163, 278] is a regularization technique
that normalizes the inputs of each layer within a neural network, minimizing internal
covariate shift and accelerating training convergence. By denoting µB, σ2
B the mean and
variance of a given batch input xi that we want to normalize, we compute
xi ←−γ xi −µB
q
σ2
B + ϵ
+ β.
(26)
It normalizes activations by subtracting the mean and dividing by the standard deviation
of the batch, introducing learnable scaling and shifting parameters. This operation allows
to ensure that the input to each operation is Gaussian, which permits higher learning
rates and reduces the strong dependence on initialization. It has proven to be effective
in addressing vanishing or exploding gradient issues, enabling deeper and more stable
neural networks to be trained.
dropout.
An important obstacle in training neural networks is the absence of a clear
understanding of the calculations performed by each unit. This ambiguity can result in
hidden connections between elements.
To address this issue, dropout [305] effectively
disrupts these by stochastically masking different segments of the computation at each
training step. It prevents neurons from co-adapting, making the network learn stronger
features and enhancing overall performance in generalization. It acts as a form of ensemble
learning, as each iteration involves a different subset of neurons, leading to a diverse set
of learned features.


<!-- ===== page 94 ===== -->

3.2 neural audio synthesis
73
data augmentation.
By artiﬁcially increasing the diversity of the training dataset
(e.g. introducing information loss, transformations and noise addition) the model becomes
more robust by exposing it to a broader range of variations in the data [297]. This regu-
larization technique makes the model more resilient to the variations encountered during
inference.
transfer learning.
The process of training a model demands large amounts of data
and substantial time investments. Consequently, capitalizing on preexisting weight conﬁg-
urations gleaned from extensive datasets that have undergone lengthy training durations
can be advantageous and boost performance on a related task.
gradient clipping.
Another technique to address the challenge of exploding gradi-
ents, particularly in very deep networks or RNN (see Section 3.2.4.2), is gradient clipping.
During backpropagation, gradients can grow exponentially, causing instability and making
it difﬁcult for the model to converge. Gradient clipping limits the magnitude of gradients
by rescaling them when they exceed a predeﬁned threshold, ensuring more stable updates
to the network’s parameters. This method helps to maintain a steady optimization process,
especially when working with non-linear activations and deep architectures [242].
3.2.4.1
Convolutional Neural Network
Parametric functions allow models to adapt and learn from data. Yet, conventional para-
metric functions face limitations when dealing with high-dimensional data, like images or
audio signals. While fully connected NN are versatile, they fall short with structured data
because they struggle to efﬁciently capture local patterns [128]. This constraint led to the
creation of Convolutional Neural Network (CNN), a specialized architecture designed to
excel in tasks that involve grid-like data structures, such as images and spectrograms [202].
They leverage convolutional layers and shared weight schemes to efﬁciently extract hier-
archical characteristics, allowing them to identify spatial and temporal patterns in input
data [199].
general presentation
In CNN, convolution denoted by the ⋆operator replaces gen-
eral matrix multiplication. In each CNN layer, a set of N ﬁlters or kernels convolves across
the input. Represented as kl
nn ∈[1; N] for layer l, these kernels share a consistent kernel
size. The convolution of these N kernels across a d-dimensional input x produces N d-
dimensional outputs, termed feature maps denoted as al
nn ∈[1; N]. The computation of the
n-th activation map in layer l for input x is expressed as:
al
n =
M
X
m=1
kl
n ⋆xm + bl
n.
(27)
Here, bl
n represents the bias term for the n-th feature map in layer l. Illustrated in Fig-
ure 36, the feature map corresponding to kernel n results from the sum of d-dimensional
discrete convolutions between kernel n and each d-dimensional data xmm ∈[1; M], along
with a bias b. Thus, a convolutional layer is a 3-dimensional tensor h ∈TN,I,J(R), where
N denotes the number of feature maps, and I and J represent the width and height of the
maps.
The complete expression of the convolution operation also strongly depends on other
hyperparameters such as the padding, which involves adding zeros to each side of the


<!-- ===== page 95 ===== -->

74
state of the art
2.96 -1.84 -0.92 0.20
1.81
0.85 -0.53 -2.01 -0.21 -1.51
-0.63 -0.68 -0.60 -0.38 1.48
1.16
1.13
-1.34 -0.45 -0.94
-0.82 0.66 0.84 0.19
0.15
Kernel 
Layer
Layer
2.96 -1.84 -0.92 0.20
1.81
-1.51
-0.21
-2.01
-0.53
0.85
-0.63 -0.68 -0.60 -0.38 1.48
-0.94
-0.45
-1.34
1.13
Figure 12: Computation of a convolutional layer (right) based on a kernel (left).
input, or the stride, corresponding to the step size when sliding the kernel over the input.
These hyperparameters signiﬁcantly inﬂuence the convolutional operation’s behavior and
output.
Convolutional operations generate extensive data, requiring the use of pooling layers
for aggregation and downsampling. The pooling methods, such as the max pooling [341],
involve ﬁnding the highest value within each speciﬁc area. The combination of layers
effectively reduces repetitive information, improving translation invariance and computa-
tional efﬁciency [284]. Reducing the number of features helps address overﬁtting, which
improves the ability of the model to generalize to new data.
properties
Convolution plays a crucial role in improving ML systems by utilizing
sparse interactions, parameter sharing, and equivariant representations. CNN exhibit sev-
eral key properties that make them particularly efﬁcient in various applications, including
image and audio processing. One fundamental characteristic is their ability to achieve
spatial translation invariance, facilitated by sparse interactions between units in adjacent
layers. Unlike MLP, where each unit is fully connected to all inputs, CNNs limit connections
to a localized region of the input, deﬁned by the kernel size, allowing for sparse interac-
tions. This local connectivity, along with max-pooling operations, imparts robustness to
spatial translations of the input data [20]. Moreover, these networks automatically learn
hierarchical features through multiple convolutional and pooling layers, which is essential
for tasks requiring the understanding of patterns at different levels of abstraction. Further-
more, CNNs employ a weight-sharing mechanism, where the kernels share weights across
different regions of the input. This approach enhances parameter efﬁciency, as the net-
work can recognize similar patterns in diverse parts of the data using a reduced number
of parameters compared to fully-connected networks.
In the context of audio processing, CNNs have proven to be effective in a range of tasks,
including speech recognition, music genre categorization, and detection of sound events.
Hershey et al.’s work on audio representations using CNNs [150] and Piczak’s research on
environmental sound classiﬁcation [246] exemplify the successful application of CNNs in
audio-related tasks.
3.2.4.2
Recurrent Neural Network
RNN are a family of models made to process sequential data, showcasing proﬁciency in ap-
plications such as speech recognition [277] and translation [334]. The inherent capability
of RNN to model correlations over successive computations, facilitated by recurrent con-
nections, makes them effective tools for temporal problems, essentially providing a form of


<!-- ===== page 96 ===== -->

3.2 neural audio synthesis
75
memory. Notably, RNN have demonstrated efﬁcacy in learning high-level musical concepts
such as chord sequences [34].
general presentation
The core concept of RNN involves incorporating recurrent
loops to retain information over time steps. Given a sequence X = {xt}, where xt represents
the input at time t, dependencies between elements are managed through a recurrent
hidden state ht at each time step, as depicted in Figure 13. The hidden state ht is updated
recursively using a non-linear function φθ parametrized by θ. Formally,
ht =



φθ(x0)
if t = 0.
φθ(ht−1, xt)
otherwise.
(28)
Here, ht represents the hidden state at time t, and the function φθ updates the hidden
state based on the previous hidden state ht−1 and the current input xt.
Output
Hidden
Input
=
...
Figure 13: Unfolded representation of a simple RNN, showing the propagation of the hidden state
over successive time steps.
Despite the straightforward architecture, basic RNN encounters challenges in effectively
capturing long-term dependencies, particularly when faced with scenarios involving high-
dimensional input data. Their remarkable effectiveness comes from their skill in capturing
short-term dependencies in sequential data.
properties
The loss function L across all time steps is deﬁned as the sum of losses at
each time step as
L(by, y) =
Ty
X
t=1
L(by<t>, y<t>).
(29)
The gradient propagation at each time point T involves calculating the derivative of the
loss L with respect to the weight matrix W
∂L(T)
∂W
=
T
X
t=1
∂L(T)
∂W

(t)
.
(30)
A notable drawback of RNN is the challenge of capturing long-range dependencies due
to the vanishing/exploding gradient problem [22]. Gradient clipping, capping the maxi-
mum value for the gradient or its norm (see Section 3.2.4), can mitigate this issue. Gating
mechanisms denoted as Γ can also be introduced at different points in an RNN. These gates
include the update gate Γu (controls the importance of the past), relevance gate Γr (deter-


<!-- ===== page 97 ===== -->

76
state of the art
mines information to be dropped), forget gate Γf (decides whether to erase a cell), and
output gate Γo (controls cell output).
gru, lstm, and bidirectional rnns
Specialized recurrent architectures, including
Gated Recurrent Unit (GRU) [52] and Long-Short Term Memory (LSTM) [154], have been
developed to address limitations inherent in basic RNN structures. These models improve
the ability to capture long-term dependencies through the integration of gating mecha-
nisms. An LSTM, utilizing all four gates, can maintain a cell state, storing information
over extended time spans. In contrast, a GRU reﬁnes the recursive formula by introducing
gates and streamlines the computations by omitting the output gate. Additionally, Bidirec-
tional RNN [292] offers a solution to capture dependencies throughout the input sequence,
combining forward temporal mechanisms with a backward RNN that processes the input
sequence in reverse. This architecture has proven particularly effective, as demonstrated
in applications such as speech recognition [130].
Expanding on basic machine learning principles that we have presented, the upcoming
section on deep audio synthesis takes advantage of the strengths of various architectural
approaches: MLPs [128], well-known for their ability to capture complex nonlinear relation-
ships, constitute a cornerstone; CNNs [200] are essential for extracting hierarchical features,
allowing for the identiﬁcation of complex patterns. Finally, RNNs [154], which are tailored
to model sequential data, play a crucial role.
3.2.5
Deep Generative Models
The development of artiﬁcial intelligence in the ﬁeld of audio processing takes a signiﬁ-
cant step forward with the rise of deep generative models [28]. Conventionally based on
machine learning algorithms designed speciﬁcally for classiﬁcation goals, recent advance-
ments usher in a new era where deep learning techniques, fueled by progress in areas
like unsupervised learning [152], extend their scope beyond classiﬁcation and start being
utilized for generative purposes. Prominent instances involve the use of deep generative
models for creating text [258], images [129], audio [270], and video content [313]. This shift
from conventional, hand-crafted techniques underscores the versatility of deep generative
models as potent tools for diverse creative synthesis endeavors, reshaping the contours of
what is achievable in the realm of DL applied to generative audio processing.
3.2.5.1
Contextualization and importance of generative models for audio synthesis
Deep generative models are a powerful subset of deep learning networks that reveal hid-
den patterns in data in order to generate new samples that mirror the distribution of the
training data. Unlike traditional learning goals focused on discriminating labeled inputs
(like classiﬁcation) or estimating mappings (as regression), generative models are designed
to replicate the underlying statistics of observed data. Their impressive expressive capa-
bilities are due to their thorough understanding of the data space structure. In audio
application, the importance of using deep generative models lies in their ability to tackle
issues found in conventional methods. Generative models, in contrast to rule-based or de-
terministic approaches, offer a probabilistic structure that enables the creation of diverse
and realistic audio content. They work with speciﬁc instances, labeled x, taken from a
ﬁnite dataset X that represents an underlying probability distribution p(x). The purpose
of the generation models is to create an approximate distribution pθ(x) with adjustable


<!-- ===== page 98 ===== -->

3.2 neural audio synthesis
77
parameters θ, which closely approximates the true distribution p(x). Then, sampling from
pθ(x) after learning is possible. In contrast, a discriminative model would be trained to pre-
dict the most likely output y for a given input x, using a conditional distribution denoted
p(y | x).
The inherent stochasticity of generative models enables the creation of new and unseen
examples outside of training data [264], fostering creativity in music composition and
sound design [270]. Moreover, deep generative models show great promise in tackling
challenges associated with limited data availability. While conventional approaches may
face difﬁculties with small labeled audio datasets, generative models offer unsupervised
or semi-supervised learning abilities, allowing for efﬁcient learning from smaller datasets.
However, when speciﬁc control over the generated output is needed, such as generating
samples conditioned on particular attributes (e.g., genre or instrument type), labeled data
is still required [185]. This distinction may limit the potential applications of generative
models in areas with scarce annotated audio examples [185].
Learning hierarchical representations in deep generative models offers the beneﬁt of ex-
tracting abstract features at various levels of granularity [128, 154, 200]. This is particularly
advantageous in audio processing, where complex structures exist across multiple time
and frequency scales. This capacity to capture both short-term temporal dependencies
and long-term contextual information allows generative models to produce more authen-
tic and contextually relevant audio content.
Their development is shaped by speciﬁc key qualities, often dependent on the particular
application. The model should produce realistic samples that closely resemble real-world
data, capable of fooling humans and statistical tests. Diversity is also essential, avoiding
monotony by generating a wide variety of samples within the target domain while main-
taining consistency. Controllability is also very important as it allows users to inﬂuence
the generation process to speciﬁc characteristics or styles. Lastly, efﬁciency is paramount,
requiring the model to strike an optimal balance between high-quality data production
and computational efﬁciency. It is essential to be mindful of limitation when employing
generative networks: different model families may not exhibit uniform performance across
all training and inference tasks. Diverse compromises in their abilities, alongside certain
presumptions about a speciﬁc dataset, have led to the development of a wide array of
generative networks. These models will be brieﬂy explained in the next section.
As a result, integrating deep generative models into audio processing and generation
brings about a signiﬁcant change, revealing new creative and practical opportunities while
also successfully addressing limitations seen in previous methods.
3.2.5.2
General Presentation of the Diverse Approaches
Each of the many families of generative models has distinct qualities that inﬂuence its
controllability, training time, model size, and real-time application.
In the category of sequential data models, Auto-regressive (AR) like PixelCNN [317] and
PixelRNN [318] deﬁne an explicit and computationally tractable density model, generat-
ing data component-wise. Famous approaches such as SampleRNN [225] build block of
RNN capturing dependencies at a particular timescale. Their model size escalates with
sequence length, impacting scalability and introducing challenges for real-time generation.
For audio synthesis, their extended training times and difﬁculties in precise control make
them less preferable. WaveNet [239] leverage CNN and their parallel processing capacity
for rapid training with autoregressive principles but encountering sequential generation
challenges during inference due to the absence of training data for predicting previous


<!-- ===== page 99 ===== -->

78
state of the art
time steps. Moreover, autoregressive models lack the capability to autonomously learn
unsupervised representations, resulting in the absence of an intrinsic feature space.
Similarly, transformer-based architectures —originally designed for language processing
(e.g. Generative Pre-trained Transformer (GPT)13 and Bidirectional Encoder Representa-
tions from Transformers (BERT) [80])— are autoregressive models that have demonstrated
remarkable adaptability for generative tasks.
Their attention mechanisms [319] enable
efﬁcient parallelization, suggesting potential suitability for real-time applications. While
transformers excel at capturing sequential dependencies [6, 158], they face similar chal-
lenges to other autoregressive models, such as increased computational intensity due to
their quadratic complexity, necessitating careful consideration of resources for deployment.
Furthermore, transformers operate as black boxes, posing interpretability challenges due
to their intricate internal mechanisms.
VAE [182] are a directed latent variable model within the family of explicit density mod-
els. They adopt an encoder-decoder structure to map input data into a latent space and
subsequently reconstruct the data. Noteworthy for their ability to strike a balance between
real-time performance and model size, VAE emerge as a ﬁtting choice for audio applications.
They show promise in generating diverse and structured content, allowing for controlled
manipulation of audio characteristics through the latent space [264]. Those latent variable
models ﬁnd signiﬁcant utility in domain transformations and feature interpolations, such
as in blending distinct timbres or expanding pitch ranges of instruments [209], these mod-
els learn from data in an unsupervised or semi-supervised manner. Additional noteworthy
work include Vector Quantized-Variational AutoEncoder (VQ-VAE) [316], primarily focused
on speech, and MusicVAE [270], which uses MIDI.
Conversely, GAN [129] is another signiﬁcant category that includes a generator and dis-
criminator trained adversarially.
GAN are proﬁcient in producing high-quality samples,
although they may require extended training durations. Within the realm of audio syn-
thesis, GAN demonstrate promise in producing highly realistic soundscapes and music.
Control can be achieved by conditionally generating and manipulating the latent space, as
demonstrated by [228]. Compared to autoregressive models and some VAE architectures,
GANs provide speed and better control over global conditioning through latent variables,
as shown in works like WaveGAN [85] and GANSynth [92]. Hybrid methods such as
Adversarial Autoencoders (AAE) [212] merge the advantages of both Autoencoders (AE)
and GANs, improving generative abilities.
Flow-based models use reversible transformations to change basic distributions into
more complex ones, guaranteeing accurate normalization of the transformed distribution
and providing rich posterior approximations. They show potential in real-time applica-
tions, including audio synthesis. Effective application of Normalizing Flows (NF) requires
careful consideration of the complexity of the model and the training time [241, 263]. These
models provide a balance between tractable likelihoods and feature learning, facilitating
representation learning and efﬁcient likelihood estimation. This enables NF models to ac-
cess latent data features for generation conditioning while potentially capturing a more
accurate representation of the data distribution.
However, it is essential to note that
their computational intensity may impact real-time feasibility [183]. [238] demonstrates
a remarkable application of NF in audio generation by utilizing Inverse Autoregressive
Flow (IAF) for parallel generation, surpassing vanilla WaveNet [239] in efﬁciency by a
substantial margin. Additional notable models are ClariNet [248] and non-autoregressive
WaveGlow [254].
13 https://chat.openai.com/


<!-- ===== page 100 ===== -->

3.2 neural audio synthesis
79
Score-based and diffusion-based generative models [153, 303], including Denoising Dif-
fusion Probabilistic Models (DDPMs), have emerged as potent techniques to generate high-
resolution images and audio. They use a Markov chain to iteratively convert a simple
distribution into the desired distribution through a denoising process. During training,
the model learns the parameters of this diffusion process, enabling the generation of high-
ﬁdelity samples, such as in DiffWave [187] and Moûsai [287]. Despite their efﬁcacy, these
models face challenges related to computational complexity, which limits their scalability
for extensive datasets or complex models. Additionally, the inference process requires a
substantial number of steps, slowing down operation and restricting their use in real-time
or interactive scenarios. Latent diffusion models such as [101] mitigate this limitation by
applying the diffusion process to an encoded latent representation of the data.
In the context of this thesis, detailed exploration will focus on VAE and GAN due to their
capabilities in modeling complex distributions and generating high-ﬁdelity audio content.
Harnessing the power of latent representations, these models surpass traditional meth-
ods in capturing the diverse and subtle nuances found in audio data while maintaining
a lightweight architecture. This exploration will thoroughly examine their architecture,
training dynamics, and potential for controllable and real-time generative tasks. Although
other models are valuable, they will not be detailed within the scope of this work which
primarily focuses on the development of stand alone musical instruments.
3.2.5.3
Variational Autoencoders
Input
Output
Latent code
Encoder
Decoder
Figure 14: Auto-encoder architecture. x is en-
coded into a latent space z.
The
decoder aims to reconstruct an esti-
mation ˆx from z.
auto-encoders.
The AE, an unsupervised
architecture introduced for dimensionality re-
duction [152], is designed to learn an efﬁcient
encoding z for unlabeled input data x. Compris-
ing two interconnected models, as illustrated in
Figure 14, the encoder Eφ transforms input data
into a latent code z, providing a condensed rep-
resentation. Simultaneously, the decoder Dθ re-
constructs outputs from z to closely match the
original inputs. This latent code acts as a com-
pressed abstract representation, offering a sim-
pler and higher level space for analysis or gen-
eration, thus enhancing the expressiveness of the model.
The auto-encoder behavior is
formalized by z = Eφ(x) and ˆx = Dθ(z), where the encoder and decoder functions are pa-
rameterized by φ and θ. Training involves optimizing encoding and decoding functions,
denoted as E∗and D∗, by minimizing the reconstruction error L between x and ˆx through
the equation
E∗, D∗= arg min
φ,θ
L(x, Dθ(Eφ(x))).
(31)
The auto-encoder’s smaller-dimensional latent space prompts the network to capture es-
sential variations in the dataset. However, its determinism results in a point-wise mapping,
limiting the potential of all latent positions for reconstructions and raising concerns about
generalization. To overcome this, the goal is to establish a smooth mapping to the latent
space z for continuous generation. To generate meaningful data, each input is mapped to a
distribution p(z | x) in the latent space rather than a single point, following the Variational
Inference (VI).


<!-- ===== page 101 ===== -->

80
state of the art
variational inference.
VI empowers auto-encoders to learn an encoding distribu-
tion, p(z | x), by organizing data in a continuous space. This distribution facilitates the gen-
eration of new data by navigating the latent space using a decoding distribution p(x | z).
VI approximates the conditional density of latent variables given the observed ones by
optimizing a family of densities over the latent variables [29].
Encoding involves the conditional density p(z | x) of latent variables z given the observed
input x, expressed as p(z | x) = p(z,x)
p(x) .
The challenge lies in determining p(x) by integrating out z from the joint probability, as
expressed in:
p(x) =
Z
p(x | z)p(z)dz.
(32)
To achieve this, we need to know both p(x | z), the probability of generating x with a given
latent variable z, and the marginal distribution p(z) of the latent variables. However, distri-
butions that are expressive enough typically cannot be solved through a closed analytical
form.
To address this, VI relies on optimization, assuming the existence of a simpler approxi-
mate distribution q(z | x) from a family Q. Each distribution q(z) ∈Q approximates p(z | x),
and the aim is to minimize the difference with the exact posterior distribution using the
Kullback-Leibler (KL) Divergence (DKL) deﬁned by
DKL[q(z | x) ∥p(z | x)] = Eq(z)[log q(z | x) −log p(z | x)].
(33)
The previously intractable integration (Eq. 32) becomes an optimization problem:
q∗(z | x) = arg min
qφ(z)∈Q
DKL[q(z | x) ∥p(z | x)],
(34)
where qφ ∈Q denotes a parametric probability distribution. Minimizing the KL divergence
involves optimizing the parameters φ ∈Φ to provide the best approximation of p(z | x)
within Q. The choice of the family Q determines both the quality of the approximation
and the complexity of optimization, requiring a careful balance between ﬂexibility and
simplicity [26].
By applying Bayes’ rule, p(z | x) is replaced in Equation 33, resulting in the Evidence
Lower Bound (ELBO):
L(q) = Ez

log p(x | z)

−DKL

q(z | x) ∥p(z)

.
(35)
The ELBO is a lower bound for the evidence log p(x), given by
log p(x) = L(q) + DKL

q(z | x) ∥p(z)

.
(36)
Maximizing the ELBO addresses the original variational problem, turning the optimiza-
tion into
q∗(z | x) = arg min
qφ(z)∈Q
DKL[q(z | x) ∥p(z | x)]
(37)
= arg max
qφ(z)∈Q
L(q).
(38)


<!-- ===== page 102 ===== -->

3.2 neural audio synthesis
81
Finally, optimization relies on parametric functions qφ(z) with φ ∈Φ and pθ(z) with
θ ∈Θ, leading to the ELBO expression:
L(θ, φ) = Eqφ(z)

log pθ(x | z)

|
{z
}
reconstruction
−DKL

qφ(z | x) ∥pθ(z)

|
{z
}
regularisation
.
(39)
This consists of a reconstruction term optimizing likelihood and a regularization term
minimizing the KL divergence, addressing reconstruction error and ensuring the proximity
of qφ(z | x) to pθ(z). The prior p(z) ∼N(0, 1) is a common choice for generating new data.
variational auto-encoders.
VAE extend classic auto-encoders, as depicted in Fig-
ure 15, incorporating variational inference to achieve a continuous latent space. The en-
coding process optimizes qφ(z | x) to map data x into the latent space, while the decoding
step generates x from a latent conﬁguration z using pθ(x | z). The encoder produces pa-
rameters, µ(x) and Σ(x), for the multivariate Gaussian probability density qφ(z | x). The
decoder takes samples from this density, producing a reconstruction ˜x. Training involves
a gradient descent on the ELBO in Equation 39, which serves as a loss function.
Encode
Decode
Latent Space
Input
Output
Sampling
Figure 15: Architecture of a VAE with sampling in the latent space.
In VAE, the challenge is to balance two objectives: to maximize mutual information
for accurate reconstruction and to enforce independence for effective regularization. The
reconstruction term seeks to maximize the mutual information between the input data (x)
and the latent representation (z). In contrast, the regularization term aims to enforce the
independence between these variables.
Authors in [151] introduce a parameter β, which acts as a control to balance the trade-off
between faithful reconstruction and robust latent regularization. When β increases beyond
1, the model tends to exhibit less entanglement in its latent dimensions, although at the
cost of potentially sacriﬁcing the quality of reconstruction.
Latent variable models ﬁnd signiﬁcant application in domain transformations and fea-
ture interpolations, offering valuable insights such as music smooth interpolation. How-
ever, due to this inherent conﬂict between reconstruction and regularization, VAEs often
produce blurry results.
Adjusting β or removing the regularization term can enhance
detail in generated samples but at the expense of losing information about the latent dis-
tribution, limiting the model use to simpler reconstructions.
3.2.5.4
Generative Adversarial Networks
GAN [129] are implicit generative models that are being recognized for their ability to create
realistic synthetic data. At its core, a GAN consists of two neural networks: a generator (G),


<!-- ===== page 103 ===== -->

82
state of the art
responsible for producing synthetic data, and a discriminator (D), tasked with assessing
the authenticity of the generated samples. Illustrated in Figure 16, the generator aims
to generate data x from a noise variable input z that is indistinguishable from the real
distribution. Simultaneously, the discriminator strives to enhance its ability to differentiate
between real and fake data by estimating the probability that a sample originates from the
real dataset. The interplay between these networks unfolds in a dynamic training process
through adversarial training. The generator, which lacks direct access to training samples,
must comprehend the data distribution solely through the error signal provided by the
discriminator, although the discriminator assesses both real and modeled data.
Generator
Discriminator
Fake
Real
Noise Vector
Real/Fake
Prediction
Figure 16: Illustration of the dynamic interplay between the generator (G) and discriminator (D) in
a GAN framework.
On one front, the discriminator is trained to maximize the probability that x ∼p(x) orig-
inates from the dataset, thereby maximizing Ex∼p(x)[log D(x)]. In addition, it aims to as-
sign a probability close to zero for a fake sample x ∼pz(z) by maximizing Ez∼pz(z)[log(1 −
D(G(z)))]. In contrast, the generator attempts to deceive the discriminator by minimizing
these objectives. Consequently, D and G participate in a min-max game, encapsulated in
the objective function:
min
G max
D L(D, G) = Ex∼px)

log D(x)

+ Ez∼pz(z)

log(1 −D(G(z)))

.
(40)
Because the GAN framework allows freedom in the structure of z, the generator has
the ﬂexibility to use it in a complex way, with different dimensions not necessarily corre-
sponding to the semantic features of the data [51]. Furthermore, despite their remarkable
success, the training process of GANs presents signiﬁcant obstacles. Issues such as mode
collapse, training instability, and hyperparameter sensitivity all play a role in making it
difﬁcult to achieve the best possible performance from a GAN. Mode collapse occurs when
the generator of a GAN only creates a small number of outputs, not capturing the full
range of data distribution.
This constraint leads to a shortage of variety in produced
examples, impeding the GAN’s capacity to accurately represent the complexity of actual
data. Training instability makes the training process more difﬁcult by causing oscillations
that disrupt convergence. This can result in abrupt failures or unpredictable actions while
training, hindering the ability to achieve a consistent and reliable model. The sensitivity
to hyperparameters increases the complexity, highlighting the importance of tuning pa-
rameters such as learning rates, network structures, and regularization parameters. Small
adjustments in these hyperparameters can signiﬁcantly affect the performance of the GAN.
In order to tackle these difﬁculties, alternative formulations like Wasserstein GAN (WGAN)
[13] have been developed. WGAN improves training stability by adding the Wasserstein dis-
tance metric to the GAN objective function, addressing issues of mode collapse and training
instability. Moreover, different versions such as the hinge GAN [193] offer varied interpre-
tations of discriminator and generator loss to improve training stability and boost overall


<!-- ===== page 104 ===== -->

3.3 challenges of neural audio synthesis
83
resilience of the GAN. The real world application of GAN requires the use of certain strate-
gies such as weight-clipping or incorporating gradient penalties [133]. These techniques
contribute to the stability of the training process and further improve the performance of
GAN in generating realistic and diverse samples.
In summary, when it comes to training dynamics, VAE are typically more reliable due to
their clear probabilistic modeling. On the other hand, GAN pose more obstacles, resulting
in a more difﬁcult training process. The distinction in latent space characteristics is also
noteworthy. VAE creates a seamless and organized latent space with a probabilistic expla-
nation, which allows seamless transitions between data points. On the other hand, the
latent space of GAN is not as organized, but they are able to effectively capture intricate
data patterns, resulting in a wide range of natural and authentic results. When deciding
between VAE and GAN, the decision depends on the speciﬁc needs of the task.
VAE are
preferred when a structured latent space is crucial, helping with tasks such as generating
interpretable data or imposing missing values. Conversely, GAN are the preferred choice
for tasks that require high-quality, diverse sample generation where capturing intricate de-
tails is paramount. Exploring the characteristics of various generative model approaches,
particularly VAE and GAN, has laid the foundation for comprehending their distinct roles
in audio synthesis.
3.3
challenges of neural audio synthesis
3.3.1
General Overview
The ﬁeld of neural sound creation sits where technology and creativity meet, providing
new opportunities for creating immersive and realistic audio encounters. However, this
ﬁeld presents numerous challenges and complexities that require a thorough examination
and innovative solutions.
3.3.1.1
Audio Quality and Metrics
Capturing the subtleties and realism of natural sounds poses a signiﬁcant challenge. The
goal of neural audio synthesis is to mimic the complexity and richness present in acoustic
environments, musical instruments, and human voices. Addressing the details of timbre,
dynamics, and spatial characteristics is essential to achieve a high level of ﬁdelity, but
it represents a arduous task. In addition, complexity increases with the expressiveness
of synthesized audio, which requires understanding patterns and accurately reproducing
them to convey emotions, musical styles, and nuances. Hence, a crucial part of enhancing
audio synthesis technologies involves creating reliable evaluation metrics that can measure
the accuracy and quality of synthesized audio effectively.
Mathematical metrics and subjective human evaluations are two separate methods for
assessing the quality of audio. Analytical metrics provide quantitative measures that are
objective and can be automated, making them efﬁcient and cost-effective. They provide
an in-depth understanding of particular aspects of audio quality, which is beneﬁcial for
detailed analysis. Distance-based metrics, for example, assess the disparity between the
original and generated data, either by comparing their representations or the density of
their probability distributions. Meanwhile, spectral convergence quantiﬁes the mean differ-
ence between the original and generated spectrograms. In the ﬁeld of perceptual features,
their consistency can be measured by using the Spearman Rank-Order Correlation. Cy-


<!-- ===== page 105 ===== -->

84
state of the art
cle Consistency guarantees stability and coherence by verifying that the produced audio
closely resembles the original input when synthesized and reconstructed [342]. However,
they might not fully grasp the subtleties of human perception and might have difﬁculty
aligning with subjective experiences. Conversely, Mean-Opinion Score (MOS) evaluations
rely on subjective human evaluations, offering a comprehensive and human-oriented eval-
uation of audio quality considering the intricacies of human perception and preferences.
However, they are time-consuming and expensive and can be inﬂuenced by individual vari-
ability and biases. Additionally, MOS might not have enough detail to identify particular
audio problems and might not be able to cope with small differences. Automated adap-
tations of certain human evaluations, like the Just Noticeable Difference (JND), are used
to measure the smallest noticeable difference between two audio signals [214] and com-
pare synthesized audio with the original for accuracy. In addition, metrics such as Fréchet
Audio Distance (FAD) [180] have been used to capture perceptual differences between real
and generated audio distributions, providing a more comprehensive assessment of audio
quality.
Typically, a combination of analytical and perceptual metrics is often used to take advan-
tage of the strengths of each method, resulting in a more thorough grasp of audio quality.
Although these metrics are effective in evaluating ﬁdelity, clarity and naturalness, assess-
ing subjective and artistic aspects of synthesized audio, such as expressiveness, creativity,
and emotional impact, remains an ongoing challenge (see Chapter 6).
3.3.1.2
Data and Training
The high quality and diversity of the dataset greatly affects the quality of the generated
audio and should accurately reﬂect the desired audio content. A varied and carefully
selected dataset helps the model learn a wide range of characteristics and patterns. It is
crucial to overcoming challenges such as limited training data due to size constraints or
representation biases. Moreover, ensuring the proﬁciency of the model in handling diverse
and unseen scenarios becomes particularly crucial for effective generalization in audio
generation. The task of adapting to various tones, styles, or genres presents complexities,
limiting the effectiveness of the model in real-world applications where encounters with
diverse audio content are frequent.
To address these challenges, various solutions are available, as seen in Section 3.2.4. One
of the primary difﬁculties in audio modeling is the scarcity of labeled data, which arises for
two main reasons: obtaining annotations is often time-consuming and costly, and certain
audio characteristics are difﬁcult to describe objectively. As a result, non-supervised or
semi-supervised approaches are often necessary to bypass the need for extensive labeling
and extract meaningful semantic representations indirectly.
Dataset augmentation enriches training data, while regularization techniques such as
dropout or weight decay encourage a more generalized learning approach, fostering a bal-
anced and adaptable audio model less prone to biases, an essential feature for real-world
applications. Additionally, transfer learning [343] accelerates the adaptation of models
to diverse audio scenarios by leveraging pre-trained models or knowledge from related
domains. Complementary techniques such as zero-shot [335] and few-shot learning [323]
further enhance generalization, allowing models to handle new classes or scenarios with
minimal labeled data, reinforcing ﬂexibility in working with unfamiliar audio content.


<!-- ===== page 106 ===== -->

3.3 challenges of neural audio synthesis
85
3.3.1.3
Computational Aspects
While deep learning methods yield impressive results in audio synthesis, a signiﬁcant chal-
lenge lies in the extensive complexity and substantial size of the models employed. Deep
networks, often comprising billions of parameters, amplify this complexity in pursuit of
heightened accuracy.
This considerable scale introduces challenges in both the utiliza-
tion and comprehension of these models. Moreover, their substantial computational and
memory demands render them impractical for implementation in consumer-embedded
systems used in audio applications. Striking a balance between computational complexity
and real-time responsiveness remains a prevalent obstacle in the development of neural
audio synthesis systems. For instance, MusicGen [63] model family includes versions rang-
ing from 300 million to 3.3 billion parameters. Similarly, Stable Audio [101] model employs
a U-Net architecture with approximately 907 million parameters.
Deep architectures frequently exhibit profound overparameterization, where most pa-
rameters could be removed without signiﬁcant performance loss [19]. This overparameter-
ization appears to be essential for effective training, allowing the optimization process to
navigate a simpler landscape [14]. Although pruning has been proposed to eliminate less
relevant weights and reduce model size [201], it often yields modest compression ratios to
preserve accuracy [208]. The lottery ticket hypothesis suggests the existence of highly efﬁ-
cient sparse subnetworks within large models, already present at initialization, which can
potentially achieve similar or higher accuracy when trained in isolation and re-organized
to earlier epochs [111, 112]. In the audio domain, [99] leverage this hypothesis on gener-
ative models and [100] also apply it to Music Information Retrieval (MIR) tasks. See our
work on the subject in the Appendix C.
3.3.1.4
Environmental Aspects
In relation to the computational aspect just discussed, the increase in complex architectures
to create audio and their high computational requirements raise concerns about energy
efﬁciency and environmental consequences [86]. The impressive complexity and scale of
these models lead to increased energy consumption during both training and inference,
raising signiﬁcant yet often underestimated sustainability concerns in the ﬁeld. Recent
research has highlighted the substantial environmental impact of training large neural
networks. For instance, [310] estimate that training a single large deep learning model,
such as a transformer with hundreds of millions of parameters, can generate as much
carbon dioxide as ﬁve American cars over their entire lifetimes, depending on the energy
source and hardware used.
One key factor driving these concerns is the reliance on large-scale GPU clusters, which
consume signiﬁcant amounts of electricity. The environmental consequences of increased
energy consumption are particularly signiﬁcant as AI becomes more popular in the music
and entertainment sectors, where the creation and processing of audio in almost real time
are essential to creative processes.
Thus, the need for more energy-efﬁcient solutions
becomes paramount.
Numerous approaches have been suggested to address these environmental issues. Ef-
forts are being made to investigate model compression methods, such as pruning, quan-
tization, and knowledge distillation, to decrease model size without compromising per-
formance. For example, [137] showed in their work that pruning is able to considerably
decrease the number of parameters in a model, resulting in gains in energy efﬁciency in
both the training and inference stages. We invite again the interested reader to consult our
previous work on audio model compressions in the Appendix C. Another promising av-


<!-- ===== page 107 ===== -->

86
state of the art
enue is the use of low-power hardware designed speciﬁcally for AI applications. Research
into neuromorphic computing and more efﬁcient hardware architectures such as Tensor
Processing Unit (TPU) [171] is aimed at reducing the energy required for training and infer-
ence. TPU, for instance, are optimized for machine learning tasks, offering an alternative to
traditional GPU with lower power consumption and higher efﬁciency in speciﬁc workloads.
Among all these challenges, the development of standalone musical instruments relying
on generative models confronts two signiﬁcant hurdles. Achieving real-time performance
with generative models presents a technical challenge, requiring lightweight algorithms
and efﬁcient hardware implementation. The model must generate audio outputs instan-
taneously, responding to user input without noticeable latency, to maintain the ﬂuidity
and responsiveness expected in musical performance. Moreover, ensuring engaging cre-
ative control adds another layer of complexity. The interface must provide intuitive and
expressive tools for users to interact with the generative model effectively. This entails
designing interfaces that enable users to explore and manipulate various parameters in
real-time, empowering them to shape the sonic output according to their artistic vision.
In the following section, we will dive into these two primary challenges, exploring exist-
ing strategies and techniques to address them effectively within the context of developing
musical instruments based on generative models.
3.3.2
Real-time models
Developing generative embedded models for musical applications requires addressing
several critical factors, including real-time generation and maintaining a lightweight, em-
beddable architecture. Among the state-of-the-art models, only a few explicitly focus on
achieving these goals. In this section, we explore three noteworthy models: NSF [322],
Differentiable Digital Signal Processing (DDSP) [93], and RAVE [44].
NSF and DDSP stand out by incorporating signal processing principles, which enable
more efﬁcient and frugal networks that aim to balance high-quality audio generation with
reduced computational demands. These signal-informed approaches potentially lead to
faster real-time synthesis, although their practical implementation may vary. RAVE, while
not explicitly signal informed in the same way, uses Pseudo Quadrature Mirror Filter
(PQMF) to reduce the computational load by splitting the audio signal into subbands. This
technique helps to make the model lighter and may contribute to real-time capabilities.
These models not only showcase advances in audio generation, but also underscore
the signiﬁcance of balancing real-time capabilities with the practicality of integration into
various contexts.
3.3.2.1
Neural Source Filter
Text-To-Speech (TTS) synthesis has advanced through end-to-end architectures and neural
network-based waveform models, with WaveNet [239] standing out for directly modeling
waveform distributions. The vocoder version of WaveNet, which converts acoustic features
into waveforms, outperforms other vocoders in pipeline TTS systems. However, its original
AR structure leads to slow waveform generation, prompting the development of faster
methods such as Parallel WaveNet [238] and ClariNet [248].
In response to these challenges, [322] proposes the NSF model, inspired by classical
speech modeling techniques such as the source-ﬁlter model, which separates excitation
(source) from spectral shaping (ﬁlter).
This approach, rooted in traditional signal pro-


<!-- ===== page 108 ===== -->

3.3 challenges of neural audio synthesis
87
cessing, offers computational advantages by focusing on key components of speech pro-
duction.
NSF employs a differentiable waveshaping synthesizer, where a source module
generates a sine-based excitation signal with a speciﬁed fundamental frequency (F0), and
a dilated-convolution-based ﬁlter module transforms this excitation into the speech waveform.
Crucially, as a non-AR model, NSF can generate waveforms at least 100 times faster than AR
models like WaveNet, without relying on previously generated samples, allowing efﬁcient
parallelization and real-time applicability. While autoregressive models historically suf-
fered from slow sequential generation, recent advances have signiﬁcantly improved their
efﬁciency [176]. These developments reduce the performance gap between AR and non-AR
approaches, making the trade-offs between model choice increasingly nuanced.
The model transforms an acoustic feature sequence c1 into a speech waveform ob1, us-
ing three key components: the source module, the ﬁlter module, and the condition module.
The condition module processes the input acoustic features, including the fundamental
frequency (fb) and the spectral features (sb) for each speech frame. It upsamples fb, du-
plicating it for every time step within the b-th frame, and feeds it to the source module.
Concurrently, c1 undergoes processing via an LSTM (see Section 3.2.4.2) and a convolu-
tional layer. This processed information is then upsampled and sent to the ﬁlter module.
The source module generates a sine-based excitation signal e1 from the fundamental fre-
quency sequence f1, where ft = 0 denotes unvoiced segments. The excitation is generated
as a combination of sine waves and optional harmonic tricks:
e<0>
t
=



α sin
PXt
k=1 2πfk 1
Ns + φ

+ nt,
if ft > 0.
1
3σnt,
if ft = 0.
(41)
where nt ∼N(0, σ2) is Gaussian noise, φ ∈[−π, π] is the initial phase, and Ns is the
waveform sampling rate.
The ﬁlter module, which uses dilated convolution blocks similar to Parallel WaveNet, pro-
cesses both the excitation signal and the acoustic features. Training is based on minimizing
the spectral amplitude and phase distances, implemented efﬁciently through the Discrete
Fourier Transforms (DFT). This loss function is particularly effective in matching human
perceptual requirements for speech synthesis.
Although the NSF model achieves impressive results, the authors note opportunities for
improvement. Simplifying dilated convolution blocks, for example, could enhance com-
putational efﬁciency, and exploring classical speech modeling techniques such as glottal
waveform excitation or multiband processing might lead to further advancements. These im-
provements could make the model even more efﬁcient and applicable to a broader range
of audio synthesis tasks.
3.3.2.2
Differentiable Digital Signal Processing
Many neural synthesis models generate waveforms directly using techniques such as
strided convolution or Fourier-based methods. Although effective, these approaches of-
ten introduce biases, including phase misalignment and spectral leakage. AR waveform
models provide greater ﬂexibility but entail signiﬁcant trade-offs, requiring larger net-
works and suffering from exposure bias during generation. In contrast, vocoder-based
or oscillator-driven synthesizers produce audio by directly generating waveforms from
expert-designed components. These systems leverage domain knowledge and hand-tuned
heuristics to derive interpretable synthesis parameters such as loudness and frequency.
While neural networks have shown promise in modeling these pre-extracted parameters,


<!-- ===== page 109 ===== -->

88
state of the art
they lack true end-to-end learning capabilities. As a result, their realism is limited by
the need for manual parameter tuning and the absence of gradient ﬂow throughout the
synthesis process.
To overcome these limitations, the Differentiable Digital Signal Processing (DDSP) frame-
work [93] utilizes deep learning techniques to model and process audio signals in a fully
differentiable manner. As an example of a DDSP model, the authors implement a differ-
entiable version of Spectral Modeling Synthesis (SMS) [296], which combines an additive
synthesizer (summing sinusoids) with a subtractive synthesizer (ﬁltering white noise).
The ﬂexibility of the DDSP library does not restrict the choice of generative models, and
the authors adopt an AE architecture as the backbone for learning a compact and meaning-
ful representation of audio data. Unlike VAE, which introduce stochastic latent variables,
the DDSP model employs a deterministic latent space. The model parameterizes key com-
ponents of digital signal processing, such as ﬁlters, oscillators, and envelopes, making each
component differentiable and allowing for end-to-end training. The overall architecture is
depicted in Figure 17.
Multi-Scale Spectrogram Loss
F0
Loudness
Encoder
Decoder
Target 
Audio
Synthesized 
Audio
Harmonic
Audio
Filtered
Noise
Reverb
+
Figure 17: Autoencoder architecture.
Red components are part of the neural network architec-
ture, green components are the latent representation, and yellow components are non-
trainable synthesizers and effects. Components with dashed borders are not used in all
of the experiments.
This approach diverges from conventional AE setups by incorporating DDSP components
and employing a decomposed latent representation. In the supervised AE, the loudness
and fundamental frequency are directly extracted from the audio, while the optional en-
coders capture residual information (e.g. timbre). In contrast, the unsupervised variant
replaces the fundamental frequency extractor with a ResNet architecture, allowing the
model to directly infer pitch and other features without explicit supervision. The decoder
then maps the extracted features to control parameters for audio synthesis, minimizing the
reconstruction loss. By integrating the latent fundamental frequency directly into the syn-
thesizer, the model achieves enhanced ﬂexibility and performance across diverse datasets.
Despite no speciﬁc attempts to minimize model size, DDSP models have signiﬁcantly
fewer parameters than models like WaveNet [239] or GANSynth [92]. Initial experiments
with very small models (240k parameters, 300 times smaller than the WaveNet Autoen-
coder) produced slightly less realistic output compared to full models, but still showed
promising quality for low-latency applications, even on Central Processing Units (CPUs) or
embedded devices.
The authors employ a multiscale spectral loss, inspired by the work on the NSF model
[322], to compare the magnitude spectrograms of the original and synthesized audio Si
and ˆSi across various FFT sizes i. This approach captures differences across multiple fre-


<!-- ===== page 110 ===== -->

3.3 challenges of neural audio synthesis
89
quency resolutions and time scales, making it more aligned with human auditory per-
ception. The loss considers both the L1 differences between these spectrograms and the
differences between their logarithms, with weighting by α. The total reconstruction loss
is obtained by summing these spectral losses Li, capturing the discrepancies at different
spatial-temporal resolutions:
Li =
Si −ˆSi
 + α
log Si −log ˆSi
 .
(42)
The DDSP framework proves to be a highly versatile tool for musicians14 due to its real-
time generation capabilities and expressiveness. By allowing independent control over
loudness and pitch, the model facilitates alteration of samples along perceptual axes, in-
terpolation between data points, and extrapolation to novel conditions not encountered
during training. With loudness and pitch explicitly controlled by f(t) and l(t), respec-
tively, the model leverages residual z(t) to encode timbral characteristics, allowing timbre
and acoustic transfer between audio samples.
3.3.2.3
RAVE
Modeling raw waveforms poses persistent challenges due to the computational intensity
of deep generative models, their reliance on low sampling rates, the absence of explicit con-
trol, and limitations on the range of possible signals. However, the RAVE model [44] offers
a breakthrough by enabling fast and high-quality audio waveform synthesis at sampling
rates of up to 48kHz. This is made possible through the use of multiband decomposition
of the raw waveform, using a PQMF bank [338], which reduces the temporal dimensionality
of the data, hence allowing for more efﬁcient processing. Unlike previous approaches such
as DDSP [93] presented above, the RAVE model targets unsupervised modeling of various
audio signals. RAVE is shown in Figure 18.
Multiband
Encoder
 Discriminator
Decoder
Multiband
Stage 1
Representation Learning
Stage 2
Adversarial Fine-tuning
Multiband
Encoder
Decoder
Multiband
Multiband Spectral
Distance
| |
sg
Figure 18: Overall architecture of the RAVE approach [44]. Blocks in blue are the only ones opti-
mized, while blocks in gray are ﬁxed or frozen operations.
Training involves a two-stage process.
First, the representation learning stage focuses
on training the latent space, while the subsequent adversarial ﬁne-tuning stage enhances
synthesis quality. In the initial phase, the goal is to learn pertinent features for the latent
14 https://magenta.tensorﬂow.org/ddsp-vst


<!-- ===== page 111 ===== -->

90
state of the art
space by optimizing the multiscale spectral distance S(., .) [93]. This distance metric sums
the Frobenius and L1 norms, calculated across various scales of the STFT, deﬁned as
S(x, y) =
X
n∈N
∥STFTn(x) −STFTn(y)∥F
∥STFTn(x)∥F
+ log(∥STFTn(x) −STFTn(y)∥1)

,
(43)
where N is a set of scales, STFTn is the amplitude of the STFT with window size n and
hop size n/4, and ∥.∥F, ∥.∥1 are the Frobenius norm and L1 norm, respectively.
The encoder and decoder are trained to minimize the loss LVAE derived from the ELBO
(Eq. 39), replacing the reconstruction term with −E [log pθ(x | z)] = E[S(x, ˆx)], where ˆx
corresponds to the reconstructed signal. The full loss function becomes
LVAE(x) = E[S(x, ˆx)] + β · DKL[qφ(z | x) ∥p(z)].
(44)
Once this loss converges and the latent representation stabilizes, the encoder is frozen,
and the model enters the adversarial ﬁne-tuning stage.
Here, a GAN-based architecture
reﬁnes the synthesized audio quality.
The learned latent space from the ﬁrst stage is
treated as a base distribution for the GAN, and the decoder learns to generate more realistic
signals by optimizing the Hinge loss Lg
Lg = −Ez[D(ˆx)],
(45)
where D is the discriminator.
To ensure the synthesized signal ˆx does not diverge too much from the ground truth x,
the model continues minimizing the multiscale spectral distance while adding the feature
matching loss LFM [193]
LFM =
L
X
i=1
1
Ni
∥D(i)(x) −D(i)(ˆx)∥1,
(46)
where D(i)(x) and D(i)(ˆx) are the feature maps of the i-th layer of the discriminator.
The complete objective loss for the decoder during the second stage is:
Ldec = LVAE + Lg + LFM.
(47)
Finally, a post-training analysis divides the latent space between informative and unin-
formative parts using Singular Value Decomposition, allowing for dimensionality reduction.
This technique offers direct control over the trade-off between reconstruction ﬁdelity and
representation compactness.
Unlike previous works [93], the RAVE synthesis method excels at unsupervised modeling
of various audio signals. Its real-time capability, achieved via PQMF-based multi-band pro-
cessing, makes it suitable for applications such as timbre transfer and signal compression,
and its lightweight architecture allows it to run on a standard laptop CPU.
3.3.3
Quest for Control
Developing creative deep learning-based generative models for audio synthesis necessi-
tates not only high-quality generation but also providing users with meaningful control
over the output. The size and complexity of these models pose signiﬁcant challenges for
their interpretability and consequently for their widespread adoption. While they exhibit


<!-- ===== page 112 ===== -->

3.3 challenges of neural audio synthesis
91
impressive capabilities, understanding how they generate speciﬁc sounds and unraveling
the inner mechanisms of these complex models is critical for reﬁning their performance.
Ensuring a minimum level of intuitive control over the output is crucial to preserve the cre-
ative process of artists and musicians and to seamlessly integrate neural audio synthesis
into diverse artistic workﬂows (See Chapter 2).
Control mechanisms empower artists and practitioners to shape the generated content,
bridging the gap between automated generation and creative expression. Various tech-
niques have been developed to enhance control in generative models, including condi-
tional generation, attribute manipulation, and adversarial training. While some models
allow users to manipulate every aspect of the synthesis process directly, akin to playing
a traditional instrument, others generate audio unconditionally, leaving most decisions to
the system. There is an increasing need for adaptable systems that combine the exten-
sive knowledge modeled by deep networks with the ﬂexibility to shape audio outputs in
real-time.
Here, we explore approaches to control in generative models that are particularly rel-
evant to this thesis. We focus on methods that offer attribute-based control, latent space
manipulation, and conditioning mechanisms, providing a comprehensive overview of the
quest for control in audio generation.
3.3.3.1
Conditional Generative Models
Conditional generative models extend standard generative frameworks by incorporating
conditioning variables into the generation process, enabling control over speciﬁc attributes
of the output. Two prominent types of conditional generative models are Conditional Vari-
ational Autoencoders (CVAE) and Conditional Generative Adversarial Networks (CGAN).
conditional variational autoencoders
CVAE extend the VAE framework by in-
corporating conditioning variables into both the encoder and decoder [304]. In the context
of audio synthesis, conditioning variables could represent attributes like pitch, timbre,
or instrument type.
The CVAE architecture modiﬁes the standard VAE by conditioning
the latent variables on additional information c. The encoder approximates the posterior
qφ(z | x, c), and the decoder reconstructs the input conditioned on both the latent variable
z and the conditioning variable c:
x ∼pθ(x | z, c).
(48)
The objective function extends the standard VAE loss to include the conditioning variable:
LCVAE = Eqφ(z | x,c)[−log pθ(x | z, c)] + DKL[qφ(z | x, c) ∥p(z | c)].
(49)
CVAE have been used for controllable music and speech synthesis, allowing for manip-
ulation of speciﬁc attributes. For example, [209] utilized CVAE for timbre control by con-
ditioning on instrument type, enabling the generation of sounds with desired timbral
characteristics. Additionally, conditioning on style embeddings allows for style transfer
between different musical domains.
conditional generative adversarial networks
CGAN introduces condition-
ing information into both the generator and discriminator [228], enabling control over gen-
erated outputs. In audio synthesis, this allows for the generation of sounds with speciﬁc
attributes or characteristics.


<!-- ===== page 113 ===== -->

92
state of the art
The generator receives both noise z and conditioning variable c: ˆx = G(z, c).
The discriminator is trained to distinguish real data from generated data while consid-
ering the conditioning variable: D(x, c).
The adversarial loss encourages the generator to produce samples that are not only
realistic but also consistent with the conditioning variable. In the audio domain, models
like GANSynth [92] generate high-ﬁdelity audio with control over pitch and instrument
by conditioning the generator on these attributes.
3.3.3.2
Fader Networks
Fader Networks [195] offer a simple and efﬁcient method in the ﬁeld of attribute-based
control for generative models, allowing direct manipulation of desired attributes in the
generation process. This is achieved through an adversarial training scheme that forces
the encoder to learn representations invariant to varying attributes, enabling smooth ma-
nipulation without affecting other aspects of the output.
As depicted in Figure 19, the core idea of Fader Networks is to disentangle the latent
representation z of an input x from the attribute vector y, enabling the modiﬁcation of y
while preserving the content encoded in z. The architecture consists of an encoder E that
maps the input x to the latent space, and a decoder G that reconstructs the input from the
latent code z and the attribute y:
ˆx = G(z, y).
(50)
Encoder
Decoder
Adversarial Component
Inference Model
Groundtruth
Predictions
 Discriminator
Auto-Encoder Feedback
Discriminator Feedback
Encoder Adversarial Feedback
Figure 19: Main architecture of Fader Networks [195]. An (image, attribute) pair (x, y) is given as
input. The encoder maps x to the latent representation z; the discriminator is trained to
predict y given z whereas the encoder is trained to make it impossible for the discrim-
inator to predict y given z only. The decoder should reconstruct x given (z, y). At test
time, the discriminator is discarded and the model can generate different versions of x
when fed with different attribute values.
To ensure that the latent representation z is independent of the attribute y, an adversarial
discriminator D is introduced. This discriminator attempts to predict the attribute y from
the latent code z, while the encoder aims to prevent this prediction, thereby making the
latent z attribute-invariant.
reconstruction loss
The encoder and decoder are trained to minimize the recon-
struction loss Lrec, ensuring that the reconstructed output ˆx closely matches the input x:
Lrec = |x −ˆx|2 .
(51)


<!-- ===== page 114 ===== -->

3.3 challenges of neural audio synthesis
93
adversarial loss
The discriminator D is trained to correctly predict the attribute y
from the latent code, optimizing the loss Ldis:
Ldis(θdis | θenc) = −Ex∼p(x) [log pdis(y | E(x))] ,
(52)
where θenc denotes the encoder parameters, θdis those of the discriminator, and pdis(y|E(x))
represents the discriminator’s estimated probability of the attribute vector y given the la-
tent representation E(x).
Simultaneously, the encoder is trained to prevent the discriminator from predicting the
attribute by maximizing the discriminator’s loss (or equivalently, minimizing the negative
loss):
Ladv(θenc | θdis) = −Ex∼p(x) [log pdis(y | z)] .
(53)
Alternatively, when dealing with binary attributes, the encoder’s adversarial loss can
involve predicting the complement of the attribute:
Ladv(θenc | θdis) = −Ex∼p(x) [log pdis(1 −y | z)] .
(54)
total loss function
The total loss for the encoder and decoder combines the recon-
struction loss and the adversarial loss:
Lenc = Lrec + λadvLadv.
(55)
where λadv is a hyperparameter that balances the inﬂuence of the adversarial loss.
During training, the discriminator and the encoder-decoder are updated alternately. The
discriminator aims to correctly predict the attribute from z, while the encoder seeks to
make z attribute-invariant by fooling the discriminator. This adversarial setup encourages
the encoder to produce a latent representation that is disentangled from the attribute y.
Consequently, at inference time, manipulating the attribute y allows for controlled modiﬁ-
cation of the output ˆx, without affecting other content encoded in z.
While effective, the original Fader Networks are designed for binary and static attributes.
However, the underlying principle can be extended to categorical attributes, even though
this was not explicitly demonstrated in the original paper. In the context of audio gen-
eration, where attributes can be continuous and time-varying, further modiﬁcations are
needed. Handling continuous attributes requires adapting the discriminator to perform
regression rather than classiﬁcation and adjusting the adversarial loss accordingly.
Overall, Fader Networks provide a framework for attribute-based control by enforcing
attribute invariance in the latent space through adversarial training. This approach fa-
cilitates the manipulation of speciﬁc attributes in the generated output while preserving
other characteristics, making it a valuable method for applications that require intuitive
and controllable generative models. The adaptability of Fader Networks to continuous
and temporal attributes broadens their applicability in audio synthesis, where nuanced
control over sound parameters is essential.
3.3.3.3
Other Control Methods in Generative Models
While the previous sections focus on methods particularly relevant to this thesis, numerous
other approaches have been developed to introduce control in generative models. These
methods leverage different architectures and techniques to achieve controllable and expres-
sive audio generation.


<!-- ===== page 115 ===== -->

94
state of the art
autoregressive and transformer-based models
Autoregressive models gener-
ate sequences by modeling the conditional distribution of each element given the previous
ones. Control is introduced by conditioning the model on additional inputs, allowing ma-
nipulation of the generation process. WaveNet [239] exempliﬁes this approach by allowing
both global and local conditioning. Global conditioning involves attributes that apply to
the entire sequence, such as speaker identity in TTS synthesis. Local conditioning includes
time-varying features such as linguistic features or fundamental frequency contours, en-
abling ﬁne-grained control over the generated audio.
Transformer-based models, leveraging self-attention mechanisms, have been successful
in capturing long-term dependencies in sequences. In Music Transformer [158], the model
effectively generates coherent musical pieces with long-term structure by attending to
distant elements in the sequence. However, explicit control mechanisms in such models
are often limited.
Recent advancements have focused on incorporating control into Transformer architec-
tures. MuseNet [243] generates music with long-term coherence and allows conditioning
on style, composer, and instrumentation. Similarly, MusicGen [63] conditions on text de-
scriptions to generate corresponding music, showcasing control via natural language in-
puts. By integrating conditioning signals with Transformer architectures, these models
facilitate more intuitive and ﬂexible control over the generated content. In the domain of
sample synthesis, [231] proposes using neural audio codec language models for the auto-
matic generation of sample-based musical instruments based on text or reference audio
prompts.
control in diffusion models
Diffusion models have recently shown impressive
results in image and audio generation, modeling complex data distributions through a
gradual denoising process. Incorporating control into these models is an active area of
research, aiming to guide the generation process toward the desired attributes.
Dance Diffusion [229] introduced controlled audio generation by conditioning diffusion
models on symbolic music representations, enabling generation of music that follows spe-
ciﬁc chord progressions or melodies. Techniques such as classiﬁer guidance [82] employ
an auxiliary classiﬁer to inﬂuence the diffusion process, aligning the generated output
with speciﬁc attributes or constraints.
Demerlé et al. [77] propose a method that combines explicit control and style transfer us-
ing latent diffusion models. By separating local and global information to capture musical
structure and timbre respectively, they leverage diffusion autoencoders to extract semantic
features and build two disentangled representation spaces. An adversarial criterion and a
two-stage training strategy enforce this disentanglement. Their model can generate audio
matching a timbre target while specifying structure either through explicit controls (e.g.,
MIDI inputs) or another audio example. This approach uniﬁes control and style transfer
within a single model, advancing the capabilities of diffusion-based audio generation.
Moûsai [287] extends diffusion models by introducing conditioning input, allowing con-
trol over aspects like melody or instrumentation. By conditioning the diffusion process
on desired attributes, these models can generate audio that adheres to speciﬁc musical
characteristics.
These advancements in diffusion models demonstrate the potential to combine powerful
generative capabilities with controllable synthesis, opening new avenues for expressive
audio generation.


<!-- ===== page 116 ===== -->

3.3 challenges of neural audio synthesis
95
latent space manipulation techniques
Manipulating the latent space of gen-
erative models provides another avenue for control. By learning disentangled represen-
tations, speciﬁc dimensions of the latent space correspond to interpretable attributes, en-
abling users to adjust these attributes directly.
Variational Autoencoders (VAEs) can be encouraged to learn disentangled representa-
tions through methods like β-VAE [151], which modiﬁes the weight of the Kullback-Leibler
divergence term in the loss function. This encourages the latent variables to capture inde-
pendent factors of variation in the data.
In the context of audio, Engel et al. [90] proposed using latent space manipulation for
musical transformations.
By learning a critic function in the latent space, they enable
conditional sampling through gradient-based optimization, allowing for transformations
such as pitch shifting or timbre morphing.
Latent space arithmetic allows for operations like interpolation and vector arithmetic,
where moving in speciﬁc directions in latent space results in meaningful changes in the
output. For instance, in music generation, interpolating between latent codes can create
smooth transitions between musical styles or instruments.
However, achieving consistent and interpretable changes through latent space manip-
ulation remains a challenge. Disentanglement is difﬁcult to enforce and the relationship
between latent variables and perceptual attributes may not be straightforward. Recent
work seeks to address these challenges by combining latent space manipulation with ex-
plicit conditioning or adversarial training to improve control over speciﬁc attributes.
other approaches
Several other methods have been explored to introduce control
in generative models.
RL, for example, ﬁne-tunes generative models based on reward
signals that embody desired attributes, as shown by Jaques et al.
[166], who applied
RL to sequence generation to encourage outputs with speciﬁc characteristics. Despite its
potential, RL often struggles with training stability and computational complexity, which
can limit its scalability.
In contrast, rule-based and constraint-based generation incorporates domain-speciﬁc
knowledge to guide the model output. For example, DeepBach [134] enables the appli-
cation of compositional rules during music generation, producing results that adhere to
predeﬁned harmonic or structural guidelines. This approach is particularly effective for
tasks that require strict adherence to formal constraints, as it maintains musical coherence
by embedding established rules into the generative process. Meta-learning and few-shot
learning techniques further enhance the adaptability of generative models, enabling them
to adjust to new tasks or styles with minimal data.
Attention mechanisms have also played a signiﬁcant role in improving control by allow-
ing the model to focus on speciﬁc parts of the input or conditioning signals. In speech
synthesis, for example, models such as Tacotron [324] use attention to align text and audio
sequences, providing ﬁner control over elements like prosody and timing. This targeted fo-
cus enables models to produce outputs that are both context-aware and expressive, which
is essential in applications requiring nuanced generation.
These diverse strategies contribute to a more interactive, user-driven synthesis process,
but come with their own set of challenges and limitations. The balance of model complex-
ity, interpretability, and control remains an ongoing area of research.


<!-- ===== page 117 ===== -->

96
state of the art
3.3.3.4
Final Remarks
Despite signiﬁcant progress, several challenges remain in developing controllable genera-
tive models:
• Temporal Control: Achieving ﬁne-grained, time-varying control over the generation
process is essential for expressive audio synthesis. Models need to handle continuous
changes in attributes over time.
• Disentanglement: Learning representations where attributes are independently con-
trollable without affecting other aspects of the output remains challenging.
• Scalability: Balancing model complexity with real-time performance is critical for
practical applications, especially in live performance settings.
• User Interface: Designing intuitive ways for users to interact with control mecha-
nisms is important for adoption by musicians and sound designers.
Future research directions aim to address these challenges by exploring advanced con-
ditioning techniques, developing hybrid models that integrate different architectural ap-
proaches, and creating interactive systems capable of real-time responsiveness to user in-
puts. Speciﬁcally, enhancing temporal control mechanisms to allow for dynamic, continu-
ous manipulation of audio attributes can lead to more expressive and versatile generative
models. Additionally, incorporating domain knowledge from signal processing and music
theory can inform the design of more effective control mechanisms, facilitating disentan-
glement and ensuring that control attributes align with perceptually meaningful audio
characteristics.
In the subsequent chapters, we present our contributions towards these research direc-
tions. Chapter 4 introduces a novel model designed to enhance the control capabilities of
generative models, providing users with temporal control analogous to synthesizer knobs.
This model addresses the challenge of temporal control by enabling real-time, ﬁne-grained
manipulation of audio attributes. Chapter 5 details the development of the Neurorack, the
ﬁrst modular synth hardware interface that leverages deep learning for audio generation.
It exempliﬁes an intuitive user interface, integrating our controlled generative model into
a hardware setup that allows musicians and sound designers to interact seamlessly with
neural audio synthesis tools.


<!-- ===== page 118 ===== -->

4
E X PA N D I N G C O N T R O L
4.1
introduction
The quest for expressive and intuitive musical instruments has been essential to music
production, providing artists with a means to convey their artistic intent effectively. An
ideal instrument should offer extensive control and real-time interaction, as discussed in
Chapter 2, to facilitate seamless translation of creative ideas into musical material.
In
electronic music composition and live performances, the timbral properties of sound are
crucial in establishing the musical experience. Beyond pitch and loudness, the timbre,
often referred to as the "color" or "texture" of sound, provides the subtle qualities that
distinguish one sound from another [221].
Although deep generative models for audio synthesis have made signiﬁcant strides,
there remains a lack of integration of these models into creative workﬂows. This issue
mainly arises from the absence of expressive control mechanisms that enable real-time
interaction between musicians and these models. In this chapter, we address this gap
by introducing a deep generative audio model that provides expressive and continuous
descriptor-based control over timbre while remaining lightweight enough for embedded
real-time applications.
This introduction is divided into three subsections that aim to provide a comprehensive
understanding of the challenges and our proposed solutions: Context and Challenges
(4.1.1); Limitations of Existing Methods (4.1.2); and Motivation and Contributions (4.1.3).
4.1.1
Context and Challenges
The advent of deep learning has revolutionized various ﬁelds, with models like VAE [184]
and GAN [129] achieving remarkable success. These approaches have been applied to audio
synthesis, leading to signiﬁcant advances in the ﬁeld. High-ﬁdelity raw waveform synthe-
sis was achieved by early models such as SampleRNN [225] and WaveNet [238], but at a
signiﬁcant computational cost [99]. Subsequent approaches leveraged time-frequency rep-
resentations to signiﬁcantly reduce inference costs [193], yet they often lack the necessary
control features to be considered viable instruments for musicians.
In the realm of musical expression, pitch and loudness have been the primary focus
of control in audio synthesis models [91, 322]. Frameworks like DDSP [93] provide ex-
plicit control over these attributes, enabling the synthesis of realistic instrumental sounds.
However, timbre remains an underexplored dimension in controllable deep audio synthe-
sis. Given that timbre is fundamental to musical identity, especially in electronic music
where sound design is integral to composition and performance, there is a pressing need
to develop models that offer expressive control over timbral attributes [244].
More speciﬁcally, dynamic timbre manipulation is essential for musicians during per-
formance. Traditional instruments provide real-time control over sound parameters; for
97


<!-- ===== page 119 ===== -->

98
expanding control
example, wind instruments allow precise control over breath intensity, and string instru-
ments enable modulation through varying pressure on the strings.
Similarly, physical
interfaces such as knobs and sliders on electronic instruments such as synthesizers pro-
vide real-time control over sound parameters [267]. To emulate this level of interaction
in deep generative models, it is necessary to develop control mechanisms that are both
responsive and perceptually meaningful.
In the ﬁeld of digital musical instruments and human–computer interaction [159], sev-
eral studies have explored mapping methodologies that link user input to sound synthesis.
However, these approaches often depend on predeﬁned mappings, which may not gen-
eralize effectively to complex models such as deep neural networks. Consequently, there
is a growing need for models that inherently integrate control parameters, enabling more
natural and expressive interaction [104].
4.1.2
Limitations of Existing Methods
While current deep generative models have achieved signiﬁcant progress in audio synthe-
sis, they often lack the degree of control necessary for expressive musical performance. As
seen in Section 3.3.3, CVAE [304] and CGAN [228] introduce conditioning variables during
training and inference to guide the generation process. Notably, CVAE adds an attribute
vector as input to both the encoder and decoder to condition the generation [304]. However,
this approach can result in poor control abilities, as the model might ignore the condition-
ing inputs and rely solely on the latent representation to generate outputs. In the audio
domain, these approaches have been applied to control attributes like pitch or instrument
type [91, 322]. As a drawback, these models may struggle to capture the subtleties of
timbre, particularly when dealing with continuous and high-dimensional descriptors.
A controllable generative model should provide means of controls that have a signiﬁcant
impact on the generated sound while remaining disentangled. One of the main challenges
in achieving this for timbre control lies in its inherent complexity and multidimensional-
ity [221]. While it is possible to numerically compute audio descriptors to characterize
the timbre of a sound, these descriptors are often non-differentiable and can be highly cor-
related, making the disentanglement process more complex [244]. Models like DDSP [93]
provide some level of control over timbre through harmonic synthesis parameters, but
they are limited to speciﬁc types of sounds and may not generalize well to arbitrary audio
signals.
Fader Networks [195] (described in 3.3.3.2) present an innovative solution by disentan-
gling speciﬁc attributes from the latent representation through adversarial training. This
method allows for controlled manipulation of attributes in image generation tasks, en-
abling smooth interpolation between attribute values. Although manipulating real-valued
attributes has been demonstrated by earlier extensions of Fader Networks to symbolic
music generation [177], applying these approaches to raw audio synthesis for continuous,
high-level, and time-varying timbral control remains a challenge.
Furthermore, the RAVE model [44] (see 3.3.2.3) is a notable development in the ﬁeld
of real-time audio synthesis. As discussed previously, it enables high-quality waveform
synthesis with sampling rates up to 48kHz on a standard laptop CPU, and real-time in-
teractivity by leveraging the representational capabilities of VAE and the realism supplied
by GAN training. However, RAVE primarily focuses on generating or reconstructing audio
rather than providing explicit control over speciﬁc timbral characteristics. While it allows
for latent manipulation and transfer, the latent controls remain entangled and are difﬁcult
to directly associate with perceptually meaningful timbral attributes. As a result, achiev-


<!-- ===== page 120 ===== -->

4.1 introduction
99
ing ﬁne-grained control over non-differentiable timbral properties remains a challenging
task, limiting its applicability as an expressive musical instrument.
Therefore, several signiﬁcant drawbacks hinder the effectiveness of current approaches
in providing expressive ﬂexibility to artists. The absence of expressive timbre control is
a main limitation of existing models, which primarily focus on pitch and loudness with
only limited modulation of timbral attributes. As a result, musicians are limited in their
ability to dynamically shape the character of the sound during performance. Computa-
tional limitations also present a problem, as many models require substantial processing
power, making real-time interaction difﬁcult for live performances and creative workﬂows.
Moreover, timbre inherently poses a challenge due to its multidimensional and percep-
tually grounded nature, which makes it difﬁcult to model and control effectively within
deep learning frameworks.
4.1.3
Motivation and Contributions
As we have seen, modern deep learning techniques have revolutionized audio synthesis,
yet a gap persists between these advancements and the practical needs of musicians. Exist-
ing models often lack intuitive, continuous control over timbre, limiting their expressive-
ness and suitability for live performance. Our objective is to bridge this gap by developing
a novel deep generative model that offers musicians real-time, intuitive control over tim-
bral attributes, akin to manipulating a physical synthesizer.
To achieve this, we focus on integrating perceptually meaningful timbral descriptors
directly into the model architecture, enabling:
• Expressive Continuous Control: Enhance expressiveness in electronic music perfor-
mance by giving musicians signiﬁcant control over timbral features, similarly to a
synthesizer knob.
• Integration of Timbral Descriptors: Enable intuitive modiﬁcation of sound properties
by incorporating perceptually based timbral descriptors into deep generative models.
• Real-Time Interaction: Create a model that operates on common hardware (e.g. CPU
laptop) in real time, fostering live usage.
• Enhancing Creativity and Interaction: Leverage deep learning to foster greater cre-
ative expression and more intuitive interactions in digital musical instruments.
Inspired by Fader Networks, our approach involves actively disentangling signiﬁcant
timbral features in the latent space of RAVE using an adversarial confusion criterion. These
features are then reintroduced as conditioning inputs to the decoder, enabling continuous,
time-varying control analogous to the manipulation of control parameters on physical syn-
thesizer interfaces.
Speciﬁcally, our contributions are:
1. Extension of Fader Networks to Audio: In the context of raw audio synthesis, we
adapt the Fader Networks methodology to handle continuous and time-varying tim-
bral descriptors.
2. Integration with RAVE: We integrate the modiﬁed Fader Networks framework with
the RAVE model to create a lightweight, real-time capable system that offers expres-
sive timbre control.


<!-- ===== page 121 ===== -->

100
expanding control
3. Descriptor-Based Control Mechanism: We develop a control mechanism that fo-
cuses on perceptually meaningful timbral descriptors such as spectral centroid (bright-
ness), bandwidth (richness), sharpness, and boominess [244].
4. Independent Priors for Timbre Manipulation: By orthogonalizing descriptor-based
control attributes from the latent representation, we provide independent priors, en-
abling both timbre transfer and attribute transfer. This approach also allows control
over multiple aspects of timbre, such as spectral centroid, darkness, and boominess,
offering a set of perceptually meaningful control knobs. This ﬂexibility is crucial for
designing expressive and versatile musical instruments.
5. Evaluation: We evaluate our model on diverse datasets, including instrumental, per-
cussive, and speech recordings, demonstrating its ability to provide accurate and
expressive control over timbral attributes across various audio domains while main-
taining high-quality audio synthesis.1
In the following Section 4.2, we dive into the architecture of the proposed model, detail
the training procedures, and discuss the selection of timbral descriptors. We then present
in Sections 4.3 and 4.4 the experiments and evaluations that conﬁrm the effectiveness of
our approach, concluding with a discussion on the signiﬁcance of our results and future
research directions in Section 4.5.
4.2
methodology
In this section, we begin by providing an overview of our proposed method in Section 4.2.1,
followed by a detailed discussion in Section 4.2.2 on the selection of audio descriptors used
for the control. Finally, in Section 4.2.3, we describe the model architecture and training
procedure to enable expressive timbre control.
4.2.1
Overview of the Proposed Approach
To achieve our goal, we adapt the Fader Networks [195] (see Section 3.3.3.2) methodology
and merge it within the RAVE model [44] (see Section 3.3.2.3), accountable for its high-
quality audio synthesis and real-time capabilities.
Fader Networks originate from the image domain, where they enable manipulation of
speciﬁc attributes (e.g., age, gender) by disentangling these factors from the latent repre-
sentation through an adversarial training process. This is achieved by enforcing the latent
space to remain invariant to the selected attributes using an adversarial confusion criterion.
The attributes are subsequently reintroduced as conditioning inputs during decoding, en-
abling controlled and continuous manipulation of the desired characteristics.
In our work, we extend the Fader Networks methodology to handle continuous and
time-varying timbral descriptors pertinent to audio signals. We introduce an adversarial
discriminator into the latent space of the RAVE model during the representation learning
stage. The encoder is encouraged to generate a latent representation that is invariant to
these descriptors, and this discriminator is trained to predict the audio descriptors from
the latent representation. The encoder is forced by this adversarial setup to remove from
the latent space any information pertaining to the control attributes.
1 To complement the ﬁndings presented in this chapter, we have developed a companion website:
https:
//neurorave.github.io/neurorave/. It provides audio examples, extended experiments, and additional re-
sources that allow readers to experience the practical outcomes of our proposed model.


<!-- ===== page 122 ===== -->

4.2 methodology
101
During this process, the decoder receives audio descriptors as additional inputs, condi-
tioning the generation on these attributes. This design ensures that control over timbral
attributes is handled by the decoder, while the latent representation captures the remaining
characteristics of the audio signal. Such separation enables the independent manipulation
of timbral attributes without compromising the overall quality of the generated audio.
Similarly to RAVE, the training process consists of two stages:
1. Representation Learning Stage: The encoder, decoder, and latent discriminator are
trained jointly. The encoder learns to produce a latent representation that is invariant
to the control attributes, the decoder learns to reconstruct the audio signal using both
the latent representation and the control attributes, and the discriminator learns to
predict the control attributes from the latent representation.
2. Adversarial Fine-Tuning Stage: After the representation learning stage converges,
the encoder is frozen, and the decoder is ﬁne-tuned using adversarial training to
improve the quality of the generated audio.
Doing so, we provide a method that offers a new lightweight model with expressive
control over timbral qualities for real-time audio synthesis by effectively integrating the
Fader Networks approach into the RAVE model.
4.2.2
Audio Descriptors Selection
Quantitative assessments of the perceptual qualities of sound can be derived from audio
descriptors [244]. In our work, we select a set of timbral descriptors that are continuous,
perceptually meaningful, and locally computable - meaning they provide a value for each
frame of the signal - to enable temporal, descriptor-based control within our model. The
chosen descriptors are also designed to be pairwise independent, thereby facilitating the
disentanglement process.
We focus our work on the following timbral descriptors:
• Root Mean Square (RMS): Perceptually related to loudness, Root Mean Square (RMS)
measures the energy of the signal and is given by:
RMS =
v
u
u
t 1
N
N
X
n=1
x2(n)
(56)
where x(n) represents the discrete audio signal over N samples.
• Spectral Centroid: The spectral centroid affects a sound’s tonal quality and is related
to brightness. It represents the "center of mass" of the spectrum and is computed as:
C =
P
k fkS(k)
P
k S(k)
(57)
where fk is the frequency of bin k, and S(k) is the spectral magnitude at that bin.
• Spectral Bandwidth: This measures the spread of the spectrum around its centroid,
relating to the perceived richness or fullness of the sound:
B =
sP
k(fk −C)2S(k)
P
k S(k)
(58)


<!-- ===== page 123 ===== -->

102
expanding control
where C is the spectral centroid.
• Sharpness: Quantiﬁes the high-frequency content, inﬂuencing the perception of a
sound being "sharp" or "soft." Based on Fastl’s model, it is computed as:
S = 0.11
P
z g(z)zL(z)
P
z L(z)
(59)
where L(z) represents the loudness spectrum in Bark scale, and g(z) is a weighting
function that enhances the contribution of higher frequencies.
• Boominess: Deﬁnes how boomy or mufﬂed the sound is perceived by reﬂecting the
low-frequency content. It is computed as:
Bindex =
 X
i
W(i) · S(i)
!
·
P
f<280 Hz S(f)
P S(f)

(60)
where S(i) is the loudness spectrum in Bark scale, W(i) is a weighting function
emphasizing speciﬁc frequency bands, and the fraction accounts for the proportion
of low-frequency loudness relative to the total loudness.
The Audio Commons timbral models2 provided the descriptions for sharpness and
boominess and we capture their temporal ﬂuctuations by computing them frame-by-frame.
These descriptors were chosen because they highlight critical perceptual characteristics
that matter in musical settings, especially electronic music where timbre manipulation is
crucial. Musicians can intuitively modify the loudness, brightness, and spectral properties
of the sound by adjusting these descriptors.
In addition to being perceptually meaningful, the descriptors are chosen to be com-
plex to differentiate, ensuring that the model cannot trivially infer them from the latent
representation. This characteristic is crucial to the adversarial training process because it
motivates the encoder to clear the latent space of information pertaining to descriptors,
which makes disentanglement more efﬁcient.
By incorporating these audio descriptors into our model, we enable continuous, high-
level control over the timbral attributes of the generated audio, providing musicians with
an expressive tool for sound manipulation.
4.2.3
Model Architecture and Training Procedure
We detail here our model architecture and describe the training procedure, referencing the
equations previously deﬁned in Chapter 3.
4.2.3.1
Model Architecture
Our proposed architecture, illustrated in Figure 20, builds upon the foundational compo-
nents of RAVE, incorporating mechanisms inspired by Fader Networks to achieve continu-
ous control over timbral descriptors.
In the original RAVE model (components depicted in blue in Figure 20), the training pro-
cess is divided into two stages: a representation learning stage and an adversarial ﬁne-tuning
stage. The representation learning stage focuses on training the encoder and decoder to
2 http://github.com/AudioCommons/timbral_models


<!-- ===== page 124 ===== -->

4.2 methodology
103
fa
Multiband
Encoder
Fine-tuning
Discriminator
Decoder
Multiband
CONTROL
RAVE
Prior
 quantize 
Latent 
Discriminator
Figure 20: Overall workﬂow of our proposed method combining RAVE, Fader Networks, and joint
prior training. The original RAVE components are depicted in blue, while the additional
control components introduced in our approach are highlighted in yellow.
reconstruct the input audio signal, while the adversarial ﬁne-tuning stage improves the
quality of the generated audio.
To introduce control over timbral attributes (components highlighted in yellow in Fig-
ure 20), we add a latent discriminator Dattr to the latent space during the representation
learning stage, similar to Fader Networks [195]. This addition enforces the encoder to
learn a representation invariant to the chosen control attributes.
Our model introduces the following key components:
• Latent Discriminator Dattr: We introduce a latent discriminator (represented within
the yellow part in Figure 20) that takes the latent representation z as input and
predicts the timbral descriptors an. The discriminator aims to accurately estimate the
descriptors from the latent representation.
• Attribute-Invariant Encoder: The encoder E is trained not only to encode the in-
put audio into a latent representation but also to confuse the discriminator. This is
achieved by adding an adversarial loss term that penalizes the encoder when the
discriminator successfully predicts the descriptors.
• Conditioned Decoder: The decoder G receives both the latent code z and the de-
scriptors an as inputs, enabling it to reconstruct the audio signal conditioned on the
desired timbral attributes.
By enforcing the latent representation to be invariant to the selected attributes and con-
ditioning the decoder on these attributes, we enable independent manipulation of timbral
qualities.
The encoder produces a latent representation z ∈Rd×m, where d is the number of
latent dimensions and m is the compressed temporal length. This representation maintains
the temporal dynamics of the input signal, effectively acting as a trajectory through a d-
dimensional latent space.
4.2.3.2
Training Procedure
The training process consists of two main stages, similar to the original RAVE model.
representation learning stage
During the representation learning stage, the en-
coder E, decoder G, and latent discriminator Dattr are trained jointly. The goal is to learn a


<!-- ===== page 125 ===== -->

104
expanding control
latent representation that is invariant to the timbral descriptors while allowing the decoder
to reconstruct the audio signal conditioned on these descriptors.
The loss functions used during this stage are as follows:
• VAE Loss: The encoder and decoder are trained to minimize the standard VAE loss
seen in Section 3.3.2.3, which consists of a reconstruction term and a KL divergence
term:
LVAE = E[S(x, ˆx)] + β · DKL[qφ(z|x)∥p(z)],
(44)
where x is the input audio signal, ˆx = G(E(x), an) is the reconstructed signal, S(x, ˆx)
is the multiscale spectral distance deﬁned in Eq. 43, β is a weighting factor, and DKL
is the KL divergence.
• Adversarial Loss: The latent discriminator Dattr is trained to predict the quantized
descriptors yn from the latent representation z = E(x). Although the original descrip-
tors are continuous, a quantization step is applied to discretize them into K classes,
transforming them into categorical variables.
The discriminator minimizes the classiﬁcation loss:
Ldis(θdis|θenc) = −Ex∼p(x)
"X
k
y(k)
n
log pdis(y(k)
n |z)
#
,
(61)
where:
– θenc denotes the encoder parameters.
– θdis denotes the discriminator parameters.
– pdis(y(k)
n |z) represents the probability of category k given latent representation
z.
– y(k)
n
is a one-hot encoding of the quantized attribute class.
Since the attributes are discretized before classiﬁcation, the loss correctly models the
probability of a categorical variable rather than a density.
To ensure that the encoder removes attribute information from the latent space, it is
trained to confuse the discriminator. Instead of directly negating the discriminator’s
loss, the encoder aims to increase uncertainty in descriptor predictions:
Ldis(θenc|θdis) = −Ex∼p(x)
"X
k
(1 −y(k)
n ) log pdis(y(k)
n |z)
#
.
(62)
This ensures that the discriminator struggles to predict the correct quantized class
from z, enforcing attribute invariance in the latent space.
• Total Loss: The total loss for the encoder is:
Lenc = LVAE + λdisLdis(θenc|θdis),
(63)
where λdis is a weighting factor controlling the trade-off between reconstruction qual-
ity and attribute invariance.
The decoder is trained to minimize the VAE loss LVAE.


<!-- ===== page 126 ===== -->

4.2 methodology
105
adversarial fine-tuning stage
After the representation learning stage converges,
we proceed with the adversarial ﬁne-tuning stage. The encoder and latent discriminator
are frozen, and the decoder is ﬁne-tuned using adversarial training to improve the realism
of the generated audio.
During this stage, a waveform discriminator D is introduced
to distinguish between real and generated audio signals. The decoder’s objective is to
generate audio that is indistinguishable from real audio according to the discriminator.
The decoder loss during this stage becomes:
Ldec = LVAE + Lg + LFM,
(64)
where:
• LVAE is the same VAE loss as in Eq. 44.
• Lg is the adversarial loss for the decoder, such as the Hinge loss deﬁned in [206].
• LFM is the feature matching loss deﬁned in [193], which minimizes the L1 distance
between the discriminator’s feature maps of real and generated audio.
This loss is based on the one deﬁned in Eq. 47.
4.2.3.3
Details of the Latent Discriminator and Attribute Processing
To handle the continuous and time-varying nature of the descriptors, we compute them
on a frame-by-frame basis and resample them to match the sampling rate of the latent
space. Speciﬁcally, we perform on-the-ﬂy computation of the timbral descriptors an from
the input audio x using descriptor computation functions fa, such that: an = fa(x). These
descriptors are then resampled and temporally matched to the latent representation z,
ensuring consistency between the control attributes and the generative process.
The attributes used to train the discriminator are obtained from the continuous descrip-
tors an by quantizing them into discrete categories. This process begins with the appli-
cation of an RMS threshold to remove the silent parts of the sound, ensuring that only
meaningful timbral variations are considered. For each descriptor, we collect all values
across the dataset, forming a set of N × T values, where N is the number of examples and
T the number of frames per example. We then deﬁne a ﬁxed number of bins and determine
their boundaries such that the values are evenly distributed across these bins. This equal-
density quantization ensures a balanced representation of attribute classes, facilitating the
discriminator’s learning process.
4.2.4
Advantages and Novel Creative Interactions
By integrating the adapted Fader Networks methodology into the RAVE model, our ap-
proach offers several advantages:
• Expressive Control: Musicians can adjust the timbral attributes in real time by mod-
ifying the descriptors, providing intuitive and expressive control over the generated
audio.
• Real-Time Capability: The lightweight nature of RAVE ensures that the model re-
mains suitable for real-time applications, even with the added components.
• Independent Manipulation: By disentangling the control attributes from the latent
space, we prevent interference between content and timbral qualities, maintaining
audio quality while allowing for attribute manipulation.


<!-- ===== page 127 ===== -->

106
expanding control
novel creative interactions
The disentanglement of attributes from the latent
space allows us to treat the latent representation and the descriptors as independent priors.
This means we can use these priors separately or jointly to generate audio, providing new
creative possibilities:
• Timbre Transfer: By keeping the latent representation ﬁxed and varying the de-
scriptors, we can impose different timbral characteristics onto the same underlying
content.
• Attribute Transfer: Conversely, by sampling from the latent prior while ﬁxing the
descriptors, we can generate diverse sounds that share the same timbral attributes.
• Descriptor-Based Synthesis: We can perform synthesis driven solely by the desired
descriptors, allowing musicians to generate sounds with speciﬁc timbral qualities
while exploring the variability captured by the latent prior.
These capabilities open up new possibilities for creative interactions, allowing musicians
to explore a wide range of sounds by manipulating timbral attributes without being con-
strained by the content encoded in the latent space.
4.3
experiments
To evaluate our model, we outline the experimental setup including the datasets utilized
(4.3.1), the implementation speciﬁcs of our model (4.3.2), and the baseline employed for
comparison (4.3.3).
Additionally, we discuss the evaluation metrics adopted to assess
reconstruction quality and control effectiveness, alongside the experimental procedures
undertaken to analyze the performance of our model (4.3.4).
4.3.1
Datasets
We conduct experiments on a variety of datasets to evaluate the generality and robustness
of our model across different types of audio signals. The datasets are divided into training
(80%), validation (10%), and test (10%) splits.
instrumental.
The NSynth dataset [91] is a large-scale collection of one-shot notes
from a wide range of instruments. For our experiments, we select the string family subset,
consisting of 20, 594 monophonic audio samples, each 4 seconds long and sampled at
16 kHz. This dataset offers diverse timbral characteristics, such as brightness and harmonic
content, suitable for evaluating expressive timbre control.
percussive.
The Darbuka dataset is an internal collection of approximately 4 hours
of raw recordings of a darbuka, a Middle Eastern goblet drum. The audio is sampled at
48 kHz and includes various playing techniques and rhythms (single sounds and mono-
phonic solo performances, with different styles and recording setups), offering a rich set
of percussive sounds characterized by diverse tonal qualities as sharp attacks.
speech.
Finally, we rely on the Speech Commands dataset [327] to evaluate the per-
formance of our model on speech signal. It contains short utterances of spoken digits
from multiple speakers in various recording conditions. We speciﬁcally use the SC09 sub-
set, which includes 23, 666 audio samples sampled at 16 kHz. This dataset allows us to
evaluate the ability to control vocal timbral characteristics, spectral ﬂatness for instance.


<!-- ===== page 128 ===== -->

4.3 experiments
107
4.3.2
Implementation Details
All experiments are carried out using the Adam optimizer [181] with β1 = 0.5, β2 = 0.9, a
batch size of 8, and a learning rate of 0.0001, following the settings suggested in [44]. The
weights are initialized from a normal distribution N(0, 0.02), and LeakyReLU activations
with a negative slope of 0.2 are used throughout the networks.
We adopt the same architecture as the original RAVE model for the encoder E, decoder
G, and waveform discriminator D, utilizing an 8-band PQMF decomposition to reduce the
temporal dimensionality of the audio signal.
The latent discriminator Dattr processes the latent representation z ∈Rd×m, where d
is the number of latent dimensions and m is the compressed temporal length. For each
attribute, we implement a series of three 1D convolutional blocks along the latent dimen-
sions d, preserving the temporal dimension m. Each block consists of a convolutional
layer, batch normalization, and LeakyReLU activation, with a softmax activation applied
to the last layer to output probability distributions over quantized attribute categories.
We train the representation learning stage with the latent discriminator for 1 million
steps.
The β term in the VAE loss (see Eq. 44) is linearly increased (warmup) from 0
to 0.1 starting at step 5, 000 and ending at step 10, 000.
Similarly, the adversarial loss
weighting factor λadv is increased from 0 to 0.5 starting at step 15, 000 and ending at step
30, 000.
These warmup schedules help stabilize training by gradually introducing the
regularization terms.
4.3.3
Baselines and Comparison Models
To evaluate the effectiveness of our proposed model, we compare it with the following
baselines.
rave.
The original RAVE model [44] (see Section 3.3.2.3) serves as a baseline for recon-
struction accuracy without any control mechanisms. As explained above, it uses a VAE
architecture with adversarial ﬁne-tuning but does not provide explicit control over timbral
attributes.
conditional rave (c-rave).
We implement a conditional variant of RAVE, where the
timbral descriptors are concatenated with the latent representation z as additional channels
and provided to the decoder G. This model does not enforce attribute invariance in the
latent space through adversarial training. It allows us to assess the impact of conditioning
on reconstruction and control without disentanglement.
fader rave (f-rave).
Our proposed model integrates the adapted Fader Networks
approach into RAVE, as described in Section 4.2.3. The encoder is trained to produce a
latent representation invariant to the timbral descriptors, while the decoder is conditioned
on these descriptors. This model aims to provide expressive control over timbral attributes
while maintaining high reconstruction quality.
4.3.4
Evaluation Metrics
We employ several metrics to evaluate the quality of the reconstruction and the effective-
ness of the control of the models.


<!-- ===== page 129 ===== -->

108
expanding control
reconstruction quality metrics.
• Multiscale STFT Distance (mSTFT): The mSTFT measures spectral similarity across
multiple frequency and time scales. It is deﬁned as follows:
mSTFT =
X
s∈S
1
Ns
Ns−1
X
k=0
 ˆXs(k) −Xs(k)
2
(65)
where:
– S is the set of different STFT scales (i.e., window sizes).
– Ns is the number of time-frequency bins at scale s.
– ˆXs(k) and Xs(k) represent the STFT magnitudes of the reconstructed and origi-
nal audio, respectively, at scale s and frequency bin k.
• Mel-Spectrogram Distance (Mel): The Mel distance quantiﬁes the L1 distance be-
tween the Mel-spectrograms of the original and reconstructed audio. It is deﬁned
by:
Mel = 1
N
N
X
n=1
Mel( ˆX)(n) −Mel(X)(n)

(66)
where:
– Mel(·) denotes the Mel-spectrogram transformation.
– ˆX and X represent the reconstructed and original audio signals, respectively.
– N is the number of Mel frequency bins.
• Just Noticeable Difference (JND) Score: The JND score estimates the audibility of
differences between audio signals. It is based on a learned network trained on large-
scale human annotations, making it particularly suitable for assessing whether the
reconstruction remains perceptually indistinguishable from the original [214].
control effectiveness metrics.
• Spearman Rank-Order Correlation Coefﬁcient: This coefﬁcient measures the mono-
tonic relationship between the target and output attributes, indicating how well the
model preserves the intended attribute ranking. A monotonic relationship means
that as one attribute increases, the other also tends to either consistently increase
or consistently decrease, regardless of the exact rate of change.This is useful for
attributes where relative ordering is more important than precise values. The Spear-
man Rank-Order Correlation Coefﬁcient is deﬁned as:
ρ = 1 −6 PN
i=1 d2
i
N(N2 −1)
(67)
where:
– ρ is the Spearman correlation coefﬁcient.
– N is the number of attribute pairs.
– di is the difference in ranks between the target and output for each attribute i.


<!-- ===== page 130 ===== -->

4.4 results
109
• L1 Distance between Attributes: This metric computes the absolute difference be-
tween the target and output attributes, quantifying the accuracy of control. It evalu-
ates the precision with which the model reﬂects the desired changes in the generated
output and is deﬁned by:
L1 = 1
N
N
X
i=1
| ˆai −ai|
(68)
where:
– ˆai and ai are the predicted and target attribute values, respectively.
– N is the number of attributes.
cycle consistency.
Cycle consistency ensures that the model can reproduce the orig-
inal audio when the attributes of a transformed signal are reverted to their original values.
This is measured using the same reconstruction metrics applied after a round-trip trans-
formation [342] (we use JND in our experiments).
4.3.5
Experimental Procedures
We conduct a series of experiments to assess various aspects of our model.
Reconstruction and Control Evaluation
We compare the reconstruction quality and control behavior of RAVE, C-RAVE, and F-
RAVE models on the test sets of the datasets. Both mono-attribute (e.g., controlling only
RMS) and multi-attribute experiments are performed to assess the capabilities of the model
in different scenarios.
Multiple Control Attributes Analysis
We analyze the control quality when training models to control individual attributes ver-
sus multiple attributes simultaneously.
We assess how changing different numbers of
attributes (e.g., modifying 1, 2, 3, or 4 attributes at once) affects the control performance
and whether the models can maintain high reconstruction quality under increased control
complexity.
Cross-Dataset Generalization
We evaluate our models on the different datasets - NSynth (instrumental), Darbuka (per-
cussive), and SC09 (speech) - to assess their generalization across diverse audio types. This
analysis helps determine the robustness of our approach and its applicability to various
sound domains.
4.4
results
This section presents various aspects of quality and efﬁciency of control of our approach.
Speciﬁcally, we begin by evaluating the reconstruction quality and control behavior using
the NSynth [91] dataset (4.4.1). Then, we analyze the effectiveness of controlling multiple
attributes simultaneously (4.4.2).
We further discuss how well F-RAVE performs on a
variety of datasets, such as instrumental, percussive, and speech recordings (4.4.3). Finally,


<!-- ===== page 131 ===== -->

110
expanding control
we explore the creative applications and audio outcomes of F-RAVE, demonstrating its
potential for innovative sound design and artistic expression (4.4.4).
4.4.1
Reconstruction Quality and Control Evaluation
We ﬁrst assess the reconstruction quality and control behavior of the models on the NSynth
dataset [91]. We evaluate both mono-attribute control (modifying only the RMS attribute)
and multi-attribute control (modifying all attributes).
The evaluation metrics used are
detailed in Section 4.3.
4.4.1.1
Mono-Attribute Control
Table 2 presents the results of the mono-attribute control experiments, where only the RMS
attribute is controlled.
Reconstruction
Control
Cycle
JND ↓
Mel ↓
mSTFT ↓
Corr. ↑
L1 ↓
JND ↓
RAVE
0.264
15.097
7.754
–
–
–
C-RAVE
0.225∗
12.567∗
5.842
0.890
0.135
0.603
F-RAVE
0.238
13.876
5.394∗
0.917∗
0.112∗
0.581∗
Table 2: Comparison of models on mono-attribute (RMS) control on the NSynth dataset. The best
values for each metric are indicated by ∗. Arrows indicate whether lower (↓) or higher (↑)
values are better.
Introducing conditioning in C-RAVE appears to improve the overall reconstruction qual-
ity in the mono-attribute case, as evidenced by lower Mel-spectrogram distance and mSTFT
values compared to RAVE. This improvement may be due to the decoder receiving addi-
tional structured information, simplifying the reconstruction task. The C-RAVE model
also demonstrates effective control over the RMS attribute, achieving a high correlation
coefﬁcient of 0.890.
Our proposed F-RAVE model provides even stronger control, achieving a higher corre-
lation coefﬁcient of 0.917, while maintaining comparable reconstruction quality. Although
the Mel-spectrogram distance is slightly higher than that of C-RAVE, the mSTFT value is
slightly better. The cycle consistency JND score is slightly better in F-RAVE, indicating its
ability to maintain audio quality when reverting transformed attributes to their original
values.
4.4.1.2
Multi-Attribute Control
Table 3 presents the results of the multi-attribute control experiments, where all attributes
are controlled simultaneously.
In the multi-attribute control scenario, both C-RAVE and F-RAVE improve upon RAVE
in terms of reconstruction quality, as shown by lower JND, Mel-spectrogram distance, and
mSTFT values.
C-RAVE achieves slightly better Mel-spectrogram distance and mSTFT
values, indicating better reconstruction in this metric. However, its control effectiveness
decreases compared to the mono-attribute case, achieving a correlation of 0.425.
In contrast, F-RAVE maintains a high level of control effectiveness with a correlation of
0.445, a little higher than C-RAVE. Although F-RAVE has a slightly higher Mel-spectrogram


<!-- ===== page 132 ===== -->

4.4 results
111
Reconstruction
Control
Cycle
JND ↓
Mel ↓
mSTFT ↓
Corr. ↑
L1 ↓
JND ↓
RAVE
0.264
15.097
7.754
–
–
–
C-RAVE
0.208
12.236∗
4.584∗
0.425
0.361
0.752
F-RAVE
0.187∗
13.050
4.681
0.445∗
0.357∗
0.776∗
Table 3: Comparison of models on multi-attribute control on the NSynth dataset. The best values
for each metric are indicated by ∗. Arrows indicate whether lower (↓) or higher (↑) values
are better.
distance than C-RAVE, its JND and cycle consistency scores indicate that it maintains per-
ceptual quality and consistency more efﬁciently.
This indicates that F-RAVE can withstand alterations to multiple attributes better, ef-
fectively disentangling multiple attributes from the latent representation and enabling
independent manipulation of timbral qualities without signiﬁcant loss in reconstruction
quality.
4.4.2
Multiple Control Attributes Analysis
We further analyze the control quality by training separate models for each of the four
descriptors and a model for all descriptors simultaneously (denoted as C-RAVE (m.) and F-
RAVE (m.)). We assess the correlation between target and output attributes when changing
a single descriptor or random sets of 2, 3, or 4 attributes.
4.4.2.1
Mono-Attribute Control
The results of the mono-attribute control experiments are shown in Table 4, with each
model trained to manipulate only one attribute.
The level of control efﬁciency is as-
sessed by calculating the Spearman correlation coefﬁcient between the target and output
attributes.
RMS ↑
Centroid ↑
Sharpness ↑
Boominess ↑
C-RAVE
0.890
0.310∗
0.796∗
0.760
F-RAVE
0.917∗
0.282
0.760
0.773∗
Table 4: Control effectiveness of models trained on single attributes (Mono-Attribute Control), mea-
sured by the Spearman correlation coefﬁcient between target and output attributes. The
best values for each attribute are indicated by ∗. Arrows indicate that higher (↑) values are
better.
Models trained on single attributes exhibit stronger control over that speciﬁc descriptor.
Table 4 illustrates that RMS, as a prominent and easily measurable characteristic, is the
most controllable attribute, and both models show strong correlation coefﬁcients.
The
F-RAVE model excels in controlling RMS and Boominess, whereas C-RAVE is superior in
managing Centroid and Sharpness. This indicates that some characteristics may be better
captured by different models.


<!-- ===== page 133 ===== -->

112
expanding control
4.4.2.2
Multi-Attribute Control
Table 5 presents the results of the multi-attribute control experiments, where models are
trained to control multiple attributes simultaneously. The Spearman correlation coefﬁcient
is used to measure the control effectiveness between target and output attributes, and is
averaged across the total number of attributes being altered.
1 Attr ↑
2 Attrs ↑
3 Attrs ↑
4 Attrs ↑
C-RAVE (m.)
0.602
0.524
0.463
0.425
F-RAVE (m.)
0.616∗
0.539∗
0.478∗
0.445∗
Table 5: Control effectiveness of models trained on multiple attributes (Multi-Attribute Control),
measured by the Spearman correlation coefﬁcient between target and output attributes.
The best values for each case are indicated by ∗. Arrows indicate whether higher (↑) values
are better.
As shown in Table 5, when the number of modiﬁed attributes is increased, the effective-
ness of the control of both models decreases, as anticipated given the increasing complex-
ity of the task. However, in all cases, the F-RAVE (m.) model consistently outperforms
C-RAVE (m.).
This suggests that F-RAVE’s adversarial training helps preserve control
effectiveness even when controlling multiple attributes simultaneously.
4.4.3
Cross-Dataset Generalization
We evaluate our proposed F-RAVE model on different datasets to assess its versatility
across various types of sounds. Table 6 presents the quality and effectiveness of recon-
struction control in the NSynth (instrumental), Darbuka (percussive), and SC09 (speech)
datasets.
NSynth
Darbuka
SC09
Rec. ↓
Ctrl. ↑
Rec. ↓
Ctrl. ↑
Rec. ↓
Ctrl. ↑
C-RAVE
4.58∗
0.42
5.31
0.62∗
6.41
0.35∗
F-RAVE
4.68
0.45∗
5.14∗
0.61
6.33∗
0.34
Table 6: Reconstruction error (Rec.)
measured by mSTFT distance (lower is better) and control
effectiveness (Ctrl.) measured by correlation (higher is better) on different datasets for
multi-attribute control. Best values for each metric and dataset are indicated by ∗.
As shown in Table 6, both C-RAVE and F-RAVE maintain high reconstruction quality
across the datasets, this demonstrates the versatility of both models. On NSynth, C-RAVE
achieves the best reconstruction error, while F-RAVE achieves the best control effectiveness.
For the Darbuka, F-RAVE reaches the best reconstruction error, and C-RAVE slightly out-
performs in control effectiveness. Finally, on the SC09 dataset, F-RAVE exhibits the best
reconstruction error, while C-RAVE has a slightly better control effectiveness.
As those results show, both models perform well across different types of audio signals,
but there are slight variations depending on the dataset. Regarding our approach, F-RAVE
demonstrates consistent performance in reconstruction quality and maintains competitive
control effectiveness, indicating its robustness and applicability to a wide range of sound
synthesis tasks.


<!-- ===== page 134 ===== -->

4.4 results
113
4.4.4
Audio Results & Creative Applications
Having established the baseline performance of F-RAVE using widely recognized datasets
for analytic evaluation, we now present detailed audio results and explore the model’s
novel capabilities and applications. To demonstrate F-RAVE’s potential in practical and
artistic contexts, we employ more expressive and diverse datasets rather than standard
analytical benchmarks. These additional datasets highlight F-RAVE’s strengths in attribute
and timbre transfer, as well as its ability to emulate traditional synthesizer controls. All
corresponding audio examples are available on our companion website.3
4.4.4.1
Selection of Datasets for Audio Manipulation
To highlight the creative potential of F-RAVE, we selected two new datasets: a Japanese
voices dataset and a violin dataset. These were chosen to address the limitations of com-
monly used analytic datasets such as SC09 - which lacks spoken language representation
- and NSynth, which is restricted to one-shot instrument sounds. The proposed datasets
provide more diverse and complex audio material, making them particularly suitable for
artistic manipulation and creative exploration.
japanese voices dataset
The Japanese speech corpus from Saruwatari Lab at the
University of Tokyo was employed. This dataset4 consists of 10 hours of recordings by a
native Japanese female speaker at 48 kHz, showcasing a diverse vocabulary and expressive
reading-style audio. Its complexity and ability to convey emotions make it perfect for
evaluating attribute control and timbre transfer in a more nuanced and realistic vocal
setting when compared to SC09.
violin dataset
An internal violin dataset was employed, consisting of 10 hours of
44.1 kHz recordings of violin performances. This dataset contains melodies played by one
or more violins, with extended and emotive performances showcasing varied articulations.
It provides a wider variety of instrumental sounds than NSynth’s simple and single notes,
enabling us to assess how well F-RAVE handles more sophisticated instrumental timbres.
reconstruction quality and control effectiveness
Tables 7 and 8 present
the reconstruction quality and control effectiveness of F-RAVE on the Japanese voices and
violin datasets, respectively.
JND ↓
Mel ↓
mSTFT ↓
Corr. ↑
L1 ↓
Cycle-JND ↓
F-RAVE
0.135
0.917
4.714
0.775
0.244
0.121
Table 7: Reconstruction quality and control effectiveness of F-RAVE on the Japanese voices dataset.
JND ↓
Mel ↓
mSTFT ↓
Corr. ↑
L1 ↓
Cycle-JND ↓
F-RAVE
0.226
12.998
7.591
0.791
0.252
0.136
Table 8: Reconstruction quality and control effectiveness of F-RAVE on the violin dataset.
3 https://neurorave.github.io/neurorave/
4 Available at http://research.nii.ac.jp/src/en/SaruwatariLab-NTT.html


<!-- ===== page 135 ===== -->

114
expanding control
analysis of results
The results in Tables 7 and 8 show that F-RAVE successfully
reconstructs audio and manages timbral characteristics in both datasets. F-RAVE demon-
strates precise manipulation of timbral characteristics in expressive speech with a low JND
of 0.135 and a high control correlation of 0.775 on the Japanese voices dataset. Likewise,
results on the violin dataset show that F-RAVE can successfully manage complex instru-
mental sounds, with a JND of 0.226 and a correlation of 0.791. These results demonstrate
the versatility of F-RAVE and its potential for a variety of artistic uses.
4.4.4.2
Attribute and Timbre Transfer
We investigated the capabilities of our model in attribute and timbre transfer using these
additional dataset and we aim to showcase its utility as a creative tool for sound design.
F-RAVE leverages the separability of attribute variables (y) from the latent space (z), en-
forcing statistical independence (z ⊥⊥y). This is formalized as:
p(z, y) = p(y|z)p(z) = p(y)p(z).
This independence allows F-RAVE to learn the two priors p(z) and p(y) separately,
while still being able to sample from the joint prior p(z, y). Two interesting properties
arise from this formulation. First, it means that we can use these priors separately or
jointly to generate, even with the same pre-trained model.
Therefore, we can use the
model to separately perform timbre transfer or attribute transfer, while generating the other
component from its individual prior.
F-RAVE
Decoder
Target Audio
Figure 21: Attribute transfer using Fader-RAVE:
we extract attributes from a violin sam-
ple and apply them to a darbuka sam-
ple resulting in the target audio.
attribute transfer
To perform at-
tribute transfer, we extract ﬁrst speciﬁc tim-
bral attributes from a source audio clip
(e.g., the RMS from a violin sample) and
then transpose them onto a target audio
clip (e.g., a Darbuka recording). An illus-
tration of the process is shown in Figure 21.
The target audio can be expressed as:
Target Audio = Generate(ztarget, ysource).
Here, ztarget stands for the latent repre-
sentation of the target darbuka audio and ysource represents the extracted attributes from
the violin audio. We condition F-RAVE with these attributes that lead the model to ad-
just the target speciﬁc characteristic of the audio while preserving its original content and
timbre. The resulting audio smoothly combines the source attributes with the inherent
qualities of the target. This method also allows exploration of a diverse array of sounds
that share similar attributes but differ in their latent codes.
We restricted our experiments to in-domain data to mitigate audio artifacts. Speciﬁ-
cally, we extracted attributes from a sample within the same dataset as the target audio.
It appears that the RMS and centroid have a strong inﬂuence on sound generation, while
sharpness and boominess have a more subtle effect. However, using attributes from an-
other sample in the dataset quickly degrades quality in the Japanese and violin datasets.
This is due to the abrupt change in attributes, which can easily fall outside the range of
the original ones. A potential improvement would be to adapt the features to the input to
produce more natural sounds.


<!-- ===== page 136 ===== -->

4.4 results
115
F-RAVE
Decoder
Target Audio
Figure 22: Timbre
transfer
using
F-RAVE:
at-
tributes are extracted from a violin
sample and combined with a source
sample, which is then processed by a
model trained on darbuka sounds.
timbre transfer
In timbre transfer,
the tonal quality of the target audio is
changed to match that of the source au-
dio.
Unlike attribute transfer, which fo-
cuses on speciﬁc characteristics, timbre
transfer modiﬁes the broader spectral and
harmonic properties. In this context, ytimbre
is the same as the audio passed to the
model (which is equivalent to asking the
model to keep the same attributes as the
original sound).
However, ztarget corre-
sponds to the latent representation of the
target dataset. By conditioning F-RAVE with these timbre features, the model morphs the
tonal quality of the target audio to resemble that of the source. For example, as shown
in Figure 22, it transforms a darbuka sound to exhibit violin-like timbral characteristics
while maintaining the rhythmic and structural elements of the original sound. F-RAVE
successfully transitions between different timbral domains, demonstrating its versatility in
combining various types of audio.
discussion
These experiments demonstrate F-RAVE’s ability to independently con-
trol timbre characteristics, allowing for innovative uses like blending instrument and voice
tones or creating completely original timbres. The potential of F-RAVE for creative sound
design is exhibited by its successful transfer of attributes and timbre across various datasets,
demonstrating ﬂexibility to meet diverse artistic needs.
4.4.4.3
Simulating Traditional Synthesizer Controls
As our work is focused on the development of a Eurorack module that can be seam-
lessly embedded into a system and able to interact with other traditional modules (see
Section 5.1), we also explored F-RAVE’s ability to react to traditional synthesizer controls
using classic modulation signals.
F-RAVE
Decoder
Audio Target
Figure 23: Simulation of timbre modulation from
a traditional synthesizer, illustrated us-
ing a sine-wave modulation signal.
methodology
Instead of feeding our
model
with
attributes
derived
directly
from audio, we generated modulation sig-
nals that replicate those commonly found
in traditional Eurorack synthesizers - such
as ramp up/down, sine, and sawtooth
waveforms (see Figure 23). These signals
were then applied to F-RAVE’s attribute
control inputs, allowing individual timbral
attributes to be modulated over time and
reproducing the dynamic behavior of a
physical synthesizer.
results and discussion
F-RAVE reacts dynamically to modulation signals and cre-
ates alterations in timbre qualities that match the modulation patterns that are inputted.
However, when modulation signals exceed the range of the training data, artifacts such as
distortion and ﬂanging effects can be heard. This indicates that while F-RAVE effectively


<!-- ===== page 137 ===== -->

116
expanding control
simulates traditional controls within its trained attribute range, it may produce unintended
artifacts when encountering out-of-distribution modulation inputs. For real-world appli-
cations, it would be crucial to constrain the range of modulations and adapt them to the
training distribution of the model. These ﬁndings demonstrate F-RAVE’s capability to in-
tegrate traditional control mechanisms into deep generative models. In order to improve
this integration, upcoming efforts should concentrate on adjusting modulation signals to
more closely match the model’s learned attribute distributions and enhancing F-RAVE’s
ability to handle a wider variety of control inputs. Such advancements would facilitate the
seamless incorporation of deep learning models into existing music production workﬂows,
thereby enriching creative possibilities.
4.5
conclusion
In this chapter, we have introduced a new method for combining expressive and con-
tinuous control of timbral features in deep generative audio models. We leveraged the
strengths of Fader Networks [195] combined with RAVE [44] to develop Fader-RAVE (F-
RAVE), a lightweight and real-time model that allows musicians to alter perceptually sig-
niﬁcant timbral characteristics during audio synthesis. The experiments and evaluations
we performed demonstrate the effectiveness of F-RAVE in providing control over timbral
qualities, maintaining high-quality audio reconstruction across various datasets and open-
ing the path for new creative interactions.
4.5.1
Summary and Contributions
Our primary contributions are as follows.
• Expanding Fader Networks to Audio: We effectively modiﬁed the Fader Networks
approach to handle continuous and time-varying timbral descriptors in the domain
of raw audio synthesis.
• Integration with RAVE: Through integrating the adjusted Fader Networks framework
into the RAVE model, we created F-RAVE, a model that provides advanced timbre
manipulation while maintaining real-time functionalities ideal for live performances
and embedded systems.
• Descriptor-Based Control Mechanism: We introduced a control mechanism that fo-
cus on perceptually meaningful timbral descriptors such as spectral centroid, band-
width, sharpness, and boominess. Hence, our model enable musicians to intuitively
manipulate sound properties.
• Independent Priors for Timbre Manipulation: Through the disentanglement of tim-
bral attributes from the latent representation, we provided independent priors that
allow for timbre transfer and attribute transfer, expanding the creative possibilities
in sound design.
• Comprehensive Evaluation: We showed that our method outperforms previous pro-
posals in both quantitative and qualitative analyses. We conducted extensive exper-
iments on diverse datasets, including instrumental, percussive, and speech record-
ings.


<!-- ===== page 138 ===== -->

4.5 conclusion
117
This research tackles the issues discussed in the introduction by connecting deep learn-
ing models with the practical needs of artists. F-RAVE provides musicians with a tool that
encourages innovative ways of creative expression.
4.5.2
Limitations and Future Work
We encountered several limitations during our work, and we present here some possible
improvements for future studies.
complexity of timbre
We based our approach on a selected set of timbral descrip-
tors that are perceptually meaningful and computationally tractable. However, ’timbre’
possesses a much more inherent complexity along with multiple dimensions to consider.
To further enrich the control capabilities, other high-level attributes could be considered
such as the clarity, the harmonic content, temporal envelope, emotional tone... Future
work could explore incorporating additional descriptors.
control range and artifacts
One of the main limitations of applying this ap-
proach in real-world setups lies in modulation signals or inputs for attributes that fall
outside the training data distribution. Indeed, during simulations of traditional synthe-
sizer controls, we observed that these out-of-domain inputs could lead to artifacts such
as distortion or ﬂanging effects. This major issue could be mitigated by enhancing the
model’s robustness to a wider range of control inputs and improving its ability to general-
ize beyond the training distribution.
evaluation and user studies
We focus our work on quantitative metrics and ob-
jective assessments of reconstruction quality and control effectiveness. Further work could
include user studies and subjective evaluation involving musicians, sound engineers, or
listeners, which could provide valuable insights into the perceptual impact of F-RAVE’s
control capabilities and its usability in creative workﬂows. Qualitative feedback would
help reﬁne the model and tailor it to the needs of practitioners.
4.5.3
Ethical Considerations
When conducting this study and creating F-RAVE, we have taken into account various
ethical considerations to guarantee the responsible utilization and sharing of our ﬁndings.
data usage and privacy
We used publicly accessible data (e.g., NSynth, SC09) and
an in-house darbuka and violin dataset for our research. We made sure we had the ap-
propriate permissions and rights to use internal datasets for our research. All data were
managed according to applicable data protection laws, and no identiﬁable personal infor-
mation was included.
intellectual property and licensing
The companion website includes audio
examples generated by F-RAVE to demonstrate its capabilities. We made sure all audio
content follows copyright laws and is original, in the public domain, or used with proper
permissions. When using F-RAVE, users should remember to adhere to copyright laws
while using the model on audio material.


<!-- ===== page 139 ===== -->

118
expanding control
impact on creative professions
The introduction of advanced generative models
like F-RAVE can impact creative professions such as musicians or sound designers. Al-
though our aim is to provide tools to expand creativity, we acknowledge concerns about
the displacement of human roles in this process. Thus, we advocate the use of such a
model as a collaborative tool that enhances human creativity rather than substituting it
(see Chapter 2).
bias and representation
The performance of our model is impacted by the data it
is trained with. Prejudices in the training data may be mirrored in the produced results,
possibly causing a lack of representation of speciﬁc styles, instruments, or cultural expres-
sions. Future research should focus on creating diverse and inclusive datasets to reduce
biases and encourage diversity.
responsible use and misuse prevention
Like all powerful generative technolo-
gies, there is a chance of misuse, including creating false or improper content. Users are
strongly advised to use F-RAVE responsibly and ethically, following community guide-
lines and legal regulations.
4.5.4
Final Remarks
F-RAVE represents a signiﬁcant stride toward our main goal: to bridge the gap between
deep learning advances and the practical needs of musicians and sound designers. Our
model opens new horizons for creative exploration and artistic expression by enabling
expressive real-time control over the timbral attributes. As the ﬁeld of sound synthesis
progresses, the integration of deep generative models into everyday musical practice has
the potential to revolutionize the way we conceive, create, and experience music.
While F-RAVE is lightweight and capable of real-time synthesis, integrating it into practi-
cal music production environments requires effective user interfaces. Subsequent research
may involve creating user-friendly control interfaces, such as physical controllers or soft-
ware plugins, to allow musicians to effortlessly engage with the model in both live shows
and studio environments. The next chapter introduces our work on the Neurorack, the
ﬁrst hardware Eurorack module incorporating DL synthesis. This development represents
a signiﬁcant step toward embedding generative models within a traditional modular syn-
thesizer. Our aim is to bring the capabilities of DL into a familiar hardware format for
musicians. By doing so, we hope to facilitate seamless integration and interaction, further
bridging the gap between cutting-edge technology and practical musical application.


<!-- ===== page 140 ===== -->

5
N E U R O R A C K
Over the past decade, deep machine learning models have achieved remarkable results
[257]. In the audio domain, recent deep-generative architectures such as WaveNet [239],
GAN-based models like WaveGAN [85], and diffusion models [187] have produced in-
creasingly realistic audio synthesis by capturing the complex temporal dependencies and
high-level acoustic features of example signals. However, music waveform generation in-
volves highly complex and high-dimensional structures. As a result, high-quality synthesis
often relies on extremely large models with vast numbers of parameters. This complex-
ity necessitates specialized hardware such as GPUs for training and inference, leading to
signiﬁcant energy and computational costs. In many cases, model accuracy is prioritized
over architectural simplicity and remains the primary objective [86]. Such complexity in-
troduces several drawbacks: ﬁrst, extended inference times hinder real-time use; second,
large memory footprints and disk sizes restrict deployment in resource-constrained archi-
tectures [99]. These limitations are particularly critical when developing innovative mu-
sical instruments requiring real-time audio generation on dedicated hardware with strict
memory and computational constraints.
In this chapter, we address these issues by focusing on the development of a lightweight
deep learning-based musical instrument, the Neurorack. We focus our work on the realm of
electronic music and choose to emphasize the generation of audio timbre rather than sym-
bolic notes, enabling real-time synthesis and high-level control of speciﬁc timbral qualities.
As a case study, we focus on impact sounds, which are notoriously difﬁcult to create using
traditional audio synthesis methods. To showcase the versatility of our architecture, we
adopt the Eurorack format, which facilitates communication with other classical synthesis
modules through 3.5mm mono jacks transmitting CV. Due to their compact size (approxi-
mately 128.5mm in height), Eurorack modules are highly constrained, and software-based
modules usually feature microcontrollers such as Arduino1 or single-board computers
such as Raspberry Pi2. Despite these restrictions, we succeeded in building the ﬁrst deep
learning-based synthesizer by targeting extremely lightweight deep models, along with
the strategic choice of a NVIDIA Jetson Nano3 as the hardware platform.
The Neurorack represents a signiﬁcant step towards integrating deep learning algorithms
within modular synthesizer systems. This endeavor bridges the gap between traditional
electronic music synthesis and modern computational methods, expanding the sonic capa-
bilities of modular synthesizers through innovative sound synthesis and manipulation.
In the following sections, we provide a comprehensive overview of the Neurorack’s devel-
opment. Section 5.1 presents background information on modular synthesizers, including
an overview of the interface and interaction, as well as a technical presentation. Section 5.2
details the development of the Neurorack, discussing its global architecture (5.2.1), diving
1 https://www.arduino.cc/
2 https://www.raspberrypi.com/
3 https://developer.nvidia.com/embedded/jetson-nano-developer-kit
119


<!-- ===== page 141 ===== -->

120
neurorack
into the sound generation and software aspects (5.2.2 & 5.2.3), and ﬁnally presents the
hardware development (5.2.4). Section 5.3 presents the engagement and reception of the
community. Finally, we conclude with limits and future work in Section 5.4, outlining
plans to expand the Neurorack’s capabilities and impact.
By successfully integrating deep learning into the constrained Eurorack format through
the Neurorack, we aim to open new horizons for musicians and sound designers. This
work not only demonstrates the feasibility of embedding complex neural models into
hardware synthesizers, but we hope that it also paves the way for future innovations at the
intersection of deep learning and musical expression.
5.1
modular synthesizers
5.1.1
Overview and Context
5.1.1.1
Interface
Modular synthesizers represent the ultimate in customization within electronic music, of-
fering artists a ﬂexible platform to navigate vast auditory landscapes with a physically
reconﬁgurable system. These synthesizers are made up of various independent modules,
each tasked with a speciﬁc function in sound synthesis, ranging from signal generation
and modulation to processing and mixing. Their hallmark is an open architecture, which
permits users to connect modules using patch cables in nearly limitless combinations. This
modular design supports advanced sound synthesis and processing techniques that ﬁxed-
architecture systems simply cannot achieve.
The Eurorack format (also known as the 3U format), pioneered by Dieter Doepfer in
1995, is instrumental in standardizing the physical and electrical speciﬁcations of these
modules. By deﬁning module dimensions - 128.5mm in height (which corresponds to
≃3U, "U" being the short version of "RU" which stands for "Rack Unit": 1U = 1.75 inch
= 44.45mm, hence 3U = 133.4 mm. As the rim of the mounting rails has to be taken into
account, the ﬁnal height of the module is 128.5 mm) and the widths in horizontal pitch (hp)
(where 1 hp is 5.08mm) - the Eurorack format ensures that modules from different manu-
facturers are compatible. This standardization is crucial, as it fosters a vibrant ecosystem
of module producers, thus enhancing variety and innovation within the ﬁeld.
One signiﬁcant aspect of using modular synthesizers is the physical constraint imposed
by the size of the modules. Musicians must build or purchase a rack with a ﬁxed size
to house their modules. Consequently, the narrower a module is, the more modules can
be ﬁtted into the rack, allowing for a broader range of functions and options within a
given space. This size constraint does not only affect the number of modules one can
include but also impacts the power and complexity of individual modules.
Designers
often face challenges in miniaturizing components without sacriﬁcing performance and
functionality, which can limit the scope of what can be achieved within a single module.
Therefore, artists need to balance the desire for more functionality with the physical and
electrical limitations of the modules.
Beyond Eurorack, there are other signiﬁcant formats such as the 5U and Buchla formats,
as well as the Serge systems in the 4U form factor. While some refer to “Moog Unit (MU)”
(Moog Unit) for 5U systems, the term is not as commonly used as simply referring to the
broader 5U format. This larger format includes original Moog modulars along with some
modern manufacturers. Buchla and Serge systems, typically in 4U form, offer distinct


<!-- ===== page 142 ===== -->

5.1 modular synthesizers
121
philosophies, often embracing non-traditional or alternative synthesis methods and unique
standards for control voltages and connectors.
In a Eurorack modular system, oscillators are fundamental components that generate
raw sounds through various waveform outputs, including sine, square, triangle, and saw-
tooth waves. Traditionally, this follows the classic subtractive synthesis paradigm (popular-
ized by Moog), where a ﬁlter plays a central role in sculpting the sound. However, newer
approaches inﬂuenced by Buchla-style wave shaping have also emerged in the Eurorack
scene. Companies such as Make Noise4 introduced modules such as the DPO (2008) that
focus on shaping waves directly rather than ﬁltering them, offering an alternative method
for creating complex timbres. Modulators such as Low-Frequency Oscillator (LFO) and
envelope generators dynamically alter parameters such as pitch, ﬁlter cutoff, and ampli-
tude, shaping raw sound into more complex textures. Filters further sculpt the sound
by attenuating speciﬁc frequency ranges, adding resonance and character to the sonic out-
put. Moreover, advanced modules incorporate digital technologies, offering functionalities
such as granular synthesis, digital wavetable processing, and sample manipulation, which
expand the sonic possibilities beyond traditional analog synthesis techniques. For a more
detailed exploration of audio synthesis, refer to Section 3.1.
5.1.1.2
User Interaction
A deﬁning characteristic of modular synthesizers is their tactile and exploratory interface,
which fosters an intimate connection between the musician and the instrument. Unlike
ﬁxed-architecture synthesizers with predetermined signal paths and limited parameter
access, modular systems invite users to physically construct and modify the signal ﬂow,
enabling a highly personalized and hands-on approach to sound creation.
Musicians interact with modular systems primarily through the use of patch cables, which
are essential to route signals between modules. These cables connect outputs to inputs, al-
lowing for nearly limitless conﬁgurations. The act of patching becomes a creative process
in itself, as the placement and combination of cables directly inﬂuence the resulting sound.
This physical manipulation of signal paths encourages experimentation and discovery, of-
ten leading to unexpected sonic outcomes.
In addition to patch cables, knobs, sliders, buttons, and even more experimental input
methods such as sensors that respond to light, pressure, motion and distance are inte-
gral components of the user interface.
These controls adjust module parameters such
as frequency, resonance, amplitude, and modulation depth in real-time. The immediate
feedback provided by tactile controls enhances the performative aspect of modular synthe-
sis, enabling musicians to shape sounds dynamically during a performance or recording
session.
5.1.1.3
Interaction with the System
The interface of modular synthesizers supports a highly personalized user experience.
Since each system is assembled according to the user’s preferences, the layout and selection
of modules reﬂect their unique artistic vision. The physical act of connecting modules and
manipulating controls creates a tangible connection to the sound, making the instrument
an extension of the musician’s expression.
The experimental nature of patching and control in modular synthesis also encourages
a non-linear approach to music creation. Rather than following a predetermined sequence
4 https://www.makenoisemusic.com/


<!-- ===== page 143 ===== -->

122
neurorack
of actions, musicians often engage in a dialog with the instrument, responding to the
generated sounds, and adjusting the parameters in an iterative process. This can lead to
serendipitous discoveries and the development of new techniques or sonic textures that
might not emerge in more structured environments.
In live performance settings, the visual and performative aspects of manipulating a
modular synthesizer add an engaging dimension to audiences. The visible patch cables
and hands-on adjustments convey the complexity and artistry involved in shaping the
sound in real-time, enhancing the connection between the performer and the listener.
Overall, the interface and user interaction of modular synthesizers embody a philosophy
of exploration, personalization, and direct engagement with sound. This approach stands
in contrast to the abstraction often found in digital interfaces, highlighting the importance
of physicality and intuition in musical expression.
5.1.2
Technical Presentation
5.1.2.1
CV and Gate Communication
Central to the functionality of modular synthesizers are CV and Gate signals. CV are ana-
log voltages used to modulate various parameters across modules. For example, a CV can
control the pitch of an oscillator, the cutoff frequency of a ﬁlter, or the amplitude level of a
Voltage-Controlled Ampliﬁer (VCA). By varying the voltage levels, musicians can achieve
continuous modulation effects, creating evolving textures and complex modulations. CV
can be generated from sources such as LFO, envelope generators, sequencers, or even ex-
ternal controllers.
Gate signals, on the other hand, are binary signals that are used to trigger events such as
the start and end of notes. A typical gate signal operates as an on/off switch, where a high
voltage (commonly +5V) indicates an "on" state, and 0V indicates an "off" state. Gates are
crucial for timing control, synchronizing events, and initiating processes such as envelope
generators, sequencers, or sample playback modules.
The combination of CV and Gate signals allows complex and dynamic interactions
within the modular system. Musicians can then design patches where modulation sources
inﬂuence multiple parameters simultaneously or where events are triggered based on spe-
ciﬁc conditions. This level of control facilitates a deep exploration of sound design possi-
bilities, where the boundaries are deﬁned only by the user’s creativity and the modules at
their disposal.
5.1.2.2
Ressources
In Eurorack modular synthesizer systems, the speciﬁcations for power and CPU resources
can differ signiﬁcantly between various modules, depending on their design and function.
Eurorack modules typically use a standard power supply that delivers ±12V and often
−5V or +5V as required by certain modules. The power needs for each module are usually
listed in terms of current draw, measured in milliamperes (mA).
This current draw is
divided into three categories based on voltage requirements: +12 V Rail, used mainly by
analog and digital circuits; −12 V Rail, primarily used for some analog circuits that power
speciﬁc operational ampliﬁers and other conﬁgurations; and +5V Rail, which is mainly
needed for digital modules operating at lower voltage. To ensure that the entire system
functions correctly, the total power requirement is calculated by summing up the current
draw on each rail for all modules on the rack.


<!-- ===== page 144 ===== -->

5.2 development of the neurorack
123
When it comes to CPU resources, these are more relevant for digital modules than for
analog ones. Digital modules might include features such as digital oscillators, samplers,
effects processors, and complex modulation sources, which require embedded processors
to handle digital signal processing. The capability of these processors varies widely, from
simple 8-bit microcontrollers to more powerful 32-bit processors that can perform complex
calculations and audio processing. Additionally, memory considerations, both for process-
ing and storage (like ﬂash for sample storage), vary depending on what the module is
designed to do. For example, a digital reverb module would need a powerful processor to
calculate audio effects in real-time, whereas a simpler module, like a clock divider, might
only need a basic microcontroller.
The choice of CPU and the resources available in a module will inﬂuence how complex
the modules’ functions can be, especially when it comes to real-time audio processing
capabilities. Users often need to ﬁnd a balance between their desire for advanced digital
functionalities and the practical considerations of power consumption and cost.
5.2
development of the neurorack
The Neurorack represents a pioneering approach to integrate deep learning models within
modular synthesizer environments, enabling real-time audio synthesis on resource con-
strained hardware. The development of the prototype was informed by three key factors:
model selection, compression, and embedding, as depicted in Figure 24.
Compression
Model selection
Embedding
What do we want to hear ?
How light is the model ?
How do we want to control ?
Musicality
Expressiveness
Balance between 
light model and accuracy
Creative interaction
New sound manipulation
Figure 24: Overview of the design process for the Neurorack instrument. The development is struc-
tured around three key considerations: (1) Model Selection, (2) Compression, (3) Embedding.
First, model selection was driven by the objective of achieving both musicality and ex-
pressiveness. In other words, the chosen architecture had to generate timbres with sufﬁcient
nuance and detail that artists could shape dynamically.
Second, compression addressed the need to operate efﬁciently on embedded hardware.
The tension between lightweight architectures (suitable for real-time processing) and ac-
curacy (capturing the desired sonic detail) required careful consideration of model size,
parameter quantization, and potential pruning5 or distillation strategies.
Lastly, embedding include how the instrument would be played and controlled in practice.
User interaction lies at the heart of modular synthesis, so we ensured that the neural model
exposed interpretable control parameters.
Thus, the development of this instrument is organized into four main components:
sound design and dataset, software development, and hardware design and integration.
After providing a brief overview of our prototype in Section 5.2.1, we begin by exploring
5 This research aspect is part of previous work brieﬂy presented in Appendix C


<!-- ===== page 145 ===== -->

124
neurorack
the choice of sounds that we aim to synthesize and a detailed explanation of the dataset
curation process in Section 5.2.2. Then Section 5.2.3 presents the software development
phase, detailing both the selected model architecture and the training procedure. Finally,
we cover in Section 5.2.4 the hardware design and integration, discussing our choices of
components, the layout of the faceplate, and the interaction between the hardware module
and the software running on the Jetson Nano.
5.2.1
General Overview
The Neurorack is a deep learning-driven instrument that incorporates advanced audio syn-
thesis techniques within a modular synthesizer environment. The system is composed of
two main components: a hardware module that interfaces with external modular synthe-
sizers via CV and Gate inputs, and a Jetson Nano single-board computer responsible for
handling the software computation required for real-time sound generation.
As depicted in Figure 25, the overall architecture is divided between hardware and
software components (highlighted in red).
The hardware section primarily focuses on
receiving CV signals, which are interpreted to modulate various sound parameters, while
the Jetson Nano processes these inputs to generate audio using a deep learning model.
CV Inputs
Gates Inputs
Audio
Output
Audio
Python ADC Library
DAC
Pytorch Deep Audio Synthesis Model
 Board 
 Jetson Nano 
External 
Modular 
Synth
Figure 25: Overall architecture of the Neurorack. The diagram shows the interaction between the
hardware (left) and software (right) components.
The Jetson Nano6 was selected as the computational core of the system due to its com-
pact size, GPU capabilities, and energy efﬁciency, making it ideal for real-time processing
in embedded applications. It features:
• A quad-core ARM Cortex-A57 CPU and 128-core Maxwell GPU.
• 4GB of LPDDR4 RAM, which allows efﬁcient inference of the neural network.
• Support for CUDA, cuDNN, and TensorRT, which are leveraged to accelerate deep
learning tasks, ensuring low-latency audio synthesis.
On the hardware side, the module is designed to seamlessly integrate into a Eurorack
system. The faceplate includes:
• CV inputs for controlling sound synthesis.
• Gate inputs for triggering sound generation and modulation.
6 https://developer.nvidia.com/embedded/jetson-nano


<!-- ===== page 146 ===== -->

5.2 development of the neurorack
125
• Audio output that can be sent to external modular synthesizer or speakers.
• A 1.3-inch OLED display to provide visual feedback on menu, system parameters,
and status.
• Rotary encoder and push button for hands-on control, allowing users to navigate
and adjust settings in real-time.
This modular integration allows users to interact with the system using familiar syn-
thesis techniques, while the Jetson Nano handles the heavy lifting of deep learning-based
sound generation. The hybrid approach ensures that musicians and sound designers can
seamlessly blend traditional synthesis with cutting-edge AI techniques.
5.2.2
What Do We Want to Hear ?
5.2.2.1
Sound Design Objective
One of the primary challenges in sound design is generating complex, transient-rich
sounds using traditional synthesis methods. These sounds often require either extensive
sample libraries or intricate signal processing chains to achieve the desired level of real-
ism. Traditional subtractive or FM synthesis techniques typically fall short when it comes
to producing the nuanced spectral details and dynamic textures needed for highly expres-
sive sounds. This limitation provided a compelling reason to explore how deep learning
models could be leveraged to synthesize such challenging sounds in real-time.
In this context, we chose to focus on synthesizing impact sounds—a category deﬁned by
powerful transients, deep resonances, and complex spectral structures. Those cinematic
impacts typically possess a very long decay. These sounds are particularly difﬁcult to gen-
erate synthetically due to their intricate textures and the need for a wide dynamic range.
Impact sounds, such as those resembling heavy kicks, deep explosions, or the sonic boom
of huge falling objects, typically require prerecorded samples or layered sound design tech-
niques to achieve a convincing effect. However, these samples are often difﬁcult to modify
and tweak without introducing artifacts, especially when signal processing techniques are
used to alter their pitch, duration, or timbral characteristics. Using a neural approach, our
goal is to dynamically generate these sounds, bypassing the reliance on preexisting sample
libraries while retaining high ﬁdelity and expressiveness.
The choice of impact sounds is not just technically challenging but also highly relevant
in various creative ﬁelds.
These sounds play a crucial role in cinematic music, where
they are used to emphasize dramatic moments, add suspense, or create a sense of scale
in action scenes.
In video game sound design, impact sounds enhance the immersive
experience by providing responsive audio cues that align with in-game events, such as
explosions or heavy machinery. Additionally, in electronic music genres like techno, deep
and resonant impact sounds are used to drive rhythms, create tension, and add layers of
atmosphere. The ability to synthesize these sounds in real-time using a modular interface
offers musicians and sound designers unprecedented creative ﬂexibility, enabling them to
craft unique soundscapes on the ﬂy.
5.2.2.2
Specialized Dataset Curation
To achieve the level of sonic detail required for realistic impact sound synthesis, we cu-
rated a highly specialized dataset consisting of 3, 500 meticulously selected samples, each
recorded at a sampling rate of 44.1 kHz. The focus was on large, bass-heavy impacts that


<!-- ===== page 147 ===== -->

126
neurorack
resemble deep kick drums or powerful subsonic hits rather than lighter percussive noises.
These sounds possess a weighty, almost cinematic quality, designed to create a physical
sensation when heard through high-quality sound systems.
This dataset was painstakingly assembled using samples sourced from Splice7, a leading
platform renown for its extensive library of professionally produced royalty-free content.
Each sample in our dataset was handpicked from collections crafted by top-tier sound
designers and producers, ensuring that they were of the highest possible quality. These
samples are not only expertly recorded, edited and mastered, but also cleared for commer-
cial use, allowing them to seamlessly integrate into original compositions across various
media.
We have undertaken a rigorous preprocessing phase to enhance the suitability of the
dataset for neural network training. This process involved:
• Normalization: Ensure that all audio ﬁles had consistent loudness levels to prevent
the model from being biased by variations in recording intensity.
This step was
crucial in maintaining uniformity across the diverse sources in the dataset.
• Silence removal: Trimming the leading and trailing silence from each sample al-
lowed the model to focus solely on the impactful content. This not only improved
training efﬁciency but also enhanced the accuracy of the model in generating transient-
heavy sounds.
This dataset serves as a foundation for the Neurorack to generate impact sounds that are
not only sonically impressive, but also versatile in their application. The ability to syn-
thesize these sounds in real-time using a modular interface allows sound designers and
musicians to interact directly with the synthesis process, fostering creativity and spontane-
ity. The ﬂexibility of the Neurorack thus opens up new possibilities for artists who seek to
push the boundaries of sound design, whether in the studio or during live performances.
5.2.3
Deep Sound Synthesis
To bring deep learning-driven sound synthesis to the Neurorack, we required a model capa-
ble of real-time performance on constrained hardware while still delivering high-quality
audio. In this section, we present our choice of model, the training process, and how the
system utilizes descriptors to enable intuitive control over sound generation.
5.2.3.1
Challenges of Lightweight Models
overview.
Most state-of-the-art generative audio models, such as WaveNet [239] and
SampleRNN [225], leverage complex convolutional or recurrent architectures to achieve
high-quality sound generation. Although these models are effective in producing realis-
tic audio, they come with a signiﬁcant computational cost, making them impractical for
deployment on embedded hardware like the Jetson Nano. The high memory usage and
processing power required by these models exceed what is feasible for real-time synthesis
on compact, resource-constrained devices. In recent years, Large Langage Model (LLM)
and diffusion-based approaches have demonstrated impressive capabilities in creative au-
dio synthesis. However, these newer models present their own set of challenges when
it comes to real-time, embedded applications.
LLM, originally developed for tasks such
as text generation, have been adapted for audio tasks due to their powerful generative
7 https://splice.com/


<!-- ===== page 148 ===== -->

5.2 development of the neurorack
127
capabilities. However, their sheer size and complexity make them unsuitable for embed-
ded systems. For example, models such as GPT-3, with 175 billion parameters, require
substantial GPU power and memory bandwidth. Even the optimized, smaller versions still
demand several gigabytes of memory and a level of processing power that far exceeds the
capabilities of lightweight hardware like the Jetson Nano. Diffusion models, on the other
hand, have gained popularity for generating high-ﬁdelity output by iteratively reﬁning
random noise into structured signals. These models are capable of producing impressive
audio quality, but their reliance on multiple denoising steps makes them inherently slow.
In practical terms, diffusion models like DiffWave [187] typically need dozens or even hun-
dreds of iterative steps to generate a single second of audio. For example, generating audio
at a standard sample rate of 44.1kHz might require thousands of computations per second,
even with optimizations. On a Jetson Nano, which has only limited GPU capabilities and
4GB of Random-Access Memory (RAM), such a process would introduce signiﬁcant latency,
often extending into seconds, making real-time synthesis unfeasible.
One potential solution to these challenges is to apply model reduction techniques, such
as quantization [336], pruning [201, 205], or the Lottery Ticket Hypothesis [110]. These
methods can signiﬁcantly reduce both the size of the model and the computational require-
ments. Our previous work on compressing audio deep models for hardware embedding
is detailed in Appendix C. These techniques have shown promise in reducing the resource
consumption of deep learning models without a signiﬁcant loss in accuracy in certain
domains. However, despite their potential [99], these methods present several major draw-
backs in the context of our task. One critical limitation is that aggressive quantization
and pruning can lead to noticeable degradation in audio quality. Generative models, es-
pecially those used for audio, are highly sensitive to changes in their internal structure
because even minor inaccuracies can result in audible artifacts or loss of detail, particu-
larly in transient-rich and complex sounds like impacts. Even small quantization errors
can introduce undesirable noise or distortions that are immediately perceptible, thereby
undermining the expressiveness and clarity of the output. Additionally, while techniques
like the Lottery Ticket Hypothesis can identify smaller, efﬁcient subnetworks within larger
models, the process of ﬁnding these optimal subnetworks is itself computationally inten-
sive and time-consuming.
Even after identifying these "winning tickets," the resulting
models, though smaller, may still not be efﬁcient enough to run on resource-constrained
hardware like the Jetson Nano, especially when real-time performance is a requirement.
Moreover, the sheer scale of diffusion models and LLM makes reduction techniques less ef-
fective. Even after pruning and quantizing, models like GPT-3 or DiffWave [187] may still
require several gigabytes of memory and high processing power, which remains beyond
the capabilities of compact embedded systems. Finally, some powerful and intrinsically
lightweight models have been developed, such as RAVE [44] and NSF [322], which offer
efﬁcient performance without compromising audio quality.
our choice.
Given the constraints of working with embedded hardware, our objective
was to identify a model that could deliver high-quality audio while being efﬁcient enough
to run on a compact system like the Jetson Nano. At the same time, we needed a model ca-
pable of generating complex spectral structures, particularly suited to the transient-heavy
and rich timbral content of impact sounds. This dual requirement necessitated a synthe-
sis approach that was not only computationally efﬁcient but also capable of producing
intricate and realistic audio textures.
While many generative models rely solely on generic deep learning operations, such as
convolutions or recurrent layers, a family of models has emerged that mimics interpretable


<!-- ===== page 149 ===== -->

128
neurorack
DSP elements to generate complex yet realistic waveforms [93]. This approach combines
the strengths of neural networks with the interpretability and efﬁciency of traditional au-
dio synthesis techniques, leading to models that are both efﬁcient and expressive. In this
direction, we selected the NSF model [322] described in Section 3.3.2. This model is in-
spired by traditional source-ﬁlter synthesis, which separates the sound generation process
into harmonic and noise components. This separation not only allows efﬁcient synthesis,
but also provides intuitive control through high-level descriptors, making it particularly
suitable for the dynamic and real-time sound generation required by the Neurorack.
The Sinc-NSF [322] model builds upon the original NSF framework by incorporating Sinc-
Net ﬁlters [261]. This variant leverages principles derived from DSP to emulate traditional
source-ﬁlter synthesis, focusing on efﬁciently separating the audio signal into harmonic
and noise sources. By using DSP-inspired elements rather than relying on dense, resource-
heavy neural networks, the Sinc-NSF model is able to generate audio in a single pass.
This single-pass design drastically reduces computational overhead compared to diffusion
models, which often require multiple iterative steps to generate a single second of audio.
Consequently, the Sinc-NSF model strikes an ideal balance between efﬁciency and audio
quality, making it suitable for real-time embedded applications where both resource con-
straints and high performance are critical.
5.2.3.2
Architecture of the adapted Sinc-NSF Model
Building upon the foundational NSF approach [322], our Sinc-NSF variant incorporates Sinc-
Net ﬁlters [261] to improve efﬁciency, interpretability, and adaptability to a broader range
of sounds. Instead of strictly relying on fundamental frequency cues for harmonic struc-
tures (as in speech), we introduce multiple audio descriptors to control the timbral and
dynamic qualities of impact sounds in real time. Unlike autoregressive or diffusion-based
models, the proposed approach generates audio in one pass, offering real-time potential
on embedded platforms like the Jetson Nano. Figure 26 provides a high-level overview of
the architecture.
Gaussian
Noise
Neural Filter
Block
Condition Module
Source
Module
Neural Filter
Block
SincNet Filter
SincNet Filter
SincNet Filter
Audio
+
BP
LP
Figure 26: Global architecture of the Sinc-NSF model. The different modules are described indepen-
dently below, BP and LP stand for Band-Pass and Low-Pass ﬁlters.
Since our dataset uses a 44.1 kHz sampling rate, each 5 ms frame nominally corresponds
to ≈220 samples. We will often refer to ’upsampling by N’ where N is chosen to match


<!-- ===== page 150 ===== -->

5.2 development of the neurorack
129
or slightly exceed this frame span; for example, N = 220 or a nearby power-of-two factor
if convenient for GPU operations.
condition module
We begin by computing frame-level descriptors at a 5 ms stride. In
this work, we use seven descriptors:
• Root Mean Square (RMS): Related to perceived loudness, as shown in eq. 56.
• Zero-Crossing Rate (ZCR): Reﬂects the rate at which the signal crosses the zero
amplitude level and often indicates transient or percussive content:
ZCR =
1
N −1
N
X
n=2
sign
 x(n)

−sign
 x(n −1)

(69)
where x(n) is the discrete audio signal over N samples, and sign(·) is the sign func-
tion.
• Spectral Roll-Off: Deﬁnes a threshold frequency below which a speciﬁed percentage
(often 85% or 95%) of the total spectral energy is contained:
R = min

f :
f
X
k=0
S(k) ⩾α
kmax
X
k=0
S(k)

(70)
Here, S(k) is the magnitude of the spectrum at bin k, kmax is the highest frequency
bin, and α (0.85 in our case) deﬁnes the roll-off threshold.
• Spectral Flatness: Distinguishes noise-like signals (high ﬂatness) from tonal signals
(low ﬂatness). It is the ratio of the geometric mean of the spectrum to its arithmetic
mean:
SF =
QK
k=1 S(k)
1/K
1
K
PK
k=1 S(k)
(71)
where S(k) is the magnitude at bin k, and K is the total number of bins used.
• Spectral Bandwidth: Spread of spectral energy around the centroid. The equation
can be found in eq. 58.
• Spectral Centroid: Correlates with brightness; see eq. 57.
• Fundamental Frequency (f0): A pitch estimate computed using YIN, a simpliﬁed
representation of YIN-based estimation is:
ˆf0 = fs
τ∗,
where
τ∗= argmin
τ
h
dcmndf(τ)
i
(72)
Here, fs is the sampling rate, and dcmndf(τ) is the cumulative mean-normalized dif-
ference function, which measures how similar the signal is to a shifted version of
itself.
Each 5 ms frame thus yields a 7-dimensional vector. We pass these frame-wise vectors
through three sequential 1D convolution layers of kernel size 3, interleaved with tanh
activations:
7
Conv+Tanh
−−−−−−−→64
Conv+Tanh
−−−−−−−→64
Conv+Tanh
−−−−−−−→64.
(73)


<!-- ===== page 151 ===== -->

130
neurorack
The output of the ﬁnal convolution layer is denoted by hconv, which remains at the same
temporal resolution (one feature vector per 5 ms frame) but now resides in a 64-dimensional
latent space.
Upsampling and Smoothing.
To drive wave-level synthesis, hconv is upsampled from the
frame rate to the full audio sampling rate. Formally, if N is the upsampling factor (e.g. N =
220), then each frame m is mapped to N samples, providing an approximately piecewise-
constant or interpolated representation.
hwave[t] = U
 hconv[m]

,
t = m N, . . . , m N + (N −1),
(74)
where U(·) denotes the upsampling and basic interpolation operator. To reduce block-
like artifacts, we further apply one or two smoothing stages, typically implemented via a
moving-average ﬁlter:
ehwave[t] =
1
W
W−1
X
k=0
hwave[t −k],
(75)
with a window length W ≈N or a power of two close to N. After this smoothing, we
obtain hwave[t] ∈R64 at every sample t.
Meanwhile, the descriptor designated as f0 is also upsampled via two distinct branches:
• Smoothed f0, fhi
0 [t], which also undergoes moving average ﬁltering for continuity.
• Raw f0, which avoids heavy smoothing to preserve transient pitch details for precise
sinusoidal excitation.
Forming the Context for Filtering.
At this stage, hwave[t] is a 64-channel vector per audio
sample. We partition these channels as follows:
1. The ﬁrst 63 channels combine with the smoothed fhi
0 [t] to form the context:
c[t] =
 hwave[t, 1:63] ∥fhi
0 [t]

∈R64.
(76)
2. The last channel, denoted hcut[t], is reserved for generating a time-varying cutoff
frequency for subsequent sinc-based ﬁltering.
Cutoff Frequency Calculation. To allow dynamic frequency shaping, we deﬁne a function
fcut[t]:
1. A simple voicing ﬂag uv[t] ∈{0, 1} is computed by thresholding the raw f0[t] (e.g., if
f0[t] > θ, then uv[t] = 1).8
2. Scale hcut[t] by a constant (e.g., 0.2), then add an additional offset (e.g., 0.4) only if
uv[t] = 1, plus a baseline bias (e.g., 0.3). Symbolically:
fcut[t] = 0.2 hcut[t] + 0.4 uv[t] + 0.3.
(77)
3. A longer-window smoothing (e.g., W ≫N) may be applied to produce efcut[t] that
avoids abrupt ﬁlter shifts.
In summary, the Condition Module outputs:
8 For purely atonal or short percussive signals, f0 = 0 always, thus uv = 0.


<!-- ===== page 152 ===== -->

5.2 development of the neurorack
131
1. Context c[t] ∈R64, which conditions the downstream neural ﬁlter stages,
2. Raw upsampled f0 for precise harmonic generation,
3. Smoothed cutoff frequency efcut[t] for time-varying sinc ﬁlters,
4. The optional hidden feature hcut[t], if the model imposes regularization or auxiliary
supervision.
This design allows both local (frame-level) descriptors and global spectral shaping to guide
the ﬁnal synthesis process.
source module.
Our impact sounds can exhibit both pitched (harmonic) components
and broadband noise. To accommodate this, the harmonic source generation follows the
approach described in Section 3.3.2, leveraging a sinusoidal excitation signal e<0>
t
deﬁned
by Eq. 41, where the excitation signal is modulated based on the fundamental frequency
fk, phase φ, and Gaussian noise nt. They are later combined in the ﬁlter stage. We denote
the time index by t (at the audio sampling rate).
Harmonic Source.
Based on the NSF approach [322] we generate up to M = 16 harmonic
partials:
1. Fundamental Frequency f0: A time-varying pitch f0[t] is supplied from the Condi-
tion Module. In purely atonal scenarios, f0[t] may be zero for all t.
2. Phase Accumulation: Let ∆φ[t] =
f0[t]
fs , where fs is the audio sample rate.
We
compute the instantaneous phase by
φ[t] = φ[t −1] + 2π ∆φ[t],
(78)
ensuring continuity from sample to sample. (An initial random offset can be intro-
duced to avoid phase locking.)
3. Overtones: For m = 0, . . . , M −1, we deﬁne the m-th overtone frequency as (m +
1) f0[t], with phase (m + 1) φ[t]. Hence the m-th partial is
s⟨m⟩[t] = sin
 (m + 1) φ[t]

.
(79)
4. Sinusoidal Mixture: We collect M such partials (plus possibly the fundamental alone
when m = 0) into a vector
s[t] =

s⟨0⟩[t], . . . , s⟨M−1⟩[t]
⊤.
(80)
A small linear transform merges these partials into a single harmonic source h[t],
e.g.,
h[t] = w⊤s[t] + b,
(81)
where w and b are learned parameters.
In principle, if f0[t] ≡0, the harmonic
contribution remains near zero; otherwise, multiple partials can appear, enabling
pitched resonances.
This sinusoidal construction accommodates both stable pitched vibrations (through consis-
tent nonzero f0) and atonal or transient scenarios (through f0 = 0).


<!-- ===== page 153 ===== -->

132
neurorack
Noise Source. An additional noise source n[t] is drawn from a Gaussian distribution:
n[t] ∼N
 0, σ2
,
(82)
which can capture inharmonic and rapidly varying components typical of real impacts.
The noise variance σ2 may be ﬁxed or allowed to vary slightly over time or across different
training examples.
neural filter blocks.
Both the harmonic and noise signals pass through several
dilated convolution blocks to reﬁne their time-frequency structure. Each block takes the
source signal plus the upsampled descriptors and returns a ﬁltered output. We refer to
each block as a Neural Filter Block, which consists of:
1. A small feed-forward expansion to a hidden dimension.
2. A stack of dilated convolutions that inject the descriptor-based conditioning at each
layer.
3. A feed-forward compression back to a single channel.
4. A residual skip connection to preserve stability.
sincnet filters for efficient spectral shaping.
To further reﬁne the signal,
each Neural Filter Block includes trainable SincNet ﬁlters [261] that replace generic convo-
lutions with analytically constrained ﬁlters deﬁned by low and high cutoff frequencies
(ωl, ωh). The impulse response of a single ﬁlter h(t; ωl, ωh) is:
h(t; ωl, ωh) = 2 ωh sinc(2 ωh t) −2 ωl sinc(2 ωl t),
(83)
where sinc(x) = sin(πx)
πx
. Learning ωl, ωh end-to-end provides explicit control over the
spectral region of each band. For harmonic branch, these ﬁlters effectively shape harmonic
overtones, while for noise branch, a similar multiband design isolates different frequency
bands of the inharmonic content.
combining harmonic and noise.
After passing through their respective ﬁlter blocks,
the harmonic signal ht and noise signal rt are summed to create the ﬁnal audio output:
ot = ht + rt,
(84)
where each is modulated by the learned or user-speciﬁed descriptors. This additive mix-
ture allows for a wide range of timbral possibilities, from purely percussive to more tonal
impacts.
spectral loss function.
We optimize the model weights by minimizing a multi-
resolution spectral loss [322]:
Lspectral =
X
r∈R
∥Fr(o) −Fr(y)∥2
2,
(85)
where o is the generated signal, y is the target signal, and Fr denotes the STFT at reso-
lution r. Multiple STFT resolutions capture both transient and steady-state spectral details,
ensuring the synthesized impact accurately reﬂects both the percussive attack and its sub-
sequent decay.


<!-- ===== page 154 ===== -->

5.2 development of the neurorack
133
5.2.3.3
Training the Sinc-NSF Model for Descriptor Conditioning
sound generation from descriptors.
Our training pipeline starts by computing
the seven descriptors for each impact sound in the dataset. We store these frame-wise
features alongside the original waveforms. During training, each mini-batch contains pairs
(descriptors, waveform). The descriptors are upsampled to the waveform sample rate in
the Condition Module, and the network predicts all the audio in one pass.
training procedure.
We train with the Adam optimizer (initial learning rate 10−4),
using Xavier weight initialization. An EMA (Exponential Moving Average) of the parame-
ters is maintained to stabilize the ﬁnal convergence. If the validation loss does not improve
for 20 epochs, the learning rate is halved. On an NVIDIA Titan V, training typically takes
about 5 hours for a dataset of 3,500 impact samples. Figure 27 illustrates the result of
conditioning on descriptors from a reference impact: the generated spectrogram closely
matches the target’s timbral and spectral evolution.
0
1
2
3
4
5
6
7
8
9
Time (s)
0
64
128
256
512
1024
2048
4096
8192
Frequency (Hz)
Reference Impact
0
1
2
3
4
5
6
7
8
9
Time (s)
0
64
128
256
512
1024
2048
4096
8192
Frequency (Hz)
Generated Impact
-80 dB
-70 dB
-60 dB
-50 dB
-40 dB
-30 dB
-20 dB
-10 dB
+0 dB
Amplitude (dB)
Figure 27: Spectrogram comparison of a reference impact (left) and the Sinc-NSF output (right), both
computed using a STFT with a Hann window of 2048 samples, a hop size of 512 samples,
and an FFT size of 2048. The spectrograms are displayed in a logarithmic frequency
scale (log-Hz) with magnitudes converted to decibels (dB). The Sinc-NSF model was
conditioned exclusively on descriptors derived from the reference impact.
Additionally, Figure 28 plots each normalized descriptor for both reference and gener-
ated audio, underscoring how the model reproduces the time evolution of these features.9
Figure 29 provides a side-by-side comparison of individual features (RMS, Zero Cross-
ing Rate, Spectral Rolloff, Spectral Flatness, Spectral Bandwidth, and Spectral Centroid)
between the original and generated audio.
The descriptor curves exhibited strong alignment with the reference, except for the Zero-
Crossing Rate (ZCR). This discrepancy can be attributed to the inherent sensitivity of ZCR to
minor phase and amplitude variations in the reconstructed waveform. Unlike descriptors
such as spectral centroid or bandwidth, which capture broader timbral characteristics, ZCR
is highly reactive to small ﬂuctuations in waveform polarity. Even when the model suc-
cessfully reproduces key acoustic attributes, small differences in sample-level sign changes
or phase shifts can lead to deviations in ZCR. Since the model is not explicitly constrained
9 An entire track composed using the impacts generated by the Neurorack can be found here: https://ninon-
io.github.io/projects/neurorack


<!-- ===== page 155 ===== -->

134
neurorack
0
50
100
150
200
Frame Index
0.0
0.2
0.4
0.6
0.8
1.0
Normalized Feature Value
(a) Features from the original audio.
0
50
100
150
200
Frame Index
0.0
0.2
0.4
0.6
0.8
1.0
Normalized Feature Value
(b) Features from the generated audio.
RMS
Zero Crossing Rate
Spectral Rolloff
Spectral Flatness
Spectral Bandwidth
Spectral Centroid
(c) Legend
Figure 28: Individual feature comparisons between original and generated audio. Each plot high-
lights the normalized feature values for a speciﬁc attribute across all frames.
0
50
100
150
200
Frame Index
0.0
0.2
0.4
0.6
0.8
1.0
Normalized Feature Value
(a) RMS Comparison.
0
50
100
150
200
Frame Index
0.0
0.2
0.4
0.6
0.8
1.0
Normalized Feature Value
(b) Zero Crossing Rate.
0
50
100
150
200
Frame Index
0.0
0.2
0.4
0.6
0.8
1.0
Normalized Feature Value
(c) Spectral Rolloff.
0
50
100
150
200
Frame Index
0.0
0.2
0.4
0.6
0.8
1.0
Normalized Feature Value
(d) Spectral Flatness.
0
50
100
150
200
Frame Index
0.0
0.2
0.4
0.6
0.8
1.0
Normalized Feature Value
(e) Spectral Bandwidth.
0
50
100
150
200
Frame Index
0.0
0.2
0.4
0.6
0.8
1.0
Normalized Feature Value
(f) Spectral Centroid.
Figure 29: Individual feature comparisons between original (full blue line) and generated audio
(dashed red line). Each plot highlights the normalized feature values for a speciﬁc at-
tribute across all frames.
to match zero-crossing behavior at a per-sample level, divergence in ZCR is common and
expected.
Importantly, this does not negatively impact perceived audio quality or timbral accuracy.
ZCR is primarily useful for detecting transient or percussive elements during analysis, but
once the model has learned to generate realistic impact or percussive dynamics, an exact
match in ZCR trajectories is not essential. As long as the synthesized output remains per-
ceptually convincing and preserves key spectral and temporal characteristics, deviations
in ZCR should not be considered a critical limitation.


<!-- ===== page 156 ===== -->

5.2 development of the neurorack
135
variational autoencoder for descriptor generation
To generate new im-
pact sounds with our trained adapted Sinc-NSF model, we require set perceptual feature
curves as input. Since the direct creation of these curves can be challenging, we developed
a VAE (see Section 3.2.5.3) to generate them. The VAE was trained on the seven key descrip-
tors extracted from our curated dataset of 3, 500 impact sound samples of 4sec. Using the
Adam optimizer with an initial learning rate of 0.0001 and Xavier initialization for model
weights, the VAE was trained over 10 epochs on an NVIDIA Titan V GPU. The architecture
comprises an encoder and a decoder, each consisting of 4 convolutional layers, which map
input descriptors to a latent space of dimension 2 and reconstruct the descriptors from
latent representations, respectively. This training process ensures that the VAE effectively
captures the underlying distribution of the descriptors, enabling the generation of coherent
and diverse descriptor combinations.
Then latent space of the VAE can be exploited and explored to generate unseen sets
of curves by sampling or interpolating within this space. This approach allows for the
creation of novel, diverse descriptor curves that maintain the coherence and structure
learned from the training data. These synthetic descriptors are then utilized to generate
new impact sounds, allowing for extensive testing and validation of the Sinc-NSF model’s
ability to synthesize realistic and varied audio outputs in real-time.
5.2.4
Hardware Design and Interaction
The Neurorack module integrates deep learning-based audio synthesis into the Eurorack
ecosystem while preserving the hands-on, exploratory nature characteristic of modular
synthesizers. Figure 30 shows the ﬁrst prototype of the Neurorack, developed in collab-
oration with Martin Vert. When possible, components such as buttons, capacitors, and
resistors were recovered from old salvaged devices to reduce cost and waste.
Techni-
cal details, including Printed Circuit Board (PCB) layouts and schematics, are provided
in Appendix D. This section covers the physical interface, input/output mechanisms, and
optimizations implemented to achieve real-time performance on the Jetson Nano platform.
Figure 30: First prototype of the Neurorack, featuring the front interface (screen, rotary encoder,
push button) and I/O mini-jacks for CV, Gate, and audio signals. A 26-pin Rainbow IDC
cable connects this interface to the Jetson Nano board mounted behind the panel.


<!-- ===== page 157 ===== -->

136
neurorack
5.2.4.1
Interface and Control
The Neurorack faceplate conforms to the Eurorack 3U standard (approximately 128.5 mm
high) and occupies 11 hp (about 5.5 cm wide), enabling seamless integration into standard
Eurorack modular synthesizer racks. The interface design prioritizes intuitive, immediate
interaction, facilitating real-time manipulation of synthesis parameters. The main compo-
nents include:
• 1.3-inch OLED Display: Provides real-time visual feedback on parameter values,
menu navigation, and system status.
• Rotary Encoder and Push Button: Enables smooth, continuous adjustment of syn-
thesis parameters. The integrated push button allows quick menu navigation and
mode toggling.
• Two Gate Inputs: These inputs handle event triggering and granular audio manipu-
lation.
• Four CV Inputs: Each input controls distinct, creatively rich aspects of the deep
learning synthesis model, fostering extensive sonic exploration and experimentation.
• Mono Audio Output: Provides the synthesized audio signal for further processing
within the modular setup.
gate inputs
Gate signals function as binary triggers, activating or deactivating events
based on input voltage thresholds.
• Gate 1 – Trigger Sound Event: Initiates audio generation from the model when
receiving a voltage above the speciﬁed threshold, ensuring precise rhythmic onsets.
• Gate 2 – Granular Freeze and Loop: Activates a granular audio buffer, capturing
a short segment of the generated sound (typically 50–100 milliseconds) to loop con-
tinuously as long as the gate remains high. This mode enables granular synthesis
techniques, allowing real-time manipulation and texture creation.
control voltage inputs
The four CV inputs modulate various parameters, directly
leveraging the capabilities of the underlying deep learning model. Each input offers dis-
tinct creative possibilities:
• CV1 – Descriptor Interpolation: Controls interpolation between two predeﬁned de-
scriptor vectors, F1 and F2. The interpolation weight, α, is normalized from the CV
input and computed as:
α =
CV1 + 4
8
,
with
Finterp = (1 −α)F1 + αF2.
(86)
An α of 0 results in F1 dominating, while an α of 1 entirely favors F2. Intermediate
values create smooth timbral transitions.
Creative Use: By modulating CV1 with an LFO or an envelope generator, musicians
can dynamically morph between two distinct sound descriptors, creating evolving
textures. This enables seamless blending between different timbral states in a musi-
cally expressive way.


<!-- ===== page 158 ===== -->

5.2 development of the neurorack
137
• CV2 – Granular Descriptor Scrubbing: Enables real-time granular-like navigation
through a short buffer of stored descriptor frames.
CV2 voltage selects a position
within this descriptor buffer, allowing dynamic exploration of timbral variations.
Mathematically, the descriptor position p within the buffer is:
p = int (interp(CV2, [−5, 5], [0, N −1])) ,
(87)
where N is the number of frames in the buffer. A short window (e.g., 10 frames)
around p is averaged to provide real-time descriptors to the model, ensuring smooth
timbral evolution.
Creative Use: This control effectively functions as a "time scrubber" for the descrip-
tor history, allowing the user to revisit and manipulate different parts of the sound’s
evolution. Modulating CV2 with an external sequencer or LFO results in evolving tex-
tures reminiscent of granular synthesis, producing shifting timbres that can enhance
drones, ambient pads, or rhythmic loops.
• CV3 – Descriptor-driven Transient Shaping: Allows musicians to dynamically shape
transient characteristics such as attack and decay. CV3 modulates descriptors critical
to transient perception, primarily RMS and Spectral Bandwidth, scaling them gently
to maintain perceptual coherence:
shape_factor = interp(CV3, [−5, 5], [0.8, 1.2])
(88)
RMS′ = clip(RMS × shape_factor, [0, 1])
(89)
Bandwidth′ = clip(Bandwidth × (2 −shape_factor), [0, 1])
(90)
Lower CV values soften transients, and higher values enhance them, providing intu-
itive control over sound dynamics.
Creative Use: CV3 offers a powerful way to sculpt the attack and decay of synthe-
sized sounds. Applying an envelope or velocity-sensitive CV signal allows expressive
dynamics, from sharp percussive attacks to smooth, evolving textures. This is par-
ticularly useful for shaping drum-like sounds, plucks, or pad swells in a musical
context.
• CV4 – Stochastic Variation: Introduces controlled randomness into selected descrip-
tors, adding organic unpredictability to the generated audio. The variation intensity
σ is calculated as:
σ = interp(CV4, [−5, 5], [0, 0.2]),
(91)
resulting in slight perturbations to the descriptors within acceptable perceptual bounds.
Creative Use: This control is ideal for adding a level of human-like variation to re-
peated patterns or sequences. When used subtly, it can introduce slight ﬂuctuations
in timbre, mimicking the organic imperfections of acoustic instruments. More ex-
treme modulation results in unpredictable, evolving textures that keep synthesized
sounds from feeling static or overly mechanical.
final cv and gate mapping
Table 9 summarizes the mapping of each input and
their creative functionalities:
By thoughtfully interacting with these parameters, musicians can creatively and ex-
pressively harness the full capabilities of the Neurorack synthesizer, expanding their sonic
palette within modular synthesis environments.


<!-- ===== page 159 ===== -->

138
neurorack
Input
Purpose
Cost
Implementation
Gate 1
Trigger Sound Event
Low
Model playback initiation
Gate 2
Granular Freeze & Loop
Moderate
Short audio segment looping
CV1
Descriptor Interpolation
Very Low
Linear interpolation of descriptors
CV2
Granular Descriptor Scrubbing
Very Low
Real-time descriptor window averaging
CV3
Descriptor-driven Transient Shaping
Very Low
Scaled descriptor manipulation
CV4
Stochastic Variation
Very Low
Randomness injection within descriptor bounds
Table 9: Detailed mapping of Gate and CV inputs to their respective functionalities.
5.2.4.2
Software Optimization for Embedded Performance
Running a deep learning synthesis model in real-time on a resource-constrained platform
like the Jetson Nano requires careful software optimization. We uses several techniques to
maintain low latency and consistent audio quality:
• Multi-threading and Multiprocessing: The system leverages Python’s multiprocessing
library to distribute tasks across multiple processes. Key subsystems, such as audio
generation, CV handling, and display updates, run concurrently. This parallelism
ensures that no single task dominates the CPU, keeping latency low.
• GPU Acceleration: NVIDIA’s CUDA and cuDNN libraries speed up model inference
by ofﬂoading computationally intensive processes to the Jetson Nano’s GPU. This
allows complex models to run efﬁciently and predictably during performances.
• Memory Management: Dynamic memory allocation strategies prevent buffer over-
runs and ensure that audio data is always handled efﬁciently. Proper buffer sizing
and careful allocation help maintain stable real-time audio streaming.
• Optimized Audio Buffers: The audio buffer size is tuned to balance latency and
sound quality. Smaller buffers reduce latency but increase CPU load, while larger
buffers add stability at the expense of responsiveness. The chosen buffer size is a
compromise that supports smooth playback and real-time parameter modulation.
model burn-in procedure
Before handling actual audio processing, the model un-
dergoes a ’burn-in’ step. This involves running a few dummy inferences to warm up the
GPU kernels and stabilize the memory allocation. Without this preliminary step, the ﬁrst
real-time inference request might introduce a delay. By performing burn-in at start-up, the
system ensures smooth and predictable performance once the user starts interacting with
the module.
gpio and i/o handling
The code also handles various General Purpose Input/Out-
put (GPIO) pins. Although not all pins are essential for the core synthesis task, some are
used for buttons, LEDs, or other interactive elements. The GPIO handlers implement de-
bouncing logic and event detection, ensuring that user actions (such as button presses) are
reliably captured without unintended retriggers.
5.2.5
Software Architecture and Implementation
The Neurorack’s software stack is designed as a collection of independent processes syn-
chronized through shared memory and event signals. This modular approach simpliﬁes


<!-- ===== page 160 ===== -->

5.3 community reception and feedbacks
139
both development and debugging, as each subsystem—audio, CV, rotary encoder, button,
and display—operates independently.
5.2.5.1
Overall Structure
The system is orchestrated by the Neurorack class, which:
• Initializes global state variables using a multiprocessing Manager.
• Instantiates and launches separate processes for audio generation, CV reading, rotary
encoder events, button inputs, and screen updates.
• Establishes event signaling and shared dictionaries/lists to exchange data and status
information among processes.
Each subsystem runs as a distinct process:
• Audio Process: Uses GPU-accelerated deep learning models (here Sinc-NSF) to pro-
duce sound. This process streams audio in small blocks, ensuring minimal latency.
• CV Process: Continuously samples CV inputs via ADC (here ADS1015 devices), ﬁl-
tering and buffering these signals. Detects active/inactive states and thresholds for
gate signals.
• Rotary Process: Monitors the rotary encoder, updating shared state variables that
other processes can read for menu navigation or parameter changes.
• Button Process: Capture button presses and triggers events in the shared state, en-
abling actions like toggling modes or conﬁrming selections.
• Screen Process: Refresh the OLED display in response to state changes or user in-
teractions, ensuring the visual interface remains in sync with the underlying audio
synthesis engine.
5.2.5.2
Inter-Process Communication and Synchronization
To maintain a coherent and responsive system, the processes communicate via:
• Shared Memory (Manager Dicts and Lists): Holds a global state accessible to all
processes. For instance, current CV values and their active/inactive status are stored
here, as are audio states and user interface modes.
• Events and Signals: Event objects notify processes when relevant data changes or
actions occur. For example, if a CV crosses a threshold, the CV process sets an event
that the audio process listens for, prompting immediate parameter adjustments.
5.3
community reception and feedbacks
The Neurorack has garnered signiﬁcant attention from both the music technology com-
munity and the broader tech industry, receiving recognition for its innovative integration
of deep learning within the Eurorack modular synthesizer format and its potential. We
also had the opportunity to present it at renowned trade shows for electronic music gear,
synthesizers, and audio technology.


<!-- ===== page 161 ===== -->

140
neurorack
To provide an introductory glimpse of its capabilities, a teaser video of the Neurorack
was published on YouTube10. The video mainly showcases the seamless integration of the
Neurorack within existing modular setups, highlighting its real-time synthesis capabilities
and control via CV inputs. While it serves as a visual teaser, the video does not delve into
detailed explanations of the unit’s functionality, allowing viewers to observe its aesthetic
and interactive features in a live modular environment.
In addition, a track has been produced and specially composed using the impacts
sounds from the Neurorack11, highlighting its capabilities in sound design.
5.3.1
Industry Showcases Opportunities
• Manifest at Ircam: A seminar was held as part of the Manifest12 event at IRCAM in
Paris, dedicated to presenting the current projects of our team. The Neurorack was
showcased to a select group of artists from the Raster Noton13 label. These artists had
the opportunity to listen to the track partially made with the Neurorack. The session
led to collaborative discussions on integrating AI-driven synthesis into contemporary
music production.
• Superbooth: We had the opportunity to have a stand at Superbooth14, held in Berlin,
one of the largest trade shows for electronic music and synthesizers. This event at-
tracted over 15,000 participants, including musicians, sound designers, and industry
professionals from around the world.
• SynthFest: Presented at SynthFest15 2023 in Nantes16, SynthFest is renowned for
gathering more than 5,000 synthesizer enthusiasts and professionals annually.
Despite these exceptional opportunities at SynthFest and Superbooth, we encountered
several technical challenges with the Neurorack that impeded smooth presentations and
hands-on experiments. These challenges included hardware stability issues, software in-
tegration difﬁculties, and unforeseen bugs.
Addressing these issues required iterative
troubleshooting and reﬁnements to both the hardware and software components of the
Neurorack.
Nevertheless, these events provided valuable platforms to present the only
hardware and engage in insightful discussions with participants. We exchanged ideas on
the integration of AI in synthesis, the evolution of musical technology, and the future poten-
tial of AI-driven instruments. These interactions not only enriched our understanding but
also offered diverse perspectives that informed the further development of the Neurorack.
5.3.2
Feedbacks & Limitations
5.3.2.1
Positive Reception and Potential
The Neurorack has been met with signiﬁcant enthusiasm from the electronic music commu-
nity and professionals within the modular synthesizer ecosystem. One of the most praised
aspects of the instrument is the innovative integration of deep learning within the Eurorack
10 https://www.youtube.com/watch?v=64VpQenCHVs
11 https://ninon-io.github.io/projects/neurorack
12 https://manifeste.ircam.fr/en/
13 https://raster-media.net/
14 https://www.superbooth.com/en/
15 https://www.synthfestfrance.com/
16 https://www.youtube.com/watch?v=IUfHbG9d5Os


<!-- ===== page 162 ===== -->

5.3 community reception and feedbacks
141
format. This step represents a groundbreaking advancement, offering users the ability to
generate complex and evolving sound textures directly within their modular systems. The
focus on impact sound synthesis has also been well-received, as it tackles a notoriously
challenging area of sound design that traditional synthesis techniques often struggle to
achieve. This capability highlights the creative potential of the Neurorack as both a tool for
experimentation and a valuable addition to live performance setups.
5.3.2.2
Limitations of the First Prototype
Although the ﬁrst prototype of the Neurorack successfully demonstrated the feasibility of
embedding deep learning models into a modular synthesizer context, it also revealed a
range of practical shortcomings and areas ripe for reﬁnement.
hardware-related issues.
• Hardware Stability and Connectivity: The initial design relied on external wiring
to connect the Jetson Nano board to the DAC. This exposed conﬁguration led to
cable clutter, vulnerability to disconnect, signal degradation, and potential damage.
Such instability is particularly problematic for live performances, where consistent,
vibration-free operation is essential.
• External Power Supply: Depending on an additional external power brick or sepa-
rate supply line deviated from standard Eurorack conventions, which typically draw
power from the rails of the rack. This imposed additional management burdens on
users and introduced unwelcome clutter. One solution would involve eliminating
the Jetson Nano in favor of a more integrated and efﬁcient setup, such as using a
Raspberry Pi 5 coupled with a Raspberry Pi M.2 HAT+17 and a Hailo-8 M.2 AI Ac-
celeration Module18. This approach could simplify power management and enhance
processing capabilities while adhering to Eurorack standards.
software-related issues.
• Model Burn-In and Startup Delays: A “burn-in” phase is needed before the model
can produce stable audio, warming up GPU kernels and stabilizing memory alloca-
tion. While effective, this introduces an unwelcome delay during startup. Optimizing
the model, employing caching strategies, or partial preloading could help reduce this
initial lag.
• Hard-Coded Descriptor Curves and Limited Parameter Space: Predeﬁned descrip-
tor curves and restricted interpolation approaches force users to modify code for
deeper customization. This rigidity stiﬂes sonic exploration. A more ﬂexible inter-
face for adjusting descriptor mappings - perhaps via a parameter editor or adaptive
control scheme - would empower users to shape the character of the instrument.
• Performance Overheads in Multiprocess Architecture: Multiprocessing improved
responsiveness, but also brought complexities. Synchronization issues, latency spikes,
and communication overhead between processes occasionally cause glitches. Debug-
ging these parallel tasks is challenging, and ensuring consistent low-latency perfor-
mance across audio synthesis, CV handling, and display operations demands reﬁned
orchestration and buffering strategies.
17 https://www.raspberrypi.com/products/raspberry-pi-5/
18 https://hailo.ai/products/ai-accelerators/hailo-8-m2-ai-acceleration-module


<!-- ===== page 163 ===== -->

142
neurorack
• Audio Quality vs. Efﬁciency Trade-offs: The chosen model balances ﬁdelity and
computational load. Some detailed timbral nuances remain elusive due to resource
constraints. Users accustomed to high-end sample libraries may ﬁnd expressiveness
lacking. Future efforts could explore more efﬁcient models, model compression, or
more powerful embedded hardware to enhance both complexity and quality.
interaction and user experience issues:
• Limited Initial Interaction with Control Voltages: Early prototypes did not fully
respond to CV inputs, limiting real-time expressive control. Without tight coupling
between CV signals and synthesis parameters, achieving ﬂuid modulations and dy-
namic shifts proved difﬁcult. Introducing more responsive mappings or a “training
phase” for CV-to-parameter relationships could enrich expressive control.
• Steep Learning Curve for Conﬁguration and Maintenance: Setting up the Neuro-
rack, updating ﬁrmware, and ﬁne-tuning model parameters currently requires sub-
stantial technical knowledge.
Many modular enthusiasts may ﬁnd this daunting.
Better documentation, user-friendly conﬁguration tools, and accessible preset man-
agement would lower the learning curve and encourage broader experimentation.
Thus, while our ﬁrst prototype stands as a promising proof-of-concept, it also under-
scores the need for a more robust, integrated, and user-friendly design. Addressing these
hardware and software limitations will be a crucial step in reﬁning the Neurorack into a
mature instrument that fully meets the expectations and creative desires of the modular
synthesis community.
5.3.3
Improvements in the Second Prototype
5.3.3.1
Hardware Enhancements
The second prototype of the Neurorack (see Figure 31), developed in collaboration with
Corentin Vercoustre, addressed some key limitations identiﬁed in the initial design. A
primary focus of this iteration was reﬁning the hardware to improve both functionality
and user experience.
The most visible improvement is the introduction of a newly designed faceplate. The
updated faceplate features a sleek and professional aesthetic, but also adheres more closely
to Eurorack standards in its width and layout. The narrower design allows better integra-
tion within modular synthesizer systems, optimizing rack space usage while maintaining
ergonomic accessibility to controls and inputs.
Hardware connections were signiﬁcantly improved to enhance durability and reliability.
The externally routed cabling for the DAC and other key components was replaced with
internal secured connections, eliminating the risk of accidental disconnections or wear
during extended use. This change also streamlined the assembly, resulting in a cleaner
and more robust internal structure.


<!-- ===== page 164 ===== -->

5.3 community reception and feedbacks
143
Figure 31: Faceplate of the second pro-
totype of the Neurorack.
Although the layout of the second prototype re-
mained largely consistent with the ﬁrst - retaining
the 1.3-inch screen, rotary encoder, push button, and
seven mini input/output jacks - the improved as-
sembly and more precise component alignment re-
sulted in a more polished and reliable version.
Extensive images showing this prototype, includ-
ing detailed views of the redesigned hardware and
internal connections, are provided in Appendix E.
5.3.3.2
Software
In this second prototype of the Neurorack, the pri-
mary objective is to integrate the deep generative
model developed in Chapter 4, F-RAVE. Similarly to
the impact model, F-RAVE introduces a descriptor-
based control framework that enables expressive,
continuous manipulation of timbral characteristics
in real-time audio synthesis.
By embedding this
model into the modular synthesizer environment,
the Neurorack prototype aims to provide musicians
with direct, hands-on control over F-RAVE’s latent
space and synthesis parameters using standard CV
and gate signals.
As an ongoing project, this second prototype rep-
resents an important step in evaluating the feasibil-
ity of real-time deep learning synthesis within modular hardware. Preliminary results
demonstrate the potential for intuitive interaction and creative sound shaping, yet further
reﬁnements are needed to enhance responsiveness, and compatibility with other Eurorack
modules. Future developments will focus on reﬁning parameter mapping, improving de-
scriptor resolution, and expanding the model’s adaptability. This work will be showcased
at Sónar+D 2025 in June 202519.
5.3.4
Awards and Media Recognition
The Neurorack was recognized as an exemplary project in the intersection of AI and music
technology, earning award and media mentions:
nvidia jetson project of the month
The Neurorack was awarded the NVIDIA
Jetson Project of the Month, acknowledging its innovative use of the Jetson Nano platform to
achieve real-time AI-driven audio synthesis. An article detailing the project was featured
on the ofﬁcial NVIDIA Developer Blog20, highlighting the technical challenges overcome
during development.
nvidia community feature
The Neurorack was also showcased on NVIDIA’s em-
bedded developer community page21.
19 https://www.sonar.es/en/programme/sonar-d
20 https://developer.nvidia.com/blog/jetson-neurorack-deep-ai-synthesizer/
21 https://developer.nvidia.com/embedded/community/jetson-projects/neurorack


<!-- ===== page 165 ===== -->

144
neurorack
media coverage
The project received media coverage on several inﬂuential music
technology and synthesizer platforms: Keyboards.de22, Synthtopia23, Matrixsynth24, Sonic
State25 who also mentioned it in a talk26 and Geeky Gadgets27.
5.4
conclusion and future work
In merging advanced deep learning techniques with the tactile and exploratory nature of
Eurorack systems, the Neurorack stands as a pioneering instrument bridging two tradition-
ally distinct worlds. Throughout this work, we have demonstrated that it is possible to run
complex audio synthesis models in real time on embedded hardware, integrate them into
modular workﬂows, and generate dynamic, expressive impact sounds that rival what is
achievable through conventional approaches. However, achieving this level of integration
poses both technical and conceptual challenges.
While the Neurorack embodies a promising convergence of technology and creativity, it
is equally clear that the ﬁrst and even second iterations of the instrument represent step-
ping stones rather than the ﬁnal destination. With its strengths in real-time synthesis, it
has demonstrated feasibility and opened new doors for artists, sound designers, and re-
searchers. Yet this path is still rife with unresolved questions, engineering hurdles, and
unexplored potential. We reﬂect now on the achievements and shortcomings of this re-
search project, propose potential improvements, and consider the broader implications
and expansions that this line of research suggests.
5.4.1
Reﬂecting on Achievements
From a conceptual point of view, a central success of the Neurorack project is the demon-
stration that deep learning models can be integrated into a highly interactive, performance-
oriented instrument without relinquishing real-time responsiveness. We have shown that
sound descriptors, carefully chosen and trained through a neural model, enable both sub-
tle and dramatic transformations of the sonic texture, depending on the CV inputs and the
sound descriptor.
The selection and preparation of a carefully curated dataset played a crucial role. The
choice to focus on impact sounds, sourced from professional-quality libraries, ensured
that the learning process was aligned with the ﬁnal aesthetic goals.
This data-driven
approach circumvented many limitations of conventional synthesis techniques, offering a
direct route to expressive, realistic audio generation.
Technically, we have faced the challenge of running deep models on resource-constrained
hardware. The Jetson Nano’s GPU acceleration, combined with model optimizations and
architectural choices such as SincNet ﬁlters, allowed single-pass sound generation. Mul-
tiprocessing and careful memory management were essential to maintaining low latency
performance. Even though these approaches introduced complexity, they highlight a criti-
cal lesson: real-time deep learning synthesis is not only about model design but also about
strategic use of hardware and software frameworks to ensure seamless operations.
22 https://www.keyboards.de/equipment/neurorack-synthesizer-mit-kuenstlicher-intelligenz/
23 https://www.synthtopia.com/content/2022/01/08/new-neurorack-module-brings-artiﬁcial-intelligence-to-
your-eurorack-system/
24 https://www.matrixsynth.com/2022/01/acids-neurorack-ﬁrst-deep-ai-based.html
25 https://sonicstate.com/news/2022/01/10/the-ﬁrst-deep-ai-based-synthesizer/
26 https://www.youtube.com/watch?v=7CLeAvVj71E
27 https://www.geeky-gadgets.com/neurorack-deep-ai-based-synthesizer-17-03-2022/


<!-- ===== page 166 ===== -->

5.4 conclusion and future work
145
Furthermore, the positive reception and media attention received by the Neurorack under-
score a community interest in AI-driven modular instruments. While the project remains in
a prototype stage, it has already begun to spark conversations in music technology circles.
5.4.2
Proposed Solutions and Technological Directions
One clear pathway to improvement lies in addressing the identiﬁed limitations. The ﬁrst
prototype, though groundbreaking, revealed multiple avenues for enhancement. In this
subsection, we propose targeted solutions and strategies that can push the Neurorack closer
to maturity:
enhanced real-time interactivity:
Improving the model’s immediate respon-
siveness to CV and gate inputs is a key goal.
One approach is to integrate on-device
calibration routines, allowing the user to “teach” the model how to respond to particular
modulation signals. Another is to explore techniques like few-shot learning or embedding
small adaptation networks that ﬁne-tune parameter mappings in situ. This would foster a
more intuitive and performer-centric experience.
generative and exploratory features:
To address the desire for surprise and
spontaneity, integrating stochastic or generative components into the synthesis engine can
yield evolving soundscapes beyond predetermined interpolation curves. For instance, im-
plementing latent space sampling or adding generative adversarial modules that create
random variations of given descriptors would enliven the sonic palette. Interactive con-
trol surfaces could be introduced to navigate this latent space, allowing users to explore
unexpected timbres with the twist of a knob.
model optimization and preloading strategies:
Reducing or masking the ini-
tial burn-in period of the model is another area ripe for innovation. Potential solutions
include lightweight model caching or pre-computing certain activation paths. Develop-
ers may also experiment with mixed-precision arithmetic or novel quantization schemes
that preserve timbral ﬁdelity without incurring a heavy computational penalty.
If re-
source budgets allow, future hardware choices (e.g., compact TPU) could help achieve
near-instantaneous startup times.
customizable descriptor mapping:
Empowering users to redeﬁne how descrip-
tors inﬂuence the synthesis engine could transform the Neurorack from a ﬁxed-function
instrument into a ﬂexible platform. Building a simple graphical interface (accessed per-
haps via a connected computer or tablet) that allows users to graphically “draw” response
curves or load alternate mappings would open countless creative possibilities. Integrating
a simpliﬁed scripting layer or even a small machine learning model that learns from the
user’s preferences over time could provide a truly personalized instrument.
performance and latency tuning:
Further reﬁnement in process orchestration
can reduce the synchronization overhead.
Tools like shared-memory buffers, lock-free
queues, or carefully scheduled threads might streamline interprocess communication. More-
over, exploring real-time operating system (RTOS) kernels or minimizing the overhead of
Python-based multiprocessing by using more direct language bindings could further re-
duce latency spikes.


<!-- ===== page 167 ===== -->

146
neurorack
ai-focused firmware and software ecosystem:
As more artists embrace AI-
driven synthesis, standardizing ﬁrmware and providing robust documentation will be cru-
cial. Offering a well-documented API, preset management systems, and straightforward
onboarding guides would demystify the underlying technology. Users, particularly those
less inclined to code, should ﬁnd an accessible path to experiment and iterate, ultimately
lowering the knowledge barrier and broadening the user community.
5.4.3
Broader Implications and Long-Term Vision
Beyond immediate technical reﬁnements, the Neurorack project opens a window onto larger
themes at the intersection of music, technology, and creative expression. It represents a
profound shift in how we conceive and use instruments, suggesting a future in which
devices can learn, adapt, and propose new sounds rather than remaining static or ﬁxed.
The open nature of the Eurorack community and the collaborative spirit of open-source
projects present fertile ground for accelerated innovation. By sharing schematics, ﬁrmware
updates, and software libraries, designers, programmers, and artists can pool their exper-
tise. This collective effort could lead to more robust instruments, curated collections of
descriptor curves, model snapshots, and preset packs that cater to a wide spectrum of gen-
res and artistic visions. Finally, as AI-infused instruments gain prominence, they can serve
an educational purpose. Just as traditional synthesizers once introduced newcomers to the
principles of signal ﬂow and sound shaping, these new devices can familiarize users with
machine learning concepts. Hands-on experimentation can demystify the inner workings
of neural networks, fostering a more informed public discourse on the role and impact of
AI in the arts.
In parallel with this work, the community has seen additional proposals merging Euro-
rack modules and machine learning. For example, [135] recently introduced GrooveTrans-
former, a generative drum sequencer for Eurorack that focuses on pattern generation and
real-time interaction. Meanwhile, the series of Embedded AI for NIME28 workshops gath-
ers research on miniature machine learning models embedded in novel musical interfaces.
While these efforts differ in technical emphasis, model scope, and target use cases (e.g.,
MIDI rhythmic pattern generation for GrooveTransformer, versus real-time waveform synthe-
sis and timbral transformation for the Neurorack), they share a similar overarching goal: to
enrich modular systems with intelligent, adaptive capabilities.
While the Neurorack itself may still be evolving, its signiﬁcance as a milestone is unmis-
takable. We have shown that embedding deep learning into a modular synthesizer is not
only possible but can open unprecedented creative avenues. Each stage has contributed
to a richer understanding of what deep learning–driven sound design can achieve. The
future holds ample room for reﬁning this prototype into a robust, user-friendly, and in-
ﬁnitely more versatile instrument. Drawing on interdisciplinary collaborations, technolog-
ical advancements, and user community insights, the Neurorack can mature into a powerful
platform that continuously expands our conception of what a musical instrument can be:
ﬂuid, intelligent, and co-creative.
28 https://embedded-ai-for-nime.github.io/


<!-- ===== page 168 ===== -->

6
A RT I F I C I A L C R E AT I V I T Y
During the course of this work, the ﬁeld of deep learning has experienced a striking evo-
lution. Initially a nascent and specialized domain, it has since permeated a wide array of
artistic disciplines. No longer merely an auxiliary to creativity, AI now operates as a prin-
cipal agent within the creative process. Automated systems compose music with a level
of sophistication that challenges conventional ideas of authorship, originality, and creative
agency. The central dilemma transcends artiﬁcial creativity itself: can AI legitimately be
said to create, or does it merely simulate human artistic endeavour? This question opens
up deeper inquiries concerning the essence of creativity: whether it should be regarded
as an innate human capacity, a learned competency, or an emergent property that could
be realized in machines. If creativity proves mechanizable, what vestiges of uniqueness
remain to distinguish human from artiﬁcial creation?
To contend with such foundational questions, it is imperative to reconsider the broader
epistemological and ontological consequences of technological mediation in art. The chal-
lenges posed by AI recall an ancient debate about the transformative power of new media.
Plato’s critique of writing in the Phaedrus [61], illustrated through the myth of Thoth, of-
fers a remarkably prescient perspective from which to examine AI’s impact on creativity.
In this myth, the Egyptian god Thoth presents his invention of writing to King Thamus,
lauding it as a boon to human knowledge. Thamus, in response, admonishes Thoth by
warning that writing will generate only an appearance of wisdom, weakening memory
and authentic comprehension and interpretation. This ancient parable captures the en-
during ambivalence that accompanies any technological innovation affecting thought and
expression. Just as Plato wondered whether writing, by externalizing knowledge, might
undermine the very faculties it purports to enhance, it remains essential to ask whether
AI - by automating and externalizing artistic production - works to erode the underlying
conditions that make creativity meaningful.
The implications of the analogy are extensive. If AI disrupts the dynamic between cre-
ator and creation, then it becomes crucial to evaluate its status not just as an instrument
but as an agent in the creative act. Historical misgivings about the ability of writing to
replicate, rather than substantively embody, thought ﬁnd resonance in current anxieties
that generative models may yield the illusion of creative power at the expense of deeper
artistic intention. Instead of adhering to a narrow humanist metaphysics that rejects ma-
chine intervention or a purely cognitivist position that reduces thought to computation, a
more reﬁned position is warranted: one that recognizes AI’s transformative potential while
probing its effects on creative autonomy. This chapter unfolds through three interrelated
lines of investigation arising from these reﬂections.
First, Understanding Creativity in the Age of AI (Section 6.1) aims to recontextualize cre-
ativity within the era of AI. We begin by attempting to determine the origin, the root of
creativity, which has evolved through various historical phases (Section 6.1.1), in order
to assess its potential to be learned (Section 6.1.2). Two conﬂicting arguments emerge:
147


<!-- ===== page 169 ===== -->

148
artificial creativity
on one hand, from a historical perspective drawing on Kant [173] and Gaut [119], who
emphasize imitation and rule arguments, creativity cannot be learned; on the other hand,
contemporary perspectives offer a more nuanced view. Boden’s tripartite model [30, 31]
highlights three capacities that an agent may exercise: combinatorial, exploratory, and
transformational creativity. Each capacity is examined to determine whether it can be re-
produced by AI, ultimately revealing that the critical fault line resides in transformational
creativity, which cannot be simulated. Consequently, Section 6.1.3 delves into the essence
of this concept, identifying intentionality, emotional resonance, and cultural embeddedness as
its irreducible components, anchored in the human dimension.
The second section, The Impact on the Creative Process (Section 6.2), examines the detailed
ramiﬁcations of AI’s introduction into the creative process. To clarify why this matters,
the analysis ﬁrst highlights the role and purpose of creativity in philosophical and societal
contexts (Section 6.2.1). Subsequently, Section 6.2.2 explores the potential integration of AI
into each stage of the Wallas [321] classical model, offering an initial perspective on the
scope of this integration. Building on that foundation, Section 6.2.3 extends the inquiry
by adapting Amabile’s creativity model for electronic music composition, introduced in
Chapter 2. Central to this adaptation is the notion of embodied subjectivity, which sym-
bolizes and consolidates the three pivotal aspects of transformational creativity identiﬁed
earlier: intentionality, emotional resonance, and cultural embeddedness. The discussion
then turns to a ﬁgure that illustrates these ﬁndings, pinpointing the stages where embodied
subjectivity is particularly strong and where AI may exert considerable inﬂuence. Two cru-
cial conclusions emerge from this analysis: ﬁrst, the response generation step (core step of
this dissertation) represents a sensitive juncture at which both embodied subjectivity and
AI attain their peak potential; and second, AI has the ability to operate over multiple suc-
cessive phases, a trait exempliﬁed by modern deep-learning models capable of generating
entire musical tracks.
Lastly, the third section, From Artiﬁcial Creativity to Meta-Creativity (Section 6.3), surveys
the broader repercussions of these technological changes. It begins with a consideration
of over-automation, addressing potential dangers to artistic authenticity (Section 6.3.1). The
discussion then turns to emerging conceptions of authorship, scrutinizing the increasingly
permeable boundary between the creator and the created (Section 6.3.2). Concluding in
Section 6.3.3, the chapter investigates whether the rise of generative systems heralds a
transformative moment in the cultural understanding of creativity itself.
Taken together, these lines of inquiry shed light on the deeply rooted dilemma that AI
poses: it operates not just as a production tool but as a force challenging the philosoph-
ical assumptions that have shaped traditional accounts of creativity. As creative agency
morphs under the inﬂuence of algorithms, the pivotal question shifts from whether AI can
create to how its intervention alters the basic parameters of artistic invention. By engaging
the tensions between human and machine-generated creativity, this chapter endeavours to
move beyond simplistic polarizations, thereby exposing the more far-reaching epistemo-
logical and ontological dimensions of artiﬁcial creativity in our digitized era.
6.1
understanding creativity in the age of ai
Creativity has often been associated with forces beyond the ordinary, ranging from divine
endowments in ancient mythologies to inward, irreducible talent in later Romantic con-
ceptions. Over time, debates emerged as to whether creative capacities could be grasped
by systematic learning or whether they always elude rational explanation.


<!-- ===== page 170 ===== -->

6.1 understanding creativity in the age of ai
149
The developments in technology further sharpen these questions. Computational mod-
els can now generate work that rivals human production in certain domains, prompting
renewed scrutiny of whether algorithms truly create or merely reiterate learned patterns.
Can creativity be at least partially understood, nurtured, taught, and even modelled com-
putationally? And if so, what does that mean for age-old claims that it transcends rules,
imitation, or causal explanation?
The central claim advanced here is that creativity extends beyond formal rule-following
or technical expertise, hinging upon dimensions that resist direct codiﬁcation. Intentional-
ity anchors creative acts in a purposive stance aimed at meaningful expression; emotional
resonance infuses them with felt depth and signiﬁcance; and contextual understanding
situates them in the broader cultural and historical narratives that give creative innova-
tions their transformative power. Although modern AI can emulate some forms of com-
binational and exploratory novelty, it encounters pronounced obstacles when asked to
reconﬁgure the very rules that structure its output.
The discussion draws on views inherited from antiquity, where the poet or musician
might be seized by divine madness, and evolves through periods that place emphasis
on innate genius, leading to current debates on the teachability and ’mechanization’ of
creative processes. One objective is to show how each historical perspective enriches the
philosophical understanding of creativity, even while introducing tensions for contem-
porary AI research. Another is to clarify why radical innovations require more than a
data-driven system can provide, at least in its current conﬁgurations. By mapping these
lines of thought, the inquiry reveals where precisely human creative agency diverges from
computational imitation, and why resolving that difference may hold the key to further
technological developments that aspire to genuine creative breakthroughs.
6.1.1
Historical Perspectives
6.1.1.1
The Divine Madness
One of the most enduring strands in the philosophical study of creativity rests on the
assumption that human ingenuity stems, at least in part, from a divine or otherworldly
force. This perspective gained remarkable prominence in ancient Greece, but is also echoed
through a diversity of civilizations across time. Far from suggesting a mere cultural curios-
ity, these ancient traditions inform how creativity has been conceptualized, challenging
modern attempts to locate it within mere human skill or learned expertise.
orpheus and the sacral ambivalence of music.
Greek thought illustrates with
special clarity the deep ambivalence surrounding musical creativity. The ﬁgure of Orpheus
stands as an early symbol of this paradox. In classical mythology, Orpheus is simultane-
ously a civilizing power: he ’rationally’ subdues the chaos of the world by enchanting
wild beasts and even momentarily defying death and a spiritual or mystical force that
bridges the realms of life and afterlife. His music is said to embody the tensions that run
through Greek culture and, by extension, Western civilization: it is at once orderly and
law-giving, yet also susceptible to unbounded ecstasy and enchantment. As a singer and
poet, Orpheus thus personiﬁes two complementary modes of creativity. On one hand, it
is an elevating, rational, and civilizing capacity that shapes social order and educates hu-
man faculties; on the other, it can be a source of anarchic pleasure, drawing from states of
rapture or mania and therefore eluding conventional rules.


<!-- ===== page 171 ===== -->

150
artificial creativity
Orpheus’ mythic ambivalence preﬁgures the subsequent tension between what would
become the Apollonian and Dionysian energies in Greek thought - an interplay that re-
sounds in many philosophical discourses on art. Music emerges as a force woven with
both good and evil potentials: it can enlighten the human spirit, but also lead it astray,
dissolve moral boundaries, or provoke ’divine madness.’ Here, ’divine madness’ does not
merely indicate an absence of rational control, but rather an inspiration or possession of
something higher than ordinary reason.
pythagoras: cosmic harmony & metaphysical order.
The earliest system-
atic attempts to understand musical creativity in philosophical terms are arguably found
in the Pythagorean tradition. Pythagoras and his followers identiﬁed musical intervals as
expressions of cosmic ratios, the so-called ’harmony of the spheres’. By linking sounds to
numerical relationships, the Pythagoreans envisioned music as resonating with the very
structure of the universe. Their ideas gave rise to a sacred vision of composition and per-
formance: playing or singing in tune was not merely a technical feat, it was an act that
brought mortal souls into greater alignment with a transcendent and orderly cosmos. In
this view, the impetus for musical creation was partly rational - centered on the discov-
erable ratios behind the consonance - but the impetus was also Divine, since those same
ratios belonged to a higher metaphysical order. Music became a discipline with moral,
educational, and even mystical dimensions. The Pythagorean emphasis on mathematics
did not diminish music’s spiritual aura; if anything, it ampliﬁed the sense that creativity
in music tapped into universal truths.
plato’s oscillation: music as supreme beauty & potential corruption.
This celestial perspective on music and creation reaches a kind of apex in Plato. However,
Plato’s philosophy of music remains famously complex and even contradictory. At times,
he esteems music as a vehicle for truth, beauty, and moral education; at other moments,
he warns against its seductive power to disrupt civic stability. In the Ion, Plato dramatizes
creativity as sheer possession by the Muses.
Ion, a master rhapsode reciting Homeric
poetry, cannot account for his singular gift, indicating that it belongs not to techn¯e (skill) but
to divine inspiration. Plato states that “a poet is a light and winged and sacred thing, and
is unable ever to indite until he has been inspired and put out of his senses” [61, Ion, 534b.]
- the hallmark of “divine madness.” He extends this line of thought in the Phaedrus, where
he describes ’mania’ as an elevated state of emotional and spiritual intensity that surpasses
ordinary rational awareness and, in fact, enables the greatest artistic achievements [61,
Phaedrus, 244a.].
Simultaneously, however, Plato voices misgivings in The Republic that the potent appeal
of music to the senses might undermine rational discipline and virtue [61, The Republic,
Book III, 401d–402a.]. He recognizes the tremendous inﬂuence of rhythm and harmony on
the soul, proposing that it can mold character. And yet this power is double-edged: while
the correct forms of music nurture moral development, the ’wrong’ forms can erode disci-
pline, turning individuals away from true contemplation. Thus, in Plato’s universe, music
and creativity hover between a sacred revelation from the Muses (a gift beyond mortal
comprehension) and a disruptive force that can derail philosophical or ethical clarity.
aristotle’s perspective: mimesis, catharsis, & the soul.
Aristotle inherits
many Platonic insights but recontextualizes them through a more empirical or hedonis-
tic lens. Music remains intimately linked to the soul, though in two distinct ways. First,
in a Pythagorean vein, it reﬂects or harmonizes with the inherent structure of the soul.


<!-- ===== page 172 ===== -->

6.1 understanding creativity in the age of ai
151
Second, through mimesis, music imitates various states of the soul, moral, emotional, or
otherwise. This power of imitation underlies the important concept of catharsis, a purga-
tion or puriﬁcation of emotions. By experiencing music that mimics particular emotional
states, listeners can reﬁne or purge their own emotions. As a result, Aristotle’s aesthetic
system, while no less reverent of the potency of music, more readily admits pragmatic
and therapeutic aspects. Still, the notion that music carries quasi-divine efﬁcacy persists:
it can stir, reﬁne, or heal the listener’s psyche, indicating a deep, possibly transcendent
relationship between musical creativity and human well-being.
beyond greece: creativity as divine service in other civilizations.
Such
identiﬁcation of creativity with spirituality extends well beyond the Greek context.
In
ancient Egypt, Ptah was revered as the deity who manifested creation through speech
and thought, implying that creative acts participated in a divine and communal service.
In India, the ﬁgure of Shiva as Nataraja underscores a cosmic dance of perpetual cre-
ation, preservation, and destruction. The Natya Shastra asserts that dance, drama, and
music themselves originated not from human convention, but from divine endowment.1
It further proposes “Rasa” theory, wherein artistic performance transports audiences to a
domain of elevated consciousness, enabling spiritual and moral reﬂection.
Despite the many differences among these cultural frameworks, a consistent theme
emerges: The spark of creativity, particularly in music and poetry, cannot be fully reduced
to mundane skill or instruction. Instead, it is presented as a mystical or divine impulse,
often tinged with an aura of ’madness’. This “madness” may be revered or feared, but
is always recognized as an extraordinary condition that frees the creator from normal
constraints, granting access to realms of insight unavailable to ordinary cognition.
Together, these diverse ancient perspectives place creativity, especially musical creativity,
on a plane where rational explanation alone cannot sufﬁce. Whether anchored in the Or-
phic symbol of music that transcends life and death, in the cosmic intervals of Pythagorean,
or in Plato’s notion of divine possession, creativity persists as a phenomenon that simulta-
neously engages and surpasses human faculties.
According to the Greek account, divine madness is not mere irrationality but a catalytic
force that unlocks deeper truths about harmony, the human psyche, and the cosmic order.
While later thinkers would advance more empirical or secular theories of creativity, the an-
cient conviction that music stands close to the divine remains a vital and enduring thread
in Western thought. It also serves as a provocative counterpoint to modern efforts - span-
ning psychology to computer science - to explain or faithfully replicate creativity in strictly
naturalistic or algorithmic terms. The ancient emphasis on transcendence, inspiration, and
mania insists that there may be a hidden dimension of creation that resists systematic cod-
iﬁcation. In this sense, the divine madness of the poet endures as a central pillar in ongoing
debates about where creativity originates, and whether it can ever be fully understood -
let alone taught or mechanized.
6.1.1.2
On Genius, from the Divine to the Innate
Ideas about creativity underwent a momentous transformation from the late Renaissance
through the Romantic period, shifting gradually from a belief in external divine endow-
ment to an emphasis on innate human capacity. During the Renaissance, the revival of
humanism profoundly redeﬁned humanity’s place within the cosmos. Thinkers such as
Pico della Mirandola [76] championed the notion that individuals possess the potential to
1 The Natya Shastra, attributed to Bharata Muni, c. 200 BCE–200 CE.


<!-- ===== page 173 ===== -->

152
artificial creativity
shape their identities through creative endeavor. Whereas earlier medieval doctrines had
largely attributed creative acts to supernatural intervention, Renaissance humanists relo-
cated creative power within the human subject. Marsilio Ficino’s Neoplatonism further
enriched this view by proposing that artistic creation could elevate individuals to higher
states of understanding and beauty, bridging personal aspiration and cosmic harmony.
The ﬂourishing of new musical styles - alongside the rationalization of harmony and the
secularization of composition - demonstrated that creative agency could be exercised me-
thodically by composers who no longer merely served liturgical or courtly functions, but
increasingly sought to engage the listener both emotionally and intellectually.
The new philosophical, cultural, and literary climate that swept across Europe at the
beginning of the 15th century did not initially affect the world of music, which had largely
developed in isolation. However, the relationship between sounds and states of mind,
emotions, or what were then called "affetti," began to receive much attention, highlighting
music’s power to inﬂuence the human spirit. Expressive intentions became increasingly
signiﬁcant for philosophers, theorists, and musicians alike. Musical theories no longer
simply adhered to the traditions of the most serious theorists of antiquity and the Middle
Ages; instead, they began to base their criteria of truth on the nature and foundation of
reason. Moreover, the new harmony, founded on the major and minor bi-modal system,
was ﬁnally theorized, replacing Gregorian modality.
During the Baroque era, philosophical and scientiﬁc inquiries into acoustics and har-
mony continued to highlight the place of music as a structured, even rational discipline.
Figures such as Marin Mersenne and René Descartes situated music within a framework
of universal mathematics, focusing on physical laws rather than emotional content. Yet
this era also bred a renewed appreciation for the expressive and emotive dimensions of mu-
sic, as evidenced by debates on opera and melodrama, which attempted to merge musical
form with literary passion. Leibniz, for instance, reconciled the rational and affective di-
mensions of music: he famously deﬁned music as "Musica est exercitium arithmeticae
occultum nescientis se numerare animi."2. Even as Baroque theoreticians strove to classify
the laws of composition, the sentiment emerged that music could not be reduced to rule-
following alone; it remained a privileged means of communicating passions and stirring
the soul, foreshadowing the later Romantic exaltation of individual genius.
The philosophers of the enlightenment deepened the discussion by foregrounding reason
and progress. Although some philosophers still relegated music to the realm of the senses
or ’taste’, others, such as Rousseau, emphasized its immediacy, which they regarded as an
authentic expression of the heart. Diderot, in turn, saw the emotive power of music as a
gateway to a deeper instinctual connection with reality, suggesting that the unspoken re-
lationships of sound could surpass rational language in conveying truth. Through articles
in the Encyclopédie, Enlightenment intellectuals brought the creative arts (including music)
to the forefront of cultural discourse, acknowledging the composer as an indispensable
ﬁgure in shaping the intellectual and emotional landscape of a civilization. Nevertheless,
this period still grappled with the lingering question: was creativity simply an extension
of reason, or did it contain an irreducible innate element transcending mere imitation?
The Romantic era arose in part as a response to these Enlightenment debates, elevating
creativity as the outpouring of an autonomous, inwardly rooted force, an authentic genius
that deﬁed rational limits. Edward Young’s inﬂuential declaration that originality ’rises
spontaneously from the vital root of genius; it grows, it is not made’ [337, §43]. epito-
2 Music is a hidden arithmetic exercise of the soul, which does not know that it is counting. (Translation by the
author from French version). Leibniz, Epistolae ad diversos, letter 154 to Goldbuch (1712), in Philosophische
Werke, ed. Cassirer, Leipzig, 1906, vol. 2.


<!-- ===== page 174 ===== -->

6.1 understanding creativity in the age of ai
153
mized this view. For Young, imitation and rule-following stiﬂe creativity, transforming
’Born Originals’ into mere ’copies’. In contrast, true genius demands inward spontaneity
unblemished by external constraints. The implicit assumption here is that genius stands
apart from any learned faculty: it unfolds from the inner depths of one’s being rather than
from education or practice.
Immanuel Kant echoes and reﬁnes these sentiments in his Critique of Judgment [173].
He deﬁnes genius as “the talent (natural gift) that gives the rule to art” [173, §46–47] - an
inherently rare faculty that can neither be communicated nor acquired through learning.
Crucially, Kant maintains that “genius is completely opposed to the spirit of imitation,”
and since “learning is nothing but imitation” [173, §46–47], even the most reﬁned aptitude
for learning cannot give rise to genius. For him, genius is the wellspring of aesthetic ideas,
producing exemplary works from which others may later extract techniques, yet never
reproduce the original creative impulse. This reasoning implies that, while the works of
genius can instruct, the generative source itself remains inimitable. As Kant conceives it,
genius stands in fundamental opposition to processes of learning. His emphasis on the
dialectic between imitation and originality thus poses a direct challenge to contemporary
notions of AI-based creativity. After all, AI systems excel precisely through imitation: they
internalize statistical regularities from vast datasets and reproduce stylistic patterns. This
imitation-driven capacity, though undeniably powerful, raises the question of whether AI-
generated artifacts can ever truly transcend the conﬁnes of learned form and attain the
stature of genuine creative acts.
Romanticism radicalized and poeticized Kant’s emphasis. By placing the artist-genius at
the center of cultural life, it afﬁrmed what previous eras had perceived as transcendent or
divine, now reframed as innate imagination. Arthur Schopenhauer ampliﬁed this mystique
by insisting that ’genius and madness have a side where they touch’ and ’genius lives
only one storey above madness’ [290]. Like Plato’s poet possessed by the Muses, Schopen-
hauer’s genius was seized by something beyond conventional rationality, although in his
view it was not a heavenly spark but the direct apprehension of the “Idea” or the meta-
physical “Will.” Genius thus presupposed a unique existential standpoint that transcended
everyday cognition. In Schopenhauer’s hierarchy of the arts, which is based on their vary-
ing degrees of representation of the will, music is placed at the very top of the pyramid,
yet it also stands apart due to its uniquely privileged position: music does not merely
represent "the Ideas, or the grades of the objectiﬁcation of the Will, but the Will itself,
directly."[291, Volume I, Chapter III, §52.] All other arts objectify the will by employing
an intermediary, whereas ’music is as immediate an objectiﬁcation and copy of the whole
will as the world itself [...] Thus, music is by no means, like the other arts, the copy of
the Ideas, but the copy of the will itself, the objectivity of which the Ideas are also, so
that music represents metaphysics directly.’ [291, Volume I, Chapter III, §52.] This is why
the effect of music is ’so much more powerful and penetrating than that of the other arts,
for these speak only of shadows, but it of the thing itself.’ [291] According to Schopen-
hauer’s philosophy, music is the ultimate language, the highest form of all other artistic
expressions, and the ultimate culmination of philosophy itself.
These Romantic conceptions collectively redeﬁned creativity as an almost metaphysical
quality rooted in the inward nature of an individual. Genius was no longer framed pri-
marily as a divine visitation - as in ancient and medieval accounts - nor as the blossoming
of learned skill. Rather, it arose from an innate intensity of imagination and insight, a priv-
ileged capacity that neither formal instruction nor reason could replicate. The Romantic
focus on individual originality thereby wove together the threads of Renaissance humanism,


<!-- ===== page 175 ===== -->

154
artificial creativity
Enlightenment sensibility, and nascent critiques of rationalism into a robust mythology of
personal creative power.
Beyond merely exalting genius for its own sake, these ideas carried philosophical and
cultural ramiﬁcations that continue to resonate. If true genius cannot be taught or imitated,
then genuine innovation demands a break with established norms - an uncharted leap akin
to what Schopenhauer described as ’madness’ or ’possession’. In music, this appears as
the composer’s or performer’s pursuit of unprecedented harmonic or expressive depth,
unfettered by inherited constraints. In philosophy, it raises enduring questions about the
nature of insight: must an act of supreme originality always bypass methodical learning?
And in contemporary debates on AI, it directly challenges the plausibility of machine-based
’creativity’, which still depends on vast patterns extracted from existing works.
From the Divine to the Innate, then, signiﬁes a broader cultural arc: once understood
as a visitation from external, supernatural powers, creativity progressively came to be
located in the inner recesses of the human subject. While classical and medieval traditions
saw creative ﬂashes as divine interruptions in mortal affairs, Romanticism championed
genius as an organic faculty of the artist. By the dawn of the modern period, genius had
become synonymous with individuality, spontaneity, and imaginative force, a hallmark of
human identity itself. This intellectual journey not only revolutionized the arts and letters
of the time, but continues to provoke inquiries into whether true originality can arise in any
context governed by learned rules, whether biological or computational.
6.1.2
Contemporary Theories
6.1.2.1
Can Creativity Be Learned ?
Drawing on the historical perspectives surveyed, especially those that exalt creativity as
a manifestation of divine madness or innate genius, two inﬂuential arguments emerge
to deny that creativity can be straightforwardly learned. These arguments do not rest on
casual observations; they reﬂect deeper assumptions about the nature of learning, the
essence of creative production, and the tension between rule-bound activity and radically
novel invention.
(a) the imitation argument. [119]
1. All learning is a form of imitation.
2. Imitation is incompatible with creativity.
3. Therefore, one cannot learn to be creative.
This syllogism builds on the classical philosophical worry about mimesis (imitation) and
originality. It presupposes that to learn any skill, be it painting, composing, or theorizing,
one must imitate established models or masters. In aesthetics, the word ’imitation’ goes
back at least to Plato and Aristotle, who used the term to analyze how the arts replicate
or represent aspects of reality. Modern exponents of this position hold that if all learning
depends on copying or reproducing existing patterns, then any learner is by deﬁnition
bound by precedent. Creativity, conversely, is seen as a capacity to shatter prior models: to
produce something new, rather than to replay established forms. If learning is to imitate
and creativity is to break from imitation, then the two become mutually exclusive.
Pushing this argument further, certain Romantic and post-Romantic thinkers reinforced
the claim that true originality arises ex nihilo - an uncaused ﬂash that transcends all learned


<!-- ===== page 176 ===== -->

6.1 understanding creativity in the age of ai
155
habits. Kant’s assertion that genius ’cannot be communicated’, for instance, drives a wedge
between routine competence, acquired through imitation, and the inexplicable brilliance of
the creative mind. Any systematic approach or pedagogy seems to conﬁne the individual
within existing forms, thereby, it is argued, extinguishing the very spark of genius.
A more contemporary or psychological version of the Imitation Argument might center
on the phenomenon of ’overﬁtting’ in learning. When a student or an apprentice clings
slavishly to a model, be it a teacher, an artwork, or a set of rules - they merely reproduce
what has already been done, limiting the scope for innovation. In this sense, imitation may
yield technical adequacy, but not the kind of radical, life-altering novelty often equated
with creativity. The worry is that excessive reliance on imitation leads to repetition and
conformism, rather than freedom to explore uncharted territory.
Yet, critics of this argument often point out that ’imitation’ is not a monolithic category.
For instance, selective imitation can act as a seedbed for further transformation. Neverthe-
less, in its strongest form, the Imitation Argument remains inﬂuential among those who
uphold the mythos of creativity as something that can only emerge from an unfettered act
of genius, not from a protracted process of practice, observation, and emulation.
(b) the rules argument. [173]
1. All learning consists in following rules.
2. Following rules is incompatible with creativity.
3. Therefore, one cannot learn to be creative.
This second line of critique zeroes in on the notion that learning is essentially a rule-
governed activity. When a student acquires a musical technique, solves a mathematical
problem, or masters a painting style, they engage in rule-following. The process, as this
argument goes, is akin to applying a set of instructions or templates, whether explicitly
stated (as in textbooks) or internalized through repeated practice.
This understanding of learning resonates with intellectual traditions that see knowledge
as a matter of “knowing that” (propositional rules, explicit heuristics) or “knowing how”
(skillful procedures) that can be codiﬁed into guidelines. In either case, a rule is some-
thing reproducible and, by deﬁnition, replicable by others. Creativity, however, is often
portrayed as an abrupt transgression of existing constraints: a leap beyond or even against
accepted norms. In this sense, if one is simply applying the rules, one is doing nothing
more than following the beaten path, thus excluding the radical break or ’excess’ that
marks an authentically creative act.
Philosophically, this concern traces back to debates about the limits of rational method.
From a Kantian standpoint, rules can carry you only as far as they were designed to go:
Beyond that, you must invoke something that deﬁes codiﬁcation: the spontaneous power
of the imagination. Post-Kantian thinkers, notably those in the Romantic tradition, ques-
tion whether methodical rule-application can ever yield a Beethoven or a Blake. Instead,
they elevate a moment of inspired insight or visionary power irreducible to codiﬁed proce-
dure. More recently, Ludwig Wittgenstein’s discussions on rule following [333, §§138–242]
underscore that adhering to rules requires interpretation, which may itself be shaped by
creativity, but this twist rarely comforts those who see the normative dimension of learning
as stiﬂing genuine novelty.
In modern debates, the Rules Argument is particularly salient in conversations about
AI and algorithmic composition. If machines can generate stylistically consistent works
by following learned statistical rules, does that really amount to creativity? The suspicion


<!-- ===== page 177 ===== -->

156
artificial creativity
is that they are simply manipulating symbols within a predeﬁned system rather than
transcending that system to produce something fundamentally new. By parallel reasoning,
a human who ’learns to be creative’ by applying learned techniques could, at best, expand
or permute those techniques, but never transcend them in the heroic, transformative sense.
tension and common threads.
Both arguments - Imitation and Rules - reﬂect a
shared anxiety: methods, constraints, or learned practices rob the creative act of its es-
sential ’rupture’ with the given. They echo older theological or metaphysical concerns
in which true creativity was deemed an attribute of God (exempliﬁed by ’creation out
of nothing’) or where Romantic genius was portrayed as an almost supernatural capacity.
Whether the source of creativity is located in the divine, unconscious, or transcendental,
these views stress that authentic newness cannot arise from something as prosaic as sys-
tematic learning.
Moreover, each argument implicitly appeals to a hierarchy that privileges extraordinary
insight over ordinary competence. If being creative is understood as producing something
unprecedented that cannot be derived from antecedent principles, then any process that
relies on established models or norms appears antithetical to that high bar. The subtext is
that creativity emerges as an exception rather than a rule, hence, seeing it as teachable (or
’learnable’) seems to domesticate what is fundamentally wild.
incompatibility or false dichotomy?
Yet these arguments also rest on certain
rigid assumptions. The Imitation Argument pictures learning as mere copying rather than
an adaptive, interpretive process that might integrate, remix, and surpass its sources. The
Rules Argument similarly construes rule-following as a closed system, obscuring the pos-
sibility that rules might be heuristics open to variation, capable of generating new patterns,
or that rules themselves can be revised from within the creative practice. Philosophers like
Karl Popper have argued that scientiﬁc innovation - which can be analogized to creativity
in the arts - emerges through ’conjectures and refutations’, a cycle of learning in which
new rules evolve out of attempts to solve problems [253]. In such a view, ’following rules’
does not necessarily mean ’obeying them blindly’.
Yet for many defenders of these arguments, the familiar image of “standing on the
shoulders of giants”3 already presupposes an external vantage point or a leap of insight
that is precisely not deducible from prior rules or straightforward imitation. Even when
one modiﬁes an existing rule, they might contend, such modiﬁcation either constitutes
another instance of rule-following at a higher level or manifests as an inexplicable “aha!”
moment beyond the scope of learning. Thus, from the perspective of the strongest formu-
lations of the imitation and rule arguments, efforts to “tame” creativity through systematic
approaches remain fundamentally unsatisfying.
the crux of creative paradox.
Ultimately, these two critiques pinpoint a paradox
at the heart of creativity. On the one hand, historical and contemporary testimonies sug-
gest that genuine paradigm-shifting creativity feels qualitatively different from ordinary
forms of cognition, often experienced as a breakthrough, a revelation, or a leap that es-
capes formulaic explanation. On the other, innovation rarely happens in a vacuum. Even
the most groundbreaking artists and thinkers built their expertise on an existing founda-
tion of skills, traditions, and frameworks that they initially imitated or learned. The crucial
question is whether this gradual mastery process can alone explain the phenomenon of rad-
3 “If I have seen further, it is by standing on the shoulders of giants” - a phrase famously attributed to Isaac
Newton in his 1675 letter to Robert Hooke.


<!-- ===== page 178 ===== -->

6.1 understanding creativity in the age of ai
157
ical novelty, or if there is always a ’remainder’ that deﬁes learning and must be attributed
to something else (innate genius, luck, madness, or a higher power). It is this tension that
fuels the skepticism embodied in the Imitation and Rules Arguments: a reluctance to be-
lieve that the sublime force of creativity can ever be rationalized, systematized, or taught
in any ordinary sense.
From ancient philosophers who considered creativity a divine intrusion into the human
sphere to modern proponents of the ’genius cult’, the idea that creativity simply cannot be
acquired through imitation or rule-following has a long and formidable pedigree. These
arguments remain potent challenges for anyone seeking to explain creativity in empiri-
cal or computational terms, setting the stage for the contemporary counterarguments that
hold that learning, in a nuanced sense, might nevertheless provide a crucial foundation for
authentic creativity. Indeed, while the Imitation and Rules Arguments underscore long-
standing anxieties about whether creativity can be cultivated, they rest on assumptions
that many contemporary theorists have sought to revise. The following section examines
counterarguments that challenge these claims, proposing instead that learning, rather than
stiﬂing creativity, can at least partially serve as its foundation.
6.1.2.2
Contemporary Counterarguments: From Imitation to Heuristics and Beyond
Modern philosophers, psychologists, and cognitive scientists have increasingly challenged
the view that learning is antithetical to genuine creativity. They argue instead that the two
are inextricably intertwined and that any hard-and-fast dichotomy between “rule-bound
learning” and “unfettered creative genius” neglects the complexities of how individuals
actually acquire and transform knowledge.
Not only do these arguments counter the
classical claims that imitation and rule-following stiﬂe originality, they also illuminate the
positive role learning plays in scaffolding creative thinking.
Berys Gaut has been particularly inﬂuential in dissecting the assumption that learning is
based solely on rote imitation. Drawing on cognitive psychology, philosophy of mind, and
aesthetics, Gaut contends that imitation, while often necessary, should not be narrowly con-
strued as mindless copying [118, 119]. In fact, a learner might begin by replicating existing
models or adopting rules, but the process quickly evolves into adaptive experimentation.
Gaut’s notion of ’generative learning’ emphasizes that learners actively reorganize, dissect,
and combine acquired skills or concepts, a process supported by ﬂexible heuristics rather
than unyielding algorithms. This distinction between rigid procedures (algorithms) and
open-ended strategies (heuristics) parallels earlier insights from thinkers like Popper, who
proposed that scientiﬁc progress emerges less from slavish adherence to rules than from
conjectures, refutations, and creative leaps [253]. In Gaut’s reconceptualization, heuristics
serve as scaffolds that encourage risk taking, reinterpretation, and novelty, often culminat-
ing in results that exceed the original boundaries of instruction.
Psychological research further bolsters these philosophical arguments. Piaget’s theory
of cognitive development, for example, points to the ways children ’accommodate’ new
information and ’assimilate’ it into existing schema [245]. Even if early learning appears
imitative, that imitation quickly mutates into something more dynamic as children reorga-
nize knowledge for their own purposes. Continuing in similar veins, Lev Vygotsky’s socio-
cultural model underscores the collaborative dimension of learning: novices co-construct
solutions with experts, eventually internalizing and innovating collective practices [1]. Far
from being the enemy of creativity, social imitation becomes a crucible for imaginative rein-
terpretation, building the foundation from which individuals can diverge and ultimately


<!-- ===== page 179 ===== -->

158
artificial creativity
forge original ideas. In other words, imitation does not freeze the learner in a rigid mold;
it grants entry into a cultural and conceptual domain, which can then be reshaped.
In addition, Berys Gaut’s emphasis on the active role of judgment and evaluation chal-
lenges the assumption that rule-following inherently precludes creativity. As thinkers from
Immanuel Kant to Arthur Koestler have observed, original insight often arises not in spite
of constraints but through them [173, 186]. Gaut likewise observes that acquired techniques,
conceptual schemas, and aesthetic norms serve as a reservoir of “raw materials” that can
be recombined into new constellations of meaning. Learning the rules of harmony, for
instance, does not conﬁne a composer to ﬁxed formulas; rather, it equips them with a lex-
icon of harmonic progressions to bend or subvert in unforeseen ways - a process capable
of producing radical musical innovation. While imitation or rule-following may underpin
combinatorial or exploratory forms of creativity, they can equally provide the foundation
for transformative acts in which entire frameworks are transcended or reimagined.
Finally, these modern perspectives highlight a broader notion of creativity as a disposi-
tional cluster, as Gaut proposes, encompassing novelty seeking, openness to experience,
evaluative discernment, and intrinsic motivation (see 2.2.3.1). In other words, the skill
to generate fresh possibilities is intimately tied to the willingness to recognize their value,
reﬁne them and persevere through missteps. Mihaly Csikszentmihalyi’s concept of ’ﬂow’
similarly underscores how sustained immersion in a learned practice fosters heightened
creativity [68]. Rather than portraying learning and creativity as irreconcilable opposites,
these theorists maintain that systematic training often precedes, supports, and even pro-
pels innovative achievements.
In this respect, contemporary counterarguments do not
merely negate the Imitation and Rules Arguments; they invert them, suggesting that some
degree of imitation and rule-following is actually crucial to creative success. Much like
a writer who masters grammar so thoroughly that grammatical conventions become a
springboard for stylistic invention, the creative mind thrives on learned constraints pre-
cisely because they become pliable catalysts rather than rigid cages.
Taken together, these insights conﬁrm that learning, far from ’killing’ creativity, is a
dynamic, integrative process that can generate new conceptual spaces and reconﬁgure in-
herited patterns. Rather than envisioning creativity as a lightning bolt from the heavens
or an ineffable gift that resists any form of instruction, modern philosophers and cogni-
tive scientists propose a more gradual, iterative model. By paying attention to adaptive
imitation, ﬂexible heuristics, and the interplay between social and individual factors, these
theorists open the path to understanding how creativity can indeed be cultivated, both
in individuals and in collaborative settings. In doing so, they recast creativity not as the
antithesis of learning but as an artful continuation of it. The philosophical reconceptual-
ization of creativity as an adaptive and heuristic-driven process raises a crucial question:
Can empirical models offer further insight into how creative acts emerge? The next sec-
tion explores how causal explanations in psychology and neuroscience contribute to our
understanding of creativity without reducing it to mechanistic determinism.
6.1.2.3
Causality, Empirical Models, and the Boundaries of Explanation
A key development in contemporary debates on creativity is the recognition that creative
acts can be causally determined without thereby becoming reducible to blind mechanism.
Maria Kronfeldner, for instance, argues that acknowledging various psychological, cul-
tural, and neurological inﬂuences on creative work does not eliminate its novelty or signif-
icance [191]. Rather, it opens new avenues for empirical research, suggesting that creative


<!-- ===== page 180 ===== -->

6.1 understanding creativity in the age of ai
159
insight can be systematically investigated, though never exhaustively captured, by models
that probe how original ideas arise from intersecting causal networks.
Rather than viewing causal determination as antithetical to free artistic or intellectual in-
vention, Kronfeldner’s stance aligns with a ’compatibilist’ perspective. In this framework,
one can concede that creativity has preconditions, biological, socio-cultural, and even com-
putational, while still afﬁrming that genuinely surprising or meaningful outcomes can
arise from these conditions.
Although Kronfeldner’s approach is primarily concerned with creativity in an empirical
and cognitive framework, it bears structural similarities to broader metaphysical perspec-
tives that resist rigid determinism. Bergson, for example, in [25], asserts that ’life is a real
creative evolution’ driven by an irreducible élan vital. Rather than subordinating novelty
to deterministic or mechanical principles, Bergson argued that genuine creativity emerges
through a perpetual process of becoming: an inventive thrust that is neither wholly pre-
dictable nor purely random. Time, for Bergson, is not a static series of instants but an
ever-changing ﬂux in which new forms and ideas emerge. Creativity thus signals a kind
of openness in the causal tapestry, one in which unforeseen possibilities can still arise.
Alfred North Whitehead similarly located creativity at the heart of reality, but approached
it through the lens of process. In [332], he famously described the cosmos as a ’creative
advance to novelty’, underscoring that the fundamental entities of existence are not static
substances but interlocking events in continual formation. Far from dismissing causality,
Whitehead viewed it as a dynamic interplay in which each occasion of experience inherits
certain conditions from the past, yet also possesses a measure of autonomy that allows for
unprecedented actualizations. Creativity, in his account, is the principle that drives these
emergent actualities forward: it is the ongoing formative power behind the very processes
that constitute reality.
Kronfeldner’s analysis parallels these perspectives in insisting that causality, far from
dissolving creativity into a rigid formula, clariﬁes how newness materializes at the in-
tersection of heredity, environment, and the potential for unforeseen arrangements. If,
as Bergson and Whitehead suggest, creativity emerges from a dynamic interplay of con-
straints and freedoms, then an empirical grasp of those constraints might illuminate how
novelty arises without predetermining which novelties must emerge.
The empirical study of creativity not only informs our understanding of human cogni-
tion but also has profound implications for AI. As AI systems increasingly demonstrate
novel outputs, a pressing question emerges: Can machines genuinely exhibit creativity, or
do they merely recombine existing patterns in sophisticated ways? To address this, we
turn to computational models of creative thought.
6.1.2.4
Combinational and Exploratory Creativity in AI: Modeling Knowledge and Operations
From a computational perspective, Margaret Boden’s inﬂuential tripartite framework of
creativity - combinational, exploratory, and transformational - exempliﬁes how such an empir-
ical approach might be carried out [30, 31]. Her distinction underscores the importance of
accurately identifying which creative capacities that an agent (human or machine) exercises.
1. Combinatorial Creativity: Generating novel ideas by recombining familiar concepts
in unfamiliar ways - a process reminiscent of Arthur Koestler’s “bisociation,” whereby
distinct cognitive frames intersect to yield fresh insights [186].


<!-- ===== page 181 ===== -->

160
artificial creativity
2. Exploratory Creativity: Systematically exploring a given conceptual space - deﬁned
by existing rules, categories, and constraints - to discover hitherto uncharted conﬁg-
urations that remain consistent with the existing rules or boundaries of that space.
3. Transformational Creativity: Altering the rules and constraints themselves, thereby
reshaping the underlying conceptual space in which creativity operates, so that gen-
uinely unprecedented possibilities - outcomes that could not have arisen within the
previous framework - can emerge.
Empirical research in AI exempliﬁes how combinational and exploratory creativity can be
implemented by computational models. This capacity rests on two major pillars found
in cognitive and computational theories of creativity: (i) the organization and retrieval of
information, and (ii) the operations applied to that knowledge, especially for re-combining
or incrementally modifying it.
Margaret Boden notes that “within a given conceptual
space, many thoughts are possible, only some of which may have been actually thought”
[30, p. 4], highlighting how some spaces harbor more possibilities than others.
modeling knowledge in ai: reification and retrieval.
The cognitive tradi-
tion often posits that humans engage in creative thought by segmenting large, ill-deﬁned
problems into smaller, more tractable ones [298]. From this perspective, AI research has
endeavored to mimic creative behaviors by developing models that store, organize, and
retrieve knowledge in ways that facilitate innovation. Concretely, advanced AI architec-
tures rely on representation learning [21], encoding content in hierarchical or distributed
forms that approximate human associative memories. Neural models such as Transform-
ers [319] leverage ’attention’ mechanisms to selectively weight relevant information from
vast datasets, a process that - while computationally distinct - bears a functional resem-
blance to how humans retrieve conceptually distant associations when they become salient
to the creative act [326].
Boden suggests that the elements and operating rules of a conceptual space can, in many
cases, be formulated within computer programs, particularly in the context of symbolic AI,
thereby enabling computational systems to replicate human-style problem-solving within
deﬁned boundaries [30]. Indeed, she has used this insight to argue that computers can
be creative while also advocating a computational model of the mind to explain how
human creators navigate and expand conceptual spaces. Such programs then capitalize on
established knowledge structures to produce new combinations - an approach crucial for
combinational creativity, where novel outcomes arise from reconﬁguring existing elements
under established constraints.
In practice, this capacity enables AI to generate combinational novelty by blending stylistic
elements from different sources. Techniques like neural style transfer and timbre transfer
illustrate how the system can reorganize existing features, producing outputs that, while
sometimes surprisingly fresh, ultimately reﬂect the bounds of its training set [79]. What
emerges is a mathematically orchestrated “reiﬁcation of ideas,” whereby patterns gleaned
from data are recombined in permutations that AI can easily propose but not existentially
reﬂect upon. Such combinational creativity often dazzles, yet the novelty is circumscribed
by historical and statistical precedents.
exploring conceptual spaces through re-organization and incremental
change.
Beyond mere combination, AI can also exemplify exploratory creativity: the sys-
tematic search for a deﬁned conceptual space. Drawing on Herbert Simon’s insight that
complex tasks can be decomposed into smaller “operators” [298], many generative models


<!-- ===== page 182 ===== -->

6.1 understanding creativity in the age of ai
161
parse a domain into discrete parameters - be they melodic intervals, chord progressions,
or timbral features - and then iteratively modify them. This approach aligns with the “op-
erations” studied in cognitive science, such as modiﬁcation (tweaking an existing idea), as-
sociation (combining multiple elements), or analogy (transferring an idea from one domain
to another). AI can effectively replicate these maneuvers, either by local transformations
(e.g., shifting pitches, rebalancing mix parameters) or by learning how different musical
ideas might analogically map between styles.
Simultaneously, the path-of-least-resistance model [325] holds that humans often retrieve
the most typical or prototypical examples when generating new ideas. Analogously, many
generative AI models produce outputs that cluster around “central” stylistic tendencies,
only venturing into more unusual conﬁgurations if speciﬁcally guided to do so. A system
may, for instance, rely on “attention masks” or “latent inhibitions” to incorporate more
remote patterns, thereby expanding novelty at the possible expense of cultural coherence
[102, 319]. Yet even these expansions remain tethered to bounded transformations of known
data, rarely challenging the deeper rules that organize the conceptual space. Within Bo-
den’s framework, this exempliﬁes what she calls exploratory creativity: the resulting ideas
were already latent in the existing space, even if they were never previously realized [30].
the limits of ai exploration.
Despite the success of such computational methods
in reassembling and extending musical possibilities, their algorithmic nature constrains
them to a search (however vast) within predeﬁned representational schemas. Even the
transformers that revolutionize natural language processing remain anchored to the distri-
bution of patterns in their training data. As a result, while they can convincingly mimic or
extrapolate from existing norms, they do not selectively break those norms at a higher level
of conceptual redeﬁnition. Boden contrasts this kind of bounded novelty with her notion
of transformational creativity, wherein “an entire style is rendered obsolete” by altering the
conceptual space itself [30, p. 6]. In music, Arnold Schoenberg’s daring step of “dropping
the home-key constraint” ushered in atonality, an impossible move within the conventional
rules of harmonic resolution. Such transformation entails a fundamental revision of the
very framework in which creativity takes place - something AI, in its current forms, never
achieves unprompted.
Hence, the key difference lies in the ability to challenge the “rules of the game,” a step
that demands critical or self-reﬂective stances on the context itself. The same mechanisms
enabling AI to produce abundant variations - attention-based retrieval, modular transfor-
mations, latent space interpolations - limit it to a domain circumscribed by its learned or
encoded categories. Consequently, AI can robustly implement combinational and exploratory
creativity, yet it falters in reimagining the broader conceptual frameworks in which those
combinations and explorations occur. As we turn next to the question of transformational
creativity, the gulf between automated novelty and the radical subversion characteristic of
many human innovators becomes increasingly evident.
While AI can recombine and explore conceptual spaces with remarkable ﬂuency, its
ability to engage in transformational creativity remains contested. The following section
examines what distinguishes transformational creativity and why self-transcendence plays
a critical role in creative breakthroughs.
6.1.2.5
Transformational Creativity and the Necessity of Self-Transcendence
Where modern AI struggles is in the sphere of transformational creativity, which not only
designs new solutions within a conceptual space but also actively reconsiders the very


<!-- ===== page 183 ===== -->

162
artificial creativity
boundaries that deﬁne that space. This kind of creativity entails the ability to break with
inherited structures, question prevailing modes of thought, and introduce genuinely novel
frameworks of meaning. Such a capacity resonates with Heidegger’s characterization of
Dasein as the only being that not only exists but also interrogates its own existence. For
Heidegger, Dasein is fundamentally questioning, capable of problematizing its own pre-
suppositions and asking what it means to be at all [145]. This power of questioning, or
Fragwürdigkeit, is not a mere intellectual exercise but an ontological condition: the ability
to interrogate one’s own conceptual space and reconﬁgure it in light of new possibilities.
Transformational creativity demands precisely this - the capacity not just to generate novel
elements within an existing framework but to dismantle, reconstruct, and redeﬁne the
framework itself.
This process is deeply tied to the notions of self-reﬂection and self-transcendence, which are
central to human creative agency. Self-reﬂection can be understood in a phenomenologi-
cal sense as the capacity to turn consciousness upon itself, to examine its own operations
and presuppositions [138]. It enables a creator to step back, assess inherited traditions or
stylistic constraints, and recognize them not as absolute givens but as contingent, muta-
ble structures. Self-transcendence, by contrast, refers to the ability to go beyond oneself,
not merely reﬂecting on existing structures but actively surpassing them. As Jaspers artic-
ulates, human existence is fundamentally characterized by an ongoing state of transcen-
dence, never reaching a ﬁnal or complete form [167]. This perspective underscores that
genuine creativity extends beyond mere self-awareness; it entails the capacity to surpass
one’s own limitations, engaging with new ontological and aesthetic possibilities.
The link between these capacities and intentionality is crucial. If self-reﬂection enables
an artist to recognize constraints and self-transcendence allows them to move beyond
them, intentionality, understood in the phenomenological tradition as the directedness
of consciousness toward meaning [226], ensures that this movement is neither random nor
purely reactive. Transformational creativity does not only operate through serendipitous
accidents but through deliberate acts of redeﬁnition. It requires the capacity to decide that
an entire style is obsolete, propose an alternative set of aesthetic values, and instantiate
those values in subsequent work.
This is where modern AI ultimately falls short. While it can produce novel outputs and
convincingly mimic stylistic shifts, it lacks the capacity for ontological reﬂection that en-
ables genuine transformation. AI does not interrogate its own conditions of operation, nor
does it transcend them - it merely extrapolates from pre-existing data, functioning within a
conceptual space without ever questioning its parameters. Even when AI-generated works
appear surprising or subversive, they remain devoid of the critical self-awareness and
intentional rupture that characterize truly transformational creativity. This distinction -
which delineates much of what separates human from artiﬁcial creative processes - lies at
the core of the ongoing philosophical debate over the limits of computational imagination.
In philosophical terms, one might say that these models, despite their ability to instanti-
ate surprising outcomes, lack the intentional stance to recognize and justify deviations from
established norms. Despite subjective experiences, existential commitments, or socially
embedded interactions that sustain human creative revolutions, AI remains conﬁned to
subtle reshufﬂings of inherited patterns. That AI can exhibit novelty or generate pieces
that surprise human observers does not sufﬁce to spark a fundamental redeﬁnition of the
rules governing an artistic or intellectual domain. The leap from exploratory to transfor-
mational creativity often hinges on bold conceptual reconﬁguration, difﬁcult to undertake
without a lived sense of meaning and context.


<!-- ===== page 184 ===== -->

6.1 understanding creativity in the age of ai
163
Ultimately, empirical inquiries advocated by Kronfeldner and framed in Boden’s taxon-
omy underscore that creativity need not be treated as an ineffable phenomenon resistant to
causal explanation. Psychological and computational research increasingly reveal how cre-
ative acts, long seen as mysterious, can be at least partially illuminated through systematic
study. Yet these same investigations also highlight where contemporary AI systems remain
limited, implying that further leaps in machine creativity may demand profound advances
in our grasp of human subjectivity, cultural participation, and self-reﬂective agency. A
robust ’computational model of the mind’, as Boden suggests, may help explain certain as-
pects of how humans create, but it might need to address the intricate social or existential
dimensions that shape radical innovation.
In this connection, Jürgen Schmidhuber’s work on artiﬁcial curiosity provides another
relevant angle: by designing AI systems motivated to “experiment” and autonomously
explore, Schmidhuber formalizes how algorithms might seek novel outcomes through in-
trinsic motivation [285, 286]. His concept of an “artiﬁcial scientist” or “artiﬁcial artist,”
driven by rewards for unpredictability reduction or pattern-discovery, suggests a path
toward self-directed discovery. While this can lead to unexpectedly creative outputs - AI
spontaneously exploring styles or techniques - it remains unclear whether such algorithms
can undertake the deeper redeﬁnitions that typify transformational creativity. The tension
remains between a mechanism that hunts newness for internal reward and a reﬂective
stance that questions its own boundaries.
Delving even further into the subject, a fundamental aspect of transformational creativ-
ity lies in the power not merely to generate novel conﬁgurations within a given conceptual
space, but to dismantle and recast the underlying rules that lend that space its coherence.
As Boden phrases it, when a creator discards or rewrites certain rules, they make previ-
ously “downright impossible” outcomes suddenly feasible [31, p. 228]. Although current
AI architectures excel in combinational and exploratory creativity, they typically operate
by navigating and rearranging inherited parameters rather than upending them. They
can sample from vast datasets, detect complex patterns, and fashion outputs of startling
originality in form or style, yet they do not enact the more radical intervention in which
entire categories, norms, or criteria of evaluation come under scrutiny and are remade.
More than setting a computational goal, an algorithm simply cannot elect to challenge or
reinterpret the norms it is trained to optimize. Hence, as seen above, it lacks intentionality,
a purposive orientation toward the meaning and value of the creative act itself. Bereft of
such self-directed evaluative capacities, an AI system remains bound to its training dis-
tribution and optimization metrics, thereby limiting its ability to question or redeﬁne its
own objectives. Moreover, while machine learning models can replicate affective content
and sometimes provoke striking emotional responses in human observers, they do not
themselves experience the passions, longings, or dissatisfactions that often impel human
creators to overturn established practices. In other words, they lack emotional resonance,
a dimension essential for sparking the existential engagement that fuels transformational
leaps. Finally, transformational innovations typically manifest within a fabric of commu-
nal assumptions and living traditions that help shape both the impetus to rebel against
prevailing norms and the idiom in which such a rebellion is conceived. Yet current AI
architectures, although capable of ingesting vast cultural corpora, only approximate such
contexts statistically rather than performing the kind of self-transcending critique that re-
conﬁgures communal assumptions. In this sense, they fail to attain the requisite contextual
understanding that would enable them to situate their outputs meaningfully within, or even
against, prevailing norms.


<!-- ===== page 185 ===== -->

164
artificial creativity
Thus, a deeper account of why present-day AI struggles to enact these more radical
forms of innovation emerges when one considers the triad of intentionality, emotional
resonance, and contextual understanding. Without these interconnected capacities, AI can
exhibit considerable novelty, yet rarely engages in the genuine reconstruction of conceptual
spaces that characterizes transformational creativity: If it can mimic surprise, it can surely
not yet rewrite the rulebook.
Thus, if transformational creativity is what enables paradigm shifts, what are its essen-
tial ingredients? The next section examines three interrelated dimensions - intentionality,
emotional resonance, and contextual understanding - that underpin the capacity to break
from inherited models and reshape creative domains.
6.1.3
Essence of Transformational Creativity
As highlighted in previous sections, the gap between sophisticated AI outputs and the
more radical, transformational creativity displayed by humans can be partly traced to three
interrelated capacities: intentionality, emotional resonance, and contextual understand-
ing. Although modern AI systems excel at combining and exploring patterns within given
conceptual spaces, they often lack the internal motivations, affective depths, and nuanced
cultural frameworks that enable human innovators to rewrite the conceptual rulebook. This
section delves into each of these dimensions in turn, illustrating why they remain crucial
to the more profound forms of creative upheaval and innovative shifts
6.1.3.1
Intentionality in Creative Acts
A recurring theme among philosophers is that true artistic or intellectual creation springs
from inner sources of motivation and spontaneity. In ordinary language, “intentionality”
often means “doing something on purpose”, but in philosophy, particularly since Franz
Brentano [38] and Edmund Husserl [160], it has taken on a more precise signiﬁcance: the
idea that consciousness is always about something. A mental act has an object; it points
beyond itself and thus exhibits ’aboutness’. When we see a painting, for example, our
experience is not a mere internal event but a directed attention to shapes, colors, and what
they might mean. Philosophers of art, such as Susanne Langer and R. G. Collingwood,
argued that artworks serve as symbolic expressions of feeling or thought - intentional con-
structions that resonate with the mind of the beholder [56, 197]. In these frameworks, the
’directedness’ of an artwork toward signiﬁcance involves the intentional shaping of the
materials by the artist and the viewer’s interpretive engagement.
In more contemporary terms, John Dewey’s [81] underscores that the power of art arises
from engaged encounters, in which both the artist and the audience dynamically act upon
and respond to the medium. Dewey insists that any creative endeavor - musical compo-
sition, painting, or poetry - derives its richness from being intentionally oriented toward
meaningful communication or personal expression, not simply the accidental result of
technique. Thus, for Dewey, the artist’s deliberate efforts to convey ideas or emotions, and
the viewer’s active reception, jointly constitute the intentional structure of the art. In this
way, intentionality in the arts can be explained more simply: When we create, we do so
about something, an idea, emotion, or vision, and when we respond, we likewise direct
our consciousness toward interpreting that creative gesture.
Crucially, the concept of intentionality in this discussion refers to the agent’s capacity
to take intentional action and make reﬂective choices. It is distinct from the philosophical
notion of Intentionality (with a capital “I”), as formulated by Brentano [38], which denotes


<!-- ===== page 186 ===== -->

6.1 understanding creativity in the age of ai
165
the ’aboutness’ of mental states, how thoughts, beliefs or desires can be directed toward
something. Our focus here is on intentionality in the action-oriented sense: the way a creator
shapes a process through conscious decisions and reﬂective judgment.
agency in creativity:
beyond novel outcomes
Philosophers such as Berys
Gaut [118, 119] and Dustin Stokes [308] have argued that creativity involves more than
producing novel or valuable outcomes. By their account, an agent must knowingly guide
the creative process, using deliberate choice and critical discernment. This emphasis on
agency means that the creative act is not just the product of accident or spontaneous sparks
of inspiration; it emerges from a creator who exercises control over why and how something
new is brought forth.
Concentrating only on the end product can obscure this deeper dimension of creativity.
Gaut illustrates the point with natural phenomena such as a uniquely shaped snowﬂake or
a striking sunset [118, 119]. Though these might be beautiful or remarkable, they are not
creative in the relevant sense, because no agent stands behind their formation. Carruthers
[49] and Stokes [308] similarly emphasize that creativity hinges on intentional action (low-
ercase “i”) by a responsible creator. The label “creative” is thus reserved for outcomes
that are guided by an agent’s purposeful decisions. This stance highlights the difference
between random happenstance and those innovations that come from autonomous and
reﬂective choice. Kieran’s work further supports this perspective, noting that an agent’s
cognitive processes and evaluative decisions imbue creative expressions with their deeper
signiﬁcance [178].
Such an emphasis on intentionality helps clarify why attributing creativity to AI systems
is so controversial. Although AI may generate strikingly original outputs, it does so by
executing algorithms, following gradients or sampling distributions extracted from data -
without understanding why a particular conﬁguration might have meaning or merit. From
the standpoint of agency, an AI model cannot choose to pursue a personal aesthetic vision
or to deviate from embedded norms out of genuine volition. Gaut and Stokes stress the
importance of reﬂection, risk taking, and purposeful exploration: qualities that suggest a
tension between mere machine-generated novelty and the human ability to situate creative
production within a moral or existential framework. While AI can be engineered to opti-
mize for certain goals, it does not occupy the same position as a human artist who might
consciously revise the very aims of a project in light of evolving intentions.
From this angle, the philosophical notion of agency prompts us to ask whether we can
meaningfully credit algorithms with creative agency. If no agent deliberates over why an
artwork should take one form rather than another, is there genuine creative will involved?
Or does AI function merely as a sophisticated tool - a force multiplier for human aims -
rather than an autonomous source of creative impetus? The distinction between Brentano’s
Intentionality (the aboutness of mental states) and the intentionality of directed, reﬂective
action thus becomes crucial. We are primarily concerned with the latter when we speak
of creativity: the deliberate formation of goals and the capacity to act upon them in a
meaningful way. This perspective foregrounds the role of conscious agency in creative
endeavors, reminding us that true creativity, as characterized in much of the philosophical
tradition, is about more than novelty: it arises through the reﬂective, purposeful pursuit
of something new.
art’s metaphysical impetus
Hegel’s complex philosophy of art, as presented in
[144], posits that art is a key moment in the self-unfolding of the Absolute Spirit. He de-
scribes three main stages in the evolution of art - symbolic, classical, and romantic - each


<!-- ===== page 187 ===== -->

166
artificial creativity
corresponding to a distinct manifestation of the Spirit. According to Hegel, art’s mission
is “to bring before sensuous contemplation the truth as it is in the spirit,” [144, vol. 2, p.
623.], a process requiring some external, material element to embody the Absolute. At
the romantic stage, music becomes especially signiﬁcant because it draws upon a double
interiority: the intangible, temporal vibrations of sound itself and the subjective soul it
communicates. Hegel repeatedly emphasizes that music must express emotion, thus re-
vealing not only ﬁnite feelings but also inﬁnite dimensions of spiritual life. By design, art
here functions as a vessel of subjectivity: the intentional act of the artist translating Spirit
(or the Idea) into sensory form. Although Hegel does not employ the term ’intentionality’
in the precise phenomenological sense later developed by Brentano and Husserl [38], his in-
sistence that art manifests an overarching rational or spiritual content implies that creative
acts intend, that is, they point toward a deeper truth. In this proto-phenomenological view,
creativity is purposeful, aiming to disclose the Idea within material limits, and serving as
a pivotal element in the dialectical evolution of art and human culture.
Where Hegel sees art as enacting the dialectical advance of Spirit toward self-realization,
Schopenhauer instead locates the wellspring of creation in the Will, an irrational and striv-
ing force pervading all existence [291]. For Schopenhauer, music uniquely embodies the
essence of the Will, far more directly than visual media such as painting or sculpture.
While other arts represent Ideas, speciﬁc objectiﬁcations of the Will, music is its ’most di-
rect copy’, providing profound insight into the hidden noumenal dimension of the world.
Here, too, one can discern something akin to intentionality. Schopenhauer’s emphasis on
the genius who ’loses himself’ in aesthetic contemplation underscores that genuine cre-
ativity arises from a subjective and lived encounter with the Will [291, Vol. I, Book 3]. The
creative act is thus animated by an inward immersion into the deepest forces of reality,
imparting to the work an especially intense resonance. In phenomenological terms, one
might say that genius intentionally directs consciousness toward the Will-as-Idea, molding
raw energy into a form that evokes awe, sublimity, and longing: an act of disclosure, in
the sense later explored by existential and phenomenological thinkers.
Although Hegel and Schopenhauer occupy opposing poles - Hegel’s Spirit as a rational
totality versus Schopenhauer’s Will as a dark, striving principle - both argue that creativity
rests on a powerful inner impetus directed toward something beyond mere empirical real-
ity. Whether it is ’Spirit’ seeking realization or ’Will’ demanding expression, these frame-
works insist that authentic artistic creation originates in a subject purposively engaging
in a profound metaphysical world. In contemporary terms, they suggest that creativity is
inherently intentional: it aims at, or is about, a domain of depth, whether conceived as the
Absolute, the Idea, or the Will. Consequently, these classical philosophers offer valuable
precedents for modern debates on how artistic novelty transcends random combination or
rote manipulation of patterns, grounding the act of creation in a rich interior engagement
with the fundamental forces of existence.
the missing inner horizon.
Transposing these insights into the modern context
of AI reveals stark contrasts. Recent AI systems can produce music or imagery that seem-
ingly rivals human creativity, yet they do so through data-driven processes rather than a
directed encounter with Spirit or Will. A classical touchstone here is John Searle’s Chinese
Room Argument, which proposes a thought experiment to show that computers manip-
ulate symbols without truly understanding them. Searle famously writes, “syntax is not
semantics,”[294, 417–457, esp. p. 418.] meaning that the mere manipulation of formal sym-
bols (syntax) does not equate to genuine comprehension (semantics). To illustrate, Searle
asks us to imagine a person in a room who knows no Chinese but is given batches of Chi-


<!-- ===== page 188 ===== -->

6.1 understanding creativity in the age of ai
167
nese characters alongside detailed English instructions for how to correlate and reorder
them. Even if these instructions enable the person to produce answers that seem ﬂuent
to outside observers, the person in the room never understands the Chinese conversation.
Analogously, although a computer (or an AI model) can process inputs, rearrange them,
and output results that appear intelligent, it lacks the subjective awareness or grasp of
meaning that characterizes genuine thought.
From a Schopenhauerian or Hegelian perspective, this absence of an inner horizon - a
lived confrontation with Will or Spirit - renders AI’s “creativity” a far cry from the existen-
tial and metaphysical depth that underpins the art of human creators. There is no existen-
tial vantage that resonates with suffering, yearning, or transcendence. AI thus misses the
existential tension that Schopenhauer believed gives music its unique metaphysical grav-
ity. Philosophers of mind and AI ethics increasingly ask whether ’creative’ outputs lacking
an inner horizon can bear the same depth as human artworks. While neural networks and
generative models display extraordinary powers of pattern synthesis, they do not ’grapple’
with existential dilemmas in life, nor intentionally strive to reveal truths about Spirit or
Will. In the language of phenomenology, AI does not intend or disclose exist in a world: it
merely processes inputs and produces outputs without the lived consciousness that invests
art in metaphysical or moral signiﬁcance.
Referencing Hegel and Schopenhauer, then, is not a mere historical curiosity.
Their
visions emphasize that genuine creativity has direction or aim; it points toward rational
or metaphysical content while originating from subjective interiority, be that the rational
self-awareness of Spirit (Hegel) or an absorbing encounter with the Will (Schopenhauer).
Thus, both philosophies remind us that artistry involves not only a novel form but also
an intentional center - a drive or aspiration to convey meaning. By extension, if AI lacks
the interior vantage point from which to transcend, suffer, hope, or self-reﬂect, the cat-
egorization of AI-generated outputs as “art” in the richest sense remains philosophically
challenging. Machines can combine or generate patterns in ways that evoke wonder, yet
they do not aim beyond themselves. Consequently, those systems may produce strikingly
original works, but the depth dimension appears absent: No shared existential horizon or
spiritual impetus undergirds these works.
Ultimately, the pivotal question remains whether art must be bound to the lived inten-
tion of a subject or if purely formal ingenuity can sufﬁce. If we follow Hegel and Schopen-
hauer, the answer is likely that art without a subject striving toward meaning becomes a
mere spectacle of novelty, perhaps intriguing, but lacking the fullest existential or meta-
physical force. This challenge forces us to calibrate our understanding of AI-driven art: Is
it another means of exploring pattern and variation, or can it truly reﬂect the intangible
interior struggles and revelations that have historically deﬁned creative achievement? This
perspective invites us to keep asking whether AI, bereft of that lived, world-disclosing con-
sciousness, can rise to the same aesthetic and philosophical heights that human creativity
has historically pursued.
6.1.3.2
Emotional Resonance
In addition to intentionality and deeply linked to it, another crucial dimension of artis-
tic creativity is emotional resonance. Although intentionality addresses the ’aboutness’ or
directedness of creative acts, emotional resonance concerns the affective impact that such
acts have on both creators and audiences. It centers on how works of the arts evoke, em-
body, or transform emotional states and, by doing so, connect the private realm of feeling
to broader cultural and interpersonal contexts.


<!-- ===== page 189 ===== -->

168
artificial creativity
from collective fervor to personal emotion
Historically, the question of
how the arts can stir human passion has long intrigued both practitioners and theorists.
Throughout the Middle Ages, the roles of performer and composer were often blurred
within a liturgical framework that emphasized collective worship. Gregorian chant and
early polyphonic forms were sustained by religious fervor; communal ritual sufﬁced to
unite hearts without requiring an overt emphasis on individual emotional expression. Yet
with the secularization of music and the rise of distinct secular forms, a signiﬁcant differ-
entiation emerged between the composer, the performer, and the audience. The composer
began to develop works primarily with the pleasure of the listener in mind, turning mu-
sic into an instrument of emotions, capable of stirring the affetti - those subtle or intense
emotions lodged in the human soul. As a result, attention to emotional impact soared.
Music, no longer tied solely to sacred purposes, was aimed at arousing and captivate an
increasingly diverse, and sometimes more passive, audience. This shift magniﬁed the com-
poser’s responsibility to craft an explicit musical discourse capable of moving listeners to
tears, reverie or delight.
emotional resonance in the arts
In philosophical terms, the notion of emotional
resonance has roots in Aristotle’s Poetics, where he describes how tragedy elicits catharsis,
prompting pity and fear in the audience. Modern thinkers, such as Martha Nussbaum,
have built on this idea, arguing that the emotional interplay between artist, artifact, and au-
dience is not merely incidental, but integral to the ethical and cognitive signiﬁcance of art
[237]. Emotional resonance thereby fosters empathy, reﬂection, and sometimes profound
changes in one’s worldview. Psychological perspectives on creativity likewise highlight
the role of emotion in fueling and shaping the artistic process. The concept of ﬂow under-
scores how deep creative engagement can arise from an affective state in which challenges
meet skill levels, triggering heightened motivation and pleasure [68]. Meanwhile, theories
of emotional labor in performance arts point out that creators deliberately harness or modu-
late emotional states to achieve a desired impact: a singer imbuing a melody with genuine
heartbreak, a painter channeling anxiety or rapture onto the canvas. In these contexts,
emotional resonance becomes an explicit dimension of creativity and intrinsic motivation,
interwoven with personal authenticity and interpersonal communication.
enlightenment aesthetics and the language of sentiment
The Enlighten-
ment brought a decisive shift in how emotional content in the arts was conceptualized
and valorized, especially through ﬁgures like Jean-Baptiste Du Bos, who assigned music
a near-privileged capacity to move us. Du Bos argued that ’sounds are signs of passion’
and inherently derive their force from nature, enabling them to trigger powerful emo-
tional reactions. Unlike earlier eras where music might have been dismissed as a ’sensory
stimulus’, Du Bos insisted that music holds its own space: a separate domain of emotion,
independent of reason, yet not less ’true’ [87]. This laid the groundwork for what he called
an ’inarticulate language of humanity’, inaugurating a new aesthetic of sentiment.
The monumental project of the Encyclopédie [83], whose editors - Diderot, d’Alembert,
Grimm, Rousseau and others - devoted over 800 articles to music, was also inﬂuential.
Their Enlightenment vision posited that taste and sentiment, rather than purely rational
principles, guide artistic production. Music, thus, was seen as an art that freely conveys
emotion, shaping public conversation, and fueling social progress. Although some Enlight-
enment thinkers endeavored to articulate rules and systems, the emphasis on emotional
immediacy and personal taste effectively positioned music as a unique art form that tran-
scends mere intellectual analysis.
Among the Encyclopedists, Rousseau was the most


<!-- ===== page 190 ===== -->

6.1 understanding creativity in the age of ai
169
directly involved with musical subjects. While he did not support raw emotion over rea-
son, he championed a harmonious balance between the two, positing that melodies (not
chords) lie closer to nature. By underscoring individual expression - varying by era, lo-
cale, and personal temperament - Rousseau denied the universality of music in favor of
a language that directly addresses the heart. The revaluation of musical expression is
tied to the discovery of obscure emotions, intense uncontrollable passions, and indeﬁn-
able feelings that cannot be conveyed through words or concepts, subjective values that
are incommunicable except through music. Diderot revaluation of music and his call for
realism coincide with his afﬁrmation of a world where vital energy, the impetus, and the
drive of passions predominate. For Grimm as for Diderot, music is the unique language of
passions, representing a deviation of the mind close to madness, emotion at its peak. Only
at this moment does music become an irreplaceable and privileged language. During this
period, early sensualist perspectives began to develop, introducing the idea of taste as a
new principle of judgment, intended to replace traditional rules, which in turn gave rise
to a new science: the history of music.
romantic exaltation of emotional intensity
The Romantic era further mag-
niﬁed the centrality of emotion, casting the creative genius as an autonomous individual
who harnesses the deep, often tumultuous energies of the inner self. This was an age that
revered imagination, empathy with the natural world, and Sublime as channels for reveal-
ing the deepest truths of humanity. Artistic works thus came to be celebrated for their
originality and emotional intensity. Romantic music exempliﬁes these trends: composers
like Beethoven or Berlioz forged music laden with drama, personal struggle, and ecstatic
fervour, all of which intended to stir listeners in profound ways.
Music, in particular, became the point of convergence for all the arts due to its abstract
nature, unburdened by the material restrictions that weighed on other forms of artistic
expression. Unlike painting or sculpture, which relies on physical representation, or lit-
erature, which depends on linguistic structures, music appeared free from direct semantic
meaning and thus capable of reaching deeper, ineffable truths. Beethoven, himself a scholar
and a great devotee of philosophy, embraced the idea of art as a revelation of the Absolute, an
incarnation of the Inﬁnite. He recognized in music a unifying function, an eternal message
that could transcend rational discourse. By rejecting the aid of words and concepts, music,
through an act of pure intuition, directly accesses the heart of reality.
All Romantic deﬁnitions of music converge on these ideas: they share the same emphatic
tone, the same mystical enthusiasm, the same aversion to technical developments, and a
strong attraction to evocative, suggestive criticism, often entrusted to subjective feeling and
intuition. We can once again refer to Schopenhauer, who wrote some of the most beautiful
pages on music and for whom emotional intensity is inseparable from the metaphysical
role of music. For him, the composition’reveals the innermost essence of the world in a
language that his reason does not comprehend,’ the most intimate, secret, and truthful life
of the Will, expressing it more directly than any other art form and stripped of particular
causes or narrative contexts. Emotion here ceases to be an accessory; it becomes the dis-
closure of the Will itself. Music, in his view, is therefore ’the universality of the form itself,
freed from matter’ [291, Vol. I, Book 3.] communicating the abstract essence of emotional
life as such.
ai and emotional resonance
Collectively, these historical and philosophical per-
spectives underscore why emotional resonance matters so deeply in creative work: it
unites private affective states with shared cultural symbols, forging a bond of recogni-


<!-- ===== page 191 ===== -->

170
artificial creativity
tion that can foster empathy and moral insight. A photograph of suffering, a protest song,
or a heartfelt melody can all prompt an audience to confront social realities, engage in
communal reﬂection, or reexamine personal beliefs. Emotional resonance thus intersects
art, lived experience, and moral imagination; it is neither a momentary thrill nor a trivial
ﬂourish but a vital link between the personal and the collective.
Despite AI systems’ capacity to simulate emotional cues - through sentimental chord
progressions, “tragic” plot arcs, or color palettes that evoke sorrow - they do so without
experiencing any affective states of their own.
Critics question whether algorithms can
embed the kind of existential or empathetic depth that emerges when human artists invest
real emotional stakes into their craft. In line with Schopenhauer’s or Nietzsche’s views,
which tie authentic artistic expression to personal struggle, AI’s lack of intrinsic affective
life may limit its capacity for genuine emotional resonance.
Moreover, the transformative power of emotionally charged art often comes from an
artist’s subjective experience of sorrow, joy, or awe, transmuted into forms that resonate
across an audience. In contrast, machine learning models detect and reproduce expression
patterns, but do not live these emotions, nor do they risk personal vulnerability in the
act of creation. Constrained by their training distributions, they cannot transcend these
inputs in search of an unexplored emotional truth. Although AI-generated output might
evoke strong feelings in human observers, it remains debatable whether these reactions can
match the same existential urgency or moral poignancy sparked by an artist’s personal
trials and revelations.
Hence, even as AI can produce outward signs of pathos or wonder, it does so in a
fundamentally different way from human emotional artistry. Emotional resonance, in its
deeper sense, appears deeply entangled with lived experiences, affective vulnerabilities,
and courageous expressions that invite others into an empathic bond. These elements do
not translate neatly into code, and so remain, at least for now, uniquely tied to human
creative impulses.
In this manner, emotional resonance not only animates the personal dimension of cre-
ativity but also lays the groundwork for collective engagement: an empathic interplay
between artist and audience that current AI systems, devoid of subjective feelings, can
only superﬁcially mimic. The question of whether such mimicry might ever rise to the
level of genuine affective depth remains a central debate in discussions of AI and the arts.
Yet creativity is not merely a matter of individual intent or emotional depth; it also
unfolds within a cultural and historical matrix. The most signiﬁcant creative shifts engage
with, challenge, or reconﬁgure communal frameworks of meaning. The following section
explores how contextual understanding shapes transformational creativity and why AI,
despite its generative power, remains limited in this domain.
6.1.3.3
Cultural Embeddedness and the Nurturing of Creative Agency
The ﬁnal dimension essential to transformational creativity is contextual understanding. Even
when creative acts display clear intentionality and evoke profound emotional resonance,
they rarely catalyze radical change unless they engage the social, historical, and cultural
matrices from which they emerge.
In music in particular, such engagement has often
determined whether an innovative style, technique, or work genuinely reshapes collective
perception or merely lingers as a transient novelty. Contextual understanding, in this sense,
signiﬁes the capacity to situate creative work within a network of norms, traditions, and
shared meanings, thereby enabling innovations that not only resonate with but also have
the potential to transform those very structures.


<!-- ===== page 192 ===== -->

6.1 understanding creativity in the age of ai
171
the concept of contextual understanding in creativity
Contextual under-
standing entails more than mere awareness of facts; it involves situational cognition - the
capacity to interpret creative endeavors within the shifting interplay of social, cultural, and
historical dynamics.
By the early Middle Ages, ﬁgures like John Scotus Eriugena had already begun linking
creativity to a conceptual system much larger than the individual. Eriugena’s monumental
Periphyseon [97] seeks to articulate a Christian Neoplatonism in which the universe is pro-
foundly interconnected, suggesting that human creativity is not just a divine reﬂection but
an essential force to reveal deeper truths about existence. Moving forward to the Romantic
period, Johann Gottfried Herder popularized the idea that language and culture form the
crucible for both personal creativity and national identity, emphasizing how folklore and
the distinctness of each culture fuel diverse modes of artistic expression. In music speciﬁ-
cally, this recognition of cultural authenticity catalyzed wide-ranging national schools and
folk-inspired idioms.
Such perspectives parallel modern sociocultural theories of creativity, most notably those
of Jean Piaget, whose research shed light on how intellectual development coexists with
the evolution of creative thought [245]. According to Piaget, creativity is a dynamic quality
that emerges in different stages of cognitive development. He contends that assimilation
and accommodation, processes essential for cognitive development, allow people to reor-
ganize and adapt to their surroundings, giving rise to creativity. Lev Vygotsky provided
a crucial sociocultural perspective to this notion [1], contending that social interaction and
cultural participation, rather than isolation, are the means by which creativity ﬂourishes.
Vygotsky emphasized the value of the community and the application of cultural tools in
the development of individual creative potential by arguing that creativity is closely linked
to the social structures and cultural contexts that people traverse.
Clifford Geertz, an anthropologist, also emphasizes a ’web of signiﬁcance’ that grants
cultural expressions their meaning only insofar as they are embedded in shared symbolic
orders [120]. When creators deliberately position their work in dialogue or even in tension
with these orders, they cultivate the potential for transformation. This phenomenon is
evident in avant-garde art movements that subvert established canons, in major scientiﬁc
paradigm shifts as described by Thomas Kuhn [192], and in sociological perspectives em-
phasizing how musical styles evolve alongside cultural changes. In musical scholarship,
comparable recognition appeared when positivist musicology gained prominence in the
late 19th century, fueling research into how social, aesthetic, and political factors shape
compositional and performative practice. Musicologists like Combarieu asserted that the
organization that constitutes musical language is always subject to evolution and change
throughout history. These changes are not the product of individual whims, but occur
gradually, due to their connection with extra-musical factors. Innovations only hold when
they have been approved and sanctioned by the community. Thus, the intelligibility of
music is a historical factor rooted in the shared imaginative habits of the social group.
Syntactic organization is the necessary condition for meaning to emerge, and this mean-
ing does not arise from an abstract convention, but from a series of relationships with the
human world. The formal and technical characteristics of any musical language are thus
dependent on social life: innovations hold only when rooted in collective approval and
social impetus
The same holds for the emergence of new musical forms in diverse contexts. Ethno-
logical studies of the Positivist era, for example the discovery of new peoples, distant
civilizations, and growing attention to different cultures left a profound mark on the tra-
jectory of music from the second half of the 19th century onward. Based on the positivist


<!-- ===== page 193 ===== -->

172
artificial creativity
ideal, musicology ﬁrst emerged in the Germanic countries and quickly expanded through-
out Europe, especially in the Anglo-Saxon nations. The historical and social sciences, as
well as studies into musical aesthetics and the psychology of music creation and reception,
were all made possible in these cultural domains by the empiricist tradition. During the
same period, a new sociological perspective on the function of music began to take shape
and deepen. For example, Max Weber’s analysis of the rational and social foundations
of music [328] suggested that musical practices vary between societies and hold meaning
as an integral part of social and cultural life. In this view, any strict separation between
content and form, or between expression and technique, dissolves. The emphasis is placed
not only on what music represents for the individual as a personal, even spiritual, experi-
ence, but also on its collective role, through its connection to the social whole. Supiˇci´c took
this reﬂection even further by highlighting what he considered the central issue of music:
the concept of conditioning [114]. He deﬁned this as a free, dialectical interplay between
society and the musician’s personality, without denying the role of freedom and creative
originality. At the same time, he acknowledged the presence of external factors - social,
aesthetic - that can inﬂuence and shape the musician’s creativity.
why contextual understanding matters
Contextual understanding is vital be-
cause it ensures that creative acts are not merely novel, but also meaningful. A random
deviation from tradition might seem absurd if it does not address the shared lexicon of
values, historical memories, and aspirations of the community. In contrast, a truly dis-
ruptive yet contextually tuned innovation - be Stravinsky’s Rite of Spring, which upended
ballet conventions, or jazz, born from African-American cultural experiences - alters col-
lective perception precisely by engaging codes that shape audience expectations. Émile
Durkheim’s notion of ’collective conscience’ further emphasizes how a society is coheres
around shared beliefs and sentiments; creativity endowed with contextual insight can chal-
lenge or reafﬁrm these beliefs, thus reshaping communal norms [88].
In the Romantic era, musicians themselves increasingly saw their art as woven into
cultural and philosophical debates. They recognized that a piece of music does more than
’represent’ personal emotion; it can also address broader social questions, be it national
identity, social justice, or spiritual longing. Romantic thinkers and composers believed
that they were playing a leading historical role, forging an aesthetics that combined internal
authenticity with external resonance. Carl Jung’s notion of archetypes builds upon this
idea by suggesting that art taps universal symbols embedded in the collective unconscious
[172], thereby achieving cultural impact far beyond the individual psyche.
Postmodernism challenges modernism’s rigid classiﬁcations and advances an under-
standing of creativity that values contradiction, ambiguity, and the intricate interplay of
social and cultural forces. Jean-François Lyotard [210], for instance, argues that the reduc-
tion of knowledge to overarching metanarratives4 is inadequate for our complex, postmod-
ern world. He suggests that creativity must move beyond reductive, universal explanations
to embrace a richer tapestry of experiences and perspectives.
Postmodern critiques of grand narratives, such as those articulated in Lyotard’s The
Postmodern Condition, have profoundly shaped this shift. According to Lyotard, creativity
4 Lyotard critiques grand narratives - broad, overarching theories historically used to legitimize knowledge and
cultural norms - as offering universal explanations that often exclude or marginalize differing perspectives.
He identiﬁes metanarratives as claims to absolute truth that assert a false continuity in human history or the
history of ideas. Postmodernism, he argues, rejects these in favor of "petits récits," or small, localized narratives
that acknowledge the complexities and diversities of modern societies. These smaller narratives offer a more
modest, fragmented, and context-speciﬁc view, better suited to the postmodern condition, moving away from
the supposed universal truths of modernist thought.


<!-- ===== page 194 ===== -->

6.1 understanding creativity in the age of ai
173
should reﬂect a plural, context-sensitive understanding of experience rather than adhere
to totalizing interpretations that obscure complexity. In music, this sensibility manifests in
the proliferation of styles, crossover genres, and subcultural expressions, each new form
engaging in dialogue with prior norms and communal inﬂuences. This transformation
encourages a reexamination of creativity as a process deeply embedded in sociocultural
contexts and shaped by the diverse experiences of individuals. It also invites a broader
critique of modernist conceptions of originality and authorship.
Martin Buber, in [41], emphasizes the role of genuine dialogue and relationships in
the creative act.
He argues that creativity arises within authentic encounters between
individuals, revealing it as a fundamentally relational process that transcends isolated
self-expression. Similarly, Hannah Arendt [12] explores creativity through the concept of
natality - the capacity for new beginnings inherent in human birth. She contends that
creative action is a primary mode through which individuals express their uniqueness
and inaugurate new realities, thereby contributing to the plurality and diversity of the
human world. For Arendt, creativity is inseparable from the human ability to initiate anew,
reinforcing the postmodern emphasis on fragmented, situated, and localized narratives.
scenius: the communal intelligence of innovation
An especially compelling
concept that underscores the communal dimension of creativity is scenius, originally pop-
ularized by musician and producer Brian Eno. In contrast to the Romantic notion of a soli-
tary “genius,” scenius emphasizes the collective intelligence and shared ethos of a cultural
scene or community. Eno explains that scenius “stands for the intelligence and intuition
of a whole cultural scene. It is the communal form of the concept of the genius.”5 From
this point of view, groundbreaking innovations seldom emerge from isolated individuals
alone; rather, they arise through a synergy of inﬂuences, relationships, dialogues, and
mutual inspirations that push the entire group - or scene - toward new creative horizons.
Scenius thus reinforces the broader sociocultural perspective, suggesting that an individ-
ual’s capacity for transformational creativity is profoundly shaped and ampliﬁed by the
surrounding network of thinkers, artists, and researchers. This view contrasts sharply with
heroic narratives that attribute paradigm shifts solely to isolated genius. By emphasizing
the ’intelligence’ of a dynamic collective, scenius reframes creation as an emergent prop-
erty of social ecosystems. As Vygotsky and others have argued, creativity thrives through
shared tools, dialogue, and cultural participation; Eno’s scenius model similarly illustrates
how even the most transient interactions - local scenes, ephemeral gatherings, artistic sub-
cultures - can incubate epochal developments in music, art, and technology. In this sense,
scenius reveals that contextual understanding is not merely an external condition but an
active, evolving habitat for collective innovation.
the limits of ai’s contextual engagement
Despite contemporary AI systems’
ability to ingest vast corpora and detect subtle statistical relationships, they generally lack
an internalized sense of belonging or participation within a living tradition.
They do
not experience the communal memory that invests musical symbols or formal structures
with collective signiﬁcance, nor do they grasp the historical impetus behind them. Their
“knowledge” remains an extensive pattern-based reﬂection of training data rather than a
lived interpretation of communal life.
Consequently, AI might reproduce historical styles or recombine cultural tropes without
comprehending the social discourse in which those tropes function. Rarely do it initiates
the sorts of pointed critiques or bold reimaginings of cultural frameworks that underlie
5 Brian Eno, A Year with Swollen Appendices: Brian Eno’s Diary (Faber & Faber, 1996).


<!-- ===== page 195 ===== -->

174
artificial creativity
transformational creativity. For instance, a generative model could craft compositions remi-
niscent of Stravinsky’s Rite of Spring, but it lacks the historical consciousness that propelled
early Cubists to break from representational norms in the early 20th century. Similarly, AI-
driven jazz improvisations may mimic the stylistic nuances of great musicians, yet they
typically fail to engage with the socio-political struggles that gave rise to jazz as a form of
cultural expression and resistance.
These limitations become especially evident where creative breakthroughs depend on
radical confrontations with musical tradition - for instance, the emergence of punk rock as
a direct challenge to the perceived excesses of mainstream rock and cultural norms in the
1970s. Similarly, hip-hop evolved within urban communities as a form of social commen-
tary and identity assertion, reshaping music through its distinctive rhythms and lyrical
innovation. Without a grounded sense of historical struggle or cultural identity, AI’s capac-
ity to transform musical ﬁelds remains conﬁned to the patterns it has been programmed
to reproduce. Though it can imitate contextual cues, it does not inhabit the communal
memory or cultural commitments that make possible a paradigmatic reimagining of those
very cues.
Moreover, transformational creativity in music often involves not only innovation within
a genre but also the synthesis of disparate musical traditions to address contemporary
issues or express new ideologies. For example, the fusion of rock and electronic music in
the late 20th century, as seen in genres like industrial music, was driven by artists’ intent
to explore new sounds and comment on technological advancements.
AI may replicate
such fusions by analyzing and combining existing patterns, but lacks the intentional drive
to use these combinations as tools for social commentary or philosophical exploration.
In this light, contextual understanding emerges as the culmination piece of a tripartite
and interrelated framework, alongside intentionality and emotional resonance, for genuine
transformational creativity. Creativity cannot be detached from the broader symbolic and
social contexts in which it unfolds. By expending new forms of expression from existing
norms or by dismantling those norms from within, humans orchestrate fundamental shifts
in cultural or intellectual paradigms.
Machines, for all their computational prowess, remain at a distance from these embed-
ded processes. While AI may excel at pattern synthesis or style emulation, it typically can-
not spark paradigmatic shifts arising from deeper socio-historical confrontation. Lacking
situational cognition, lived engagement, and the communal habitus AI ﬁnds itself limited
to reﬂecting, rather than reconstituting, cultural frameworks. Contextual understanding
then marks a boundary - or at least a formidable threshold - that stands between so-
phisticated algorithmic generation and the kind of epochal innovation that recasts what a
community deems meaningful.
Reﬂection on creativity has consistently revealed a deep tension between explaining
how new ideas arise and preserving the intuition that these ideas embody something ir-
reducibly human. Efforts to teach or program creativity have yielded valuable insights,
yet they have not entirely demystiﬁed the potent blend of intentionality, emotional reso-
nance, and cultural embeddedness that underwrites truly transformative work. Novelty
can be achieved through recombination and exploration, but altering the very conditions
of a conceptual space appears tied to motivations and existential concerns that are difﬁcult
to replicate in computational form.
The historical debate over whether creativity can be learned has long oscillated between
two competing visions: one that conceives it as an ineffable gift, tied to divine inspiration,
genius, or the spontaneous play of imagination, and another that grounds it in the mastery


<!-- ===== page 196 ===== -->

6.2 the impact on the creative process
175
of techniques, heuristics, and adaptive learning processes. Contemporary perspectives,
particularly those informed by Boden’s model, challenge this rigid dichotomy between
the learned and the innate, demonstrating that combinatorial and exploratory creativity
can indeed be cultivated. Yet the crucial fault line emerges with transformational creativity,
which requires not only technical ﬂuency but also the capacity to transcend inherited
structures, revise conceptual paradigms, and engage in genuinely world-making acts.
It is at this threshold that AI, despite its remarkable generative capabilities, remains fun-
damentally constrained. Although machine learning models can simulate stylistic ﬂuency
and even generate strikingly original outputs, they lack the subjective intentionality that
drives humans to question, critique, and reinterpret the cultural frameworks that shape cre-
ative production. They can traverse vast conceptual spaces, but they do not fundamentally
reimagine the coordinates of these spaces in response to personal, social, or philosophical
imperatives. The core distinction is not simply one of capability but of creative stance: the
lived, embodied relationship between creator and creation, between the act of making and
the meaning it carries.
This conclusion sets the stage for a closer examination of how AI’s integration into cre-
ative processes reshapes both artistic practice and our broader philosophical understand-
ing of creativity. If transformational creativity remains distinctively human and if AI cannot
fully replicate the depth of human-driven creative rupture, where and how does it inter-
vene in the creative process? What aspects of creativity does it enhance and where does
it risk eroding the core elements of transformational creativity? The following section sys-
tematically examines these questions, mapping the role of AI in the stages of creative work,
with a particular focus on electronic music composition. By analyzing its impact through
the lens of established creativity models - such as those of Wallas and Amabile - it becomes
possible to assess where AI can enhance, complement or challenge human creative agency.
In doing so, we arrive at a more precise understanding of how AI intersects with, and at
times redeﬁnes, the very dynamics of artistic and intellectual innovation.
6.2
the impact on the creative process
The integration of AI into the creative process raises profound questions about the nature
and purpose of creativity. Why do we create? Is it for self-expression, connection with
others, the pursuit of aesthetic ideals, the desire for recognition, or the need for cathar-
sis? These motivations, deeply human in their origins, are intricately tied to the triad of
intentionality, emotional resonance, and contextual embeddedness, qualities that remain
uniquely human and resistant to computational replication.
In this section, we analyze how AI tools reshape the creative process, focusing speciﬁ-
cally on their role in music composition. Building on classical frameworks, such as Wallas’
four-stage creative cognition model [321] and Amabile’s componential model [9], our ob-
jective is to pinpoint where AI can enhance human creative capacities and where it might
risk stiﬂing imaginative depth, skill development, or authentic expression. This analy-
sis also addresses how AI challenges traditional notions of authorship, intentionality, and
authenticity, questioning the very essence of what it means to create.
To guide this exploration, we begin by revisiting the multiple roles creativity fulﬁlls,
emphasizing how they are rooted in human-speciﬁc traits. Next, we examine the functions
AI performs in the creative process, particularly within electronic music, identifying its
strengths and limitations.
Finally, leveraging the adapted version of Amabile’s model
we presented in 2.2.3, we highlight the critical nodes in the creative process where AI
and human contributions intersect. These nodes are both opportunities for collaboration


<!-- ===== page 197 ===== -->

176
artificial creativity
and points of vulnerability - sensitive areas where over-reliance on AI could threaten the
essential roles of creativity. By mapping these intersections, we aim to propose a balanced
framework that safeguards the richness of human creativity while leveraging AI’s potential
as a tool for expansion rather than substitution.
Before dissecting AI’s precise contributions to creative workﬂows, we must ﬁrst step
back and examine why we create in the ﬁrst place. Creativity is not merely an isolated act
of making - it is deeply intertwined with human purpose, emotion, and cultural context.
From self-expression to social commentary, from aesthetic innovation to existential deﬁ-
ance, creative acts fulﬁll a range of roles that AI-driven systems, by their very nature, may
struggle to inhabit. To understand the friction between human creativity and computa-
tional generation, we ﬁrst outline the historical and philosophical functions that creative
endeavours have played across cultures and artistic domains.
6.2.1
Philosophical and Societal Roles of Creativity
In the preceding sections, we observed how contemporary AI systems often struggle to
achieve transformational creativity, a pursuit intimately tied to human-speciﬁc capacities
such as intentionality, emotional resonance, and contextual embeddedness. Yet before scru-
tinizing how AI challenges or complements these dimensions, it is essential to consider the
broader roles creativity has historically played in human life. Philosophers, psychologists,
anthropologists, and artists alike have offered nuanced accounts of why we create and
why such creative acts resonate so deeply with individuals and societies. This subsection
consolidates these viewpoints into overlapping yet distinct categories, each underscoring a
core function that creative endeavours have fulﬁlled across cultural and historical contexts.
By examining these roles, we better delineate the conceptual friction between mechanized
outputs and the quintessentially human impulses that have long animated creative work.
6.2.1.1
Expressions of Self and Society
expression of emotion and identity
As discussed in Section 6.1.3, creativity fre-
quently emerges as a powerful channel for expressing personal emotions, cultural narra-
tives, and nuances of identity that evade straightforward articulation. In electronic mu-
sic, for instance, artists like Aphex Twin have harnessed unique sonic palettes to mirror
inner states - from claustrophobic beats evoking anxiety to ethereal soundscapes suggest-
ing transcendence. Such works extend beyond entertainment, translating interior worlds
into a communal, auditory language. Music-making becomes an interface where personal
struggle or elation is transformed into resonant motifs, loops, or timbral shifts, allowing
audiences to empathize or reinterpret the artist’s emotions.
In this spirit of personal and existential engagement, Jean-Paul Sartre posits that hu-
mans are ’condemned to be free’, implying that every choice, including artistic creation,
constitutes an act of self-deﬁnition [279]. The composition of a musical work or the forging
of a distinct sonic identity bears witness to the individual’s anguish of choice, the weight
of responsibility, and the assertion of personal vision. Even if a meticulously crafted piece
cannot resolve philosophical paradoxes, it nevertheless embodies the freedom and account-
ability inherent in shaping one’s world - a testament to the artist’s lived dilemmas and
authentic emotional confrontation.
storytelling and narrative creation
A closely related function of creative ex-
pression lies in the crafting of narratives, myths, or sonic journeys that bind communities


<!-- ===== page 198 ===== -->

6.2 the impact on the creative process
177
together and shape collective identity. Even in ostensibly instrumental electronic music,
producers often embed narrative arcs - through progression, layering, and dynamic builds
- that articulate broader thematic concerns. Consider, for instance, the conceptual albums
of artists such as Burial, who fuses ambient cityscapes with fragmented vocals to evoke
urban solitude and cultural ﬂux. These narratives do more than entertain; they invite lis-
teners to situate themselves within shifting cultural and emotional contexts. Ricoeur posits
that narrative conﬁguration “offers an imaginative variation of our lived temporality” [265,
p. 66], suggesting that musical storytelling translates human experience into a symbolic
mode. Such sonic narratives forge communal memory, inviting reﬂection on who we are,
where we come from, and who we might yet become.
6.2.1.2
Innovation, Preservation, and Boundaries
cultural preservation and evolution
Creativity often acts as a linchpin in the
preservation and reimagining of cultural traditions. Far from being static, cultures remain
alive by adopting innovative approaches to established forms. In ethnic electronica music,
the integration of folk motifs - say, sampling traditional vocals or percussive patterns -
can revitalize ancestral sounds for contemporary audiences, ensuring continuity without
stasis. Anthropologists like Geertz describe cultural symbols as ’webs of signiﬁcance’ that
need perpetual reinterpretation across generations [120]. Applied to music, this means
updating classical or folkloric idioms with modern electronic textures. Such hybridization
keeps traditions vibrant and relevant, underscoring the delicate interplay between heritage
and innovation.
aesthetic innovation and expanding boundaries
At its most daring, creativ-
ity deﬁes norms and recasts aesthetic or conceptual limits: Stockhausen or Eliane Radigue
challenged the prevailing conceptions of harmony and timbre, shaping entirely novel
sound worlds, for instance.
Through new compositional techniques, such as granular
synthesis, live coding performances, or algorithmic generative music, producers expand
what society considers musically feasible. This aesthetic innovation is, in many respects,
an epistemic probe: how far can existing forms be stretched, and what once-unthinkable
styles or emotional responses lie on the horizon?
imagination and exploration
Creativity also thrives in speculative terrains where
artists imagine ’what if’ scenarios that transcend immediate realities. As Kant argues in his
Critique of Judgment, the experience of beauty arises from the free play between imagination
and understanding [173, §49], where imagination generates possibilities beyond empirical
constraints, and understanding seeks coherence without imposing determinate concepts.
This dynamic enables artists to explore boundless creative possibilities, liberating artis-
tic expression from rigid formal structures. Through immersive audiovisual experiences,
such as large-scale multimedia events, producers and audiences engage in an open-ended
dialogue on the role of technology in shaping consciousness, reﬂecting the capacity of
creativity to expand conceptual frontiers.
6.2.1.3
Social Commentary, Collaboration, and Agency
social commentary and change
Another vital role of creativity is its capacity for
critique and reform. Musical movements from Detroit techno (born against the backdrop
of economic decline) to Berlin’s post-wall experimental scenes exemplify how electronic
sounds can encode political and social discourses. For Herbert Marcuse, art is the only


<!-- ===== page 199 ===== -->

178
artificial creativity
form of expression that can take up where religion and philosophy fail [216]. This subver-
sive function stems from art’s power to present alternative visions of society, challenging
established structures not through direct argumentation but through aesthetic estrange-
ment. Once sufﬁciently resonant, such artistic interventions may agitate public conscience,
galvanizing ethical or legislative changes. Creativity thus functions as an agent of cultural
reﬂection: amplifying marginalized voices and provoking a reevaluation of the status quo.
Albert Camus, by contrast, emphasizes the tension between humanity’s longing for
meaning and the indifference of the universe [46]. Within this absurd landscape, creativity
emerges as an act of rebellion. A techno composer or performance artist, aware of the
universe’s silence, nevertheless persists in forging sonic works that defy nihilism, assert-
ing an artistic claim to human dignity and endurance. Emotional resonance, in this sense,
becomes a ﬂeeting source of hope and solidarity amid collective alienation, reminding us
that creative expression can confront the absurd by giving form to existential yearnings
that would otherwise remain unvoiced.
collaboration and community building
Creativity likewise fosters collabora-
tion and communal identity.
As Buber notes, true creativity “arises out of dialogue,”
where participants expand one another’s imaginative terrain [41, p. 28]. This communal
ethos resonates with Brian Eno’s notion of scenius [95, p. 147] precedently presented, in
which cultural breakthroughs emerge from the shared intelligence and spirit of a scene
rather than isolated genius. Festivals, underground clubs, or online platforms can become
breeding grounds for novel subgenres, each iteration shaped by collective input. Through
creative exchange, communities not only codify their cultural identity but also foster soli-
darity and mutual inspiration.
challenging perceptions and provoking thought
Beyond overt political in-
terventions, creativity often aims to subvert complacency and provoke new modes of think-
ing. Experimental events, such as ambient showcases in unconventional settings (churches,
caves, or industrial sites), challenge accepted norms about where and how music should
be experienced. Analogously, site-speciﬁc electronic performances or conceptual sonic in-
stallations highlight overlooked social or spatial dynamics. By exposing such disjunctions,
the creators spark cognitive and sensory re-evaluation, prompting audiences to see the
world through a newly awakened lens.
6.2.1.4
Inner Growth, Healing, and Transcendence
personal and collective healing
Creativity has long been recognized for its
therapeutic potential at both the individual and the communal levels.
Expressive arts
therapies integrate musical creation to facilitate emotional catharsis [213]. Dewey suggests
that aesthetic experiences “intensify and purify” emotional states, establishing a “rhythmic
organization of tensions and relaxations” [81, p. 44]. For entire communities, memorial
concerts or beneﬁt compilations can channel collective grief into compassionate action,
weaving music into a matrix of empathy and resilience.
exploration of the subconscious
Another component of creative work delves
into unconscious drives, dreams, and repressed desires. Jung’s archetypal theory posits
that creativity draws upon universal patterns lodged in the collective unconscious [172].
Freud’s notion of sublimation links creative expression to the transformation of base hu-


<!-- ===== page 200 ===== -->

6.2 the impact on the creative process
179
man desires into socially acceptable and culturally signiﬁcant outputs [113], providing
insight into the unconscious motivations behind creativity.
self-discovery and growth
Creativity can also function as a crucible for self-
discovery and existential growth. As Kierkegaard underscores, people must ’choose them-
selves’ through passionate commitments, and creative pursuits offer a distinct arena for
self-choosing [179, p. 125]. The creative process thus revises not only external output
but also the internal landscape of the creator. Humanistic psychologists have also high-
lighted the importance of creativity in attaining personal development and have argued
that fostering creative surroundings is a means of reaching one’s greatest potential. Abra-
ham Maslow placed creativity at the peak of his hierarchy of needs [218], suggesting that
self-actualization6 involves expressing one’s creativity, pushing for innovation, and reaching
new heights of achievement. According to Maslow, creativity is not just a personal pursuit
but also a prerequisite for psychological well-being and contentment. Carl Rogers even
stressed the therapeutic qualities of creativity, considering it as vital to healing [272].
connection with the sacred or transcendent
Finally, creativity frequently
moves beyond the human sphere, tapping into the sacred or sublime. Especially electronic
music can evoke ritualistic transcendence, particularly in extended live sets that steer au-
diences into collective trance states. Otto emphasizes the mysterium tremendum et fascinans
as a response to the sacred - a sensation of awe that can envelop listeners as pulsating
beats and textured harmonies dissolve ordinary frames of reference [240, p. 12]. Even in
secular contexts, many electronic producers describe ’losing themselves’ in creative ﬂow,
mirroring Schopenhauer’s notion that aesthetic absorption momentarily liberates us from
quotidian strivings [291]. These transcendent moments recall the resonance of Hegel’s
“Idea,” bridging ﬁnite minds and a cosmic sense of unity.
6.2.1.5
Existentialism as a Primal Impetus
art as metaphysical defiance
Beyond emotional depth or communal signiﬁcance,
creativity also stands as a formidable existential statement. Tillich provides a theological-
existential view, proposing that creativity emerges when humans confront existential anxi-
ety. By forging a work of art, the creator asserts being against non-being, ﬁnding renewed
meaning in the face of ﬁnitude [312]. The emotional courage required to embark on and
complete an artwork exempliﬁes human participation in the ongoing act of existence. Cre-
ativity, then, is not a trivial pastime but an ontological stance: to create is to stand amid
uncertainty and declare the worthwhileness of expression.
Hegel offers a dialectical framework linking creative work to the self-unfolding of the Abso-
lute Spirit [144]. His triad of symbolic, classical, and romantic forms culminates in music,
where intangible sound waves manifest profound subjective interiorities. Schopenhauer
pushes this further, elevating music to the apex of all arts, calling it the immediate "copy
of the Will," that primordial force underlying appearances [291]. By immersing themselves
in acts of musical creation, artists transcend quotidian toil and partake in a deeper meta-
physical current of reality. In the language of techno or ambient subcultures, the dance
6 A psychological theory known as Maslow’s hierarchy of needs proposes a ﬁve-tier model of human needs.
From the bottom upwards, the needs are: physiological, safety, love and belongingness, esteem, and self-
actualization. The highest level pertains to realizing one’s full potential, seeking personal growth, and achiev-
ing peak experiences. Maslow deﬁned this as the drive to reach one’s full potential and become the best
version of oneself.


<!-- ===== page 201 ===== -->

180
artificial creativity
ﬂoor can become a crucible where participants escape mundane constraints, tapping into
a layered unity of sound, body, and cosmic reverberation.
Nietzsche bridges Romanticism and existentialism, extending these ideas with his claim
that "art is not merely an imitation of the reality of nature, but rather a metaphysical supplement
to the reality of nature"[233, Section 5.]. This assertion reinforces the idea that art is not
just representational, it is a force that allows us to overcome the limits of existence. His close
but fraught relationship with Wagner reﬂects this philosophy, particularly in Wagner’s
conception of music as a totalizing expressive medium (Gesamtkunstwerk): music becomes the
art of the unconscious and the inexpressible.
the primal nature of musical thought
Music’s unique status in this existential
project stems from its asemantic nature, free from the material constraints of other arts.
Diderot, in his article Beau (Beauty) for the Encyclopédie[83], develops a theory of beauty
as perception of relationships, a framework that is particularly relevant to music. Unlike
visual or literary arts, whose symbolic structures demand interpretation, the relational
structures of music, melodic motion, harmonic tension, and rhythmic ﬂow are felt rather
than decoded. According to Diderot, these relationships appeal directly to the imagination,
reaching listeners at a pre-conceptual, almost instinctive level. This immediacy, he argues,
makes music the most primal and original of the arts, resonating with the deepest aspects of
human experience.
This idea echoes in the philosophical split between formalism and expressivism in music aes-
thetics. Formalists emphasize the abstract structures of music and its ability to reproduce
pure forms, while expressivists highlight its direct channeling of human emotion and uncon-
scious drives. Combarieu, for instance, underscores music’s autonomy as an intellectual act
- an art of thinking with sounds rather than with words. Music, in this view, does not simply
express pre-existing concepts or emotions; rather, it reveals reality in ways inaccessible to
ordinary thought.
Thus, existential creativity is not only about emotional unveiling or communal dialogue,
but also about staking an ontological claim:I create, therefore I stand against the void. Whether
through philosophical discourse or through the raw immediacy of music, this existential
impulse drives artistic creation as an act of deﬁance, transcendence, and revelation. More-
over, in its autonomy, music does not literally express anything, yet it has a regulatory power
over our emotions rather than a purely expressive one. It captures the form of emotions
rather than their content, functioning as a distinct intellectual operation. This "elsewhere
thought" or musical idea is nothing other than our being expressing itself directly through
musical form as primus, reﬂecting only the quantitative variations of emotion and the inner
dynamism of our psychic life.
6.2.1.6
Relevance for AI-Driven Creativity
This broader philosophical and societal context underscores why integrating AI into cre-
ative work - especially music - ignites such fervent debate. When AI systems produce
or co-produce sound, they may satisfy certain roles of creativity - such as broadening
sonic palettes or channeling stylistic variety - but appear less equipped for the deeper
existential or metaphysical resonances.
Hegel’s emphasis on emotional interiority and
Schopenhauer’s exaltation of musical immersion reveal the difﬁculty of attributing such
transcendent sincerity to non-sentient algorithms. Similarly, Tillich’s notion that creating is
“an act of being against non-being” [312] highlights a dimension of human creativity that
transcends formal novelty or pattern reassembly: If, by its very deﬁnition, AI lies outside


<!-- ===== page 202 ===== -->

6.2 the impact on the creative process
181
the sphere of being, how could it possibly rise against the void from which true creation
recoils? Can there be an “act of being” divorced from the existential trial that infuses cre-
ation with its ontological gravity? And if the creative act, at its heart, is an afﬁrmation of
existence, can something devoid of its own ontic ground ever truly create?
While AI might (partially) fulﬁll creativity’s roles of improvement, expression, or transfor-
mation of expertise, it may remain fundamentally limited in enacting the existential leaps
or spiritual confrontations that characterize the most radical expressions of art. In a post-
human or hybrid context, we might speculate about ways in which artists imbue AI-driven
processes with their own existential stances, bridging the gap between computational ca-
pacity and human depth. Yet the debate turns on whether the intangible aspects - intention-
ality, emotional resonance, contextual immersion, and existential deﬁance - can be mechanized,
or if they remain the unique province of human agency.
As we have seen, creativity operates at the intersection of selfhood, cultural memory,
and aesthetic exploration. It functions as both an act of personal meaning-making and
a force that shapes collective experience. With these foundational insights in mind, we
now turn to the practical question: How does AI ﬁt into this landscape? By examining
AI’s role in each stage of the creative process - from preparation to veriﬁcation - we can
assess where it complements human artistic agency and where it introduces fundamental
challenges to authorship, originality and emotional depth.
As we proceed to examine AI’s concrete impact on musical composition, these broader
frameworks underscore the high stakes: creativity is not merely a mechanical function,
but an existential gesture, a cultural labour, and sometimes a metaphysical bridge. Un-
derstanding its full scope clariﬁes both the achievements and the inherent limitations of
artiﬁcial creativity, compelling us to question what remains uniquely human in the most
transformative, emotionally charged, and contextually rooted acts of creation.
6.2.2
Mapping AI and Human Roles
6.2.2.1
Preparation, Incubation, Illumination
Integrating AI into the act of musical composition reshapes how creators engage each
phase of the creative process, traditionally encapsulated by Wallas’ fourfold scheme [321]
of preparation, incubation, illumination, and veriﬁcation (see Section 2.2). At ﬁrst glance,
computational systems appear to streamline or accelerate the very tasks that electronic
music composers have long pursued through more laborious introspection or manual ex-
perimentation - ranging from assembling a sound palette to sculpting timbres and rhyth-
mic patterns. Yet a closer look reveals that these same systems introduce dilemmas that
strike at the heart of creative work: how much to automate, who retains ﬁnal authorship,
and whether the composer’s guiding intention is upheld or dissolved amid a torrent of
algorithmic suggestions.
augmented preparation
In the preparatory stage, composers gather sonic resources,
conceptualize thematic directions, and immerse themselves in stylistic idioms. Tradition-
ally, this exploration involves scouring an archive of references, be they physical scores,
ﬁeld recordings, or meticulously archived sample libraries, each representing a potential
spark for new ideas. Now, AI-powered platforms can comb vast databases in a fraction
of the time, surfacing hidden chord progressions, underexplored subgenres, or melodic
contours that might enliven a nascent project. Musician might harness such analyses to


<!-- ===== page 203 ===== -->

182
artificial creativity
combine rarely fused textures, perhaps layering ambient textures with dissonant industrial
hits in the style of early 1990s techno.
Although the beneﬁts here are obvious, reliance on algorithmic ﬁlters and rankings can
subtly conﬁne the imagination of a composer. By permitting AI-derived insights to shape
one’s initial palette, the breadth of stylistic inﬂuences can paradoxically narrow. Origi-
nality may wane if the composer defers too easily to the sense of ’relevance’ of the sys-
tem, even when grounded merely in historical data rather than personal vision. Whether
the composer realizes it or not, delegating too much preliminary selection may suppress
friction and open-ended curiosity that spark unorthodox directions - directions that, in
electronic music, often lead to the birth of entire subgenres.
ai-assisted incubation
Incubation, often described as a semi-conscious liminal phase
between collecting preliminary materials and arriving at an inspired solution, occupies a
special place in creativity studies. In some of the most celebrated accounts, a seemingly
trivial activity or moment of rest precedes the sudden crystallization of an idea. AI can, in
principle, mimic combinatorial fertility by iterating through countless permutations of mo-
tifs, chord progressions, or rhythmic variants while the composer is otherwise occupied.
Algorithms might spit out thousands of micro patterns ripe for consideration.
However, these brute-force permutations lack an existential stake. They do not sense
the emotional tension or latent aesthetic dissonance that usually heralds a composer’s
breakthrough. While human incubation might be catalyzed by personal history or cultural
critique, AI-based recombination tends to yield novelty stripped of subjective depth. Hence,
paradoxically, systematically outsourcing a stage of creation to algorithms might subvert
the immersive reﬂection that has historically nurtured imaginative leaps.
interactive illumination
When long-simmering concepts coalesce into a eureka
moment, composers frequently recount an intense wave of clarity - an instant where previ-
ously discordant elements unify. Modern AI systems can actively induce such revelations
by suggesting real-time variations. AI might provide melodic lines or timbral shifts that
blend with half-formed sketches, thus accelerating the emergent sense of ’aha’.
Yet this dynamic may also recast the composer’s subjective sense of “I found it!” into
something more mediated. Did the composer truly discover the new motif or did the algo-
rithmic intelligence of the software guide the process? For some creators, this interaction
proves liberating, prompting them to explore beyond personal constraints. For others, it
risks obscuring the line between a personal inner leap and a prompt curated by machine
learning models. The transformative spark might feel less like an unmediated ﬂash of
personal insight and more like selecting from an online catalog of algorithmic templates.
Even if human judgment remains decisive, the question of authorship looms: who or what
truly shaped the moment of illumination?
6.2.2.2
The particular case of Veriﬁcation
Veriﬁcation stands as the ﬁnal stage in Wallas’ fourfold model, where the composer reﬁnes,
tests, and polishes a piece of music [321]. AI-driven feedback loops can expedite this pro-
cess by evaluating psychoacoustic balance, forecasting audience preferences, or ﬂagging
anomalies in structure. In an electronic music context, these tools can swiftly analyze dy-
namic range compression, spectral balance, or micro-tuning irregularities, tasks that once
required extensive ear training or multiple listening sessions. However, a deeper reﬂection
on these computational audits reveals an essential question: What standards of ’correct-


<!-- ===== page 204 ===== -->

6.2 the impact on the creative process
183
ness’ or ’beauty’ do these algorithms enforce, and are these standards aligned with the
composer’s deeper goals?
ai’s role in evaluating creativity and aesthetic value
Determining what
counts as “acceptable” or “aesthetically compelling” in music is, by nature, deeply sub-
jective. When an AI system is tasked with acting as an arbiter of quality, it must depend
on predeﬁned criteria, loss functions, optimization metrics, or style-speciﬁc training data
- yet creativity itself resists such rigid quantiﬁcation. Longstanding debates in creativity
research, from Guilford’s distinction between convergent and divergent thinking [131] to Tor-
rance’s well-known creativity assessments [84, 251], underscore the persistent challenge of
evaluating originality.
In electronic music, certain dissonant passages or unconventional rhythmic patterns -
once perceived as anomalies - have historically deﬁned entire genres, much like the ﬁrst
acid house tracks in Chicago. AI models, trained on historical datasets, tend to reinforce
conventional stylistic patterns rather than disrupt them. This reﬂects a broader issue in
computational creativity, as articulated in Simon Colton’s Creative Tripod Model [58], which
identiﬁes three core components of creativity: skill, appreciation, and imagination. While
AI demonstrates high skill in generating musically coherent structures, its appreciation re-
mains highly superﬁcial, constrained by pattern recognition rather than reﬂective judg-
ment. Most critically, its imagination is restricted to past data, unable to introduce concep-
tual ruptures or risk-taking essential for genuine artistic innovation.
ai verification and the risk of creative homogenization
Because intangi-
ble aspects of creative worth - cultural context, idiosyncratic nuance, existential subtext -
are difﬁcult to codify, AI-driven veriﬁcation might overshadow the composer’s subjective
convictions. If a contrarian element - a harshly detuned synth run or an extended break-
down with minimal percussion - scores poorly on a predictive metric, a composer might
(perhaps subconsciously) conform to safer, more crowd-pleasing solutions. Over time, this
can erode the impetus to defy norms, which is especially critical for electronic music pi-
oneers who historically thrived on subversion and conceptual mischief. As Sennett notes,
breakthroughs often arise from a laborious trial-and-error process that demands trust in
one’s personal ethos [295].
AI excels at convergent problem-solving, optimizing within given parameters, but lacks
the ability to engage in true divergent thinking - the ability to break rules, embrace uncer-
tainty, and subvert aesthetic conventions [131, 189]. While machine-learning models can
recombine elements in surprising ways, they do not engage in meaningful risk-taking - a
deﬁning trait of human artistic evolution.
institutionalization of ai as gatekeepers
Even more concerning, AI is increas-
ingly positioned as a structural gatekeeper in the music industry. Traditionally, gatekeeping
refers to the process by which institutions, critics, or curators control access to cultural
production, determining which works gain visibility and recognition. Historically, these
gatekeepers (whether record labels, festival curators, radio programmers, etc.) operated
through a mix of aesthetic judgment, market consideration, and personal taste. However,
the rise of algorithmic mediation is sliding this role toward computational systems, which
increasingly inﬂuence artistic validation, curation, and dissemination. Already, streaming
platforms employ AI to predict listener preferences and rank content, subtly shaping the
types of music that gain visibility. In the future, AI-driven evaluation mechanisms may
become even more prominent, inﬂuencing grant and competition judging or conducting


<!-- ===== page 205 ===== -->

184
artificial creativity
automated portfolio reviews, ﬁltering submissions based on predeﬁned stylistic, commer-
cial, or institutional criteria. Such systems could even prioritize AI-generated aesthetic
proﬁles over traditional human curatorship.
This potential - yet highly plausible - transition raises pressing concerns about the ho-
mogenization of creative output. AI-mediated selection processes tend to reinforce existing
patterns rather than foster radical innovation, privileging works that align with statistical
norms over those that introduce conceptual rupture. If left unchecked, this could result in
a feedback loop in which music is curated not through human interpretation but through
an opaque algorithmic logic designed to maximize engagement rather than artistic merit.
Moreover, the application of AI to veriﬁcation risks imposing rigid aesthetic norms.
When an artist submits a track to an automated mastering service, for example, the system
applies industry-standard adjustments that may align with commercial viability but ﬂatten
the distinctive sonic characteristics that deﬁne experimental music. Similarly, if juries rely
on AI-assisted metrics to judge creative quality, the risk arises that works are evaluated
primarily on their adherence to existing formal properties rather than their capacity for
conceptual innovation.
Thus, while AI can assist in reﬁning technical aspects of music production, the ﬁnal act
of veriﬁcation remains fundamentally human. The composer’s role is not merely to polish
AI-generated content but to assess whether the work aligns with a deeper artistic vision.
Without human intervention, AI-driven veriﬁcation may optimize for technical precision
yet fail to grasp the cultural and expressive stakes of artistic decision-making.
Thus, in verifying the ﬁnal shape of a composition, the composer’s agency emerges not
as a relic of tradition, but as the anchor that differentiates ephemeral novelty from endur-
ing creative achievement. This tension rarely erupts all at once; it accumulates through
small acts of deferral: entrusting AI with ﬁltering inspirations in preparation, leaning on
automated crossfades in the incubation of ideas, letting generative suggestions guide the
aha moment, or accepting algorithmic verdicts during ﬁnal mastering. Each instance of
reliance may simplify the grind, yet collectively they risk eclipsing the composer’s deeper
impetus for exploration and subversion, this same impetus that has historically driven
electronic music forward, from hardware improvisations by early modular pioneers to
ephemeral rave cultures that reconﬁgured social norms. Without the human act of fram-
ing, evaluating, and embedding meaning, AI-driven veriﬁcation may reﬁne but never fully
comprehend the transformative stakes of artistic decision-making.
The analysis so far has revealed that while AI can signiﬁcantly contribute to techni-
cal and iterative aspects of the creative workﬂow, it encounters fundamental limitations
when approaching the expressive core of artistic production. This expressive core - what
we have termed embodied subjectivity - encompasses intentionality, emotional resonance,
and cultural embeddedness, shaping the existential stakes of artistic creation. To explore
this tension further, we adapt Amabile’s componential model to the domain of electronic
music composition, examining in detail how AI-mediated workﬂows alter the role of the
composer and the nature of creative agency itself.
6.2.3
Navigating Creative Agency in Electronic Music
The componential model of Amabile [9] places creativity at the intersection of domain-
relevant skills, creativity-relevant processes, and intrinsic motivation. Extending this model
for electronic music composition, Chapter 2 detailed how compositional steps - ranging
from conceptual inception to public reception - can be subdivided into nodes where dif-


<!-- ===== page 206 ===== -->

6.2 the impact on the creative process
185
ferent cognitive and motivational dynamics arise. Revisiting that structure in light of AI
exhibits the tension between harnessing computational tools and preserving the deeper
impulses behind musical innovation.
concept of embodied subjectivity
Within the context of this dissertation, and fol-
lowing our earlier discussion of the essence of transformational creativity (see 6.1.3) and
the socio-philosophical roles of creativity (see 6.2.1), we introduce the concept of Embodied
Subjectivity. This term refers to the reﬂective, affective, and socially grounded standpoint
from which genuinely transformational impulses emerge, as previously discussed. Nei-
ther reducible to software routines nor to external rules, Embodied Subjectivity is shaped
by personal experience, by the social norms one chooses to adopt or resist, and by the
intangible sense of self that motivates a composer’s drive to create something original or
culturally resonant.
6.2.3.1
Embodied Subjectivity and AI in the Creative Process: A Stage-by-Stage Analysis
When re-examined as a non-linear yet interdependent sequence, the compositional process
in electronic music reveals varying degrees of embodied subjectivity inﬂuence. In parallel,
AI could assume different levels of involvement. The following sections illustrate how
these two forces, Embodied Subjectivity and AI, intersect across different stages of creation
within our adaptation of the Amabile model for electronic music composition.
initial internal stimulus
This stage is deeply personal, as the initial creative im-
pulse is shaped by an artist’s lived experiences, emotions, and cognitive patterns. Whether
inspiration comes from an external inﬂuence (a memory, a cultural moment, a philosoph-
ical idea) or an internal one (a spontaneous urge to experiment), it is ﬁltered through
the composer’s unique sensory, emotional, and intellectual framework. AI cannot generate
true intrinsic motivation or the existential drive to create. However, it can provide stimulus
in an assistive role - for example, by suggesting musical ideas based on past preferences,
generating playlists of inspirational material, or creating stylistic analyses that might pro-
voke a creative spark.
technical skills and resource curation
This stage engages embodied knowl-
edge through intuitive selection - the sense of what sounds feel “right” shaped by prior
exposure, cultural background, and ingrained preferences. Even ostensibly technical deci-
sions, such as choosing between analog and digital synthesis or selecting particular sam-
ples, are rarely objective; they mirror an artist’s personal history, sensory intuition, and
aesthetic identity. Although technical proﬁciency can be acquired externally, its expres-
sion is often steered by deeply rooted, subjective inclinations.
AI can play a valuable
role in supporting this process by curating and organizing resources: tagging, classifying,
and recommending samples based on existing material, analyzing frequency spectra, or
suggesting presets aligned with a target sound proﬁle. Some AI-powered tools can even
anticipate which instruments or sonic combinations might complement one another within
a given aesthetic framework.
sound design, recording, and exploratory sessions
This is a deeply sub-
jective phase in which tactile interaction with hardware, digital interfaces, or acoustic
instruments becomes essential. The manner in which an artist manipulates a synthesizer,
layers textures, or processes sounds is shaped by embodied engagement - how a knob


<!-- ===== page 207 ===== -->

186
artificial creativity
is turned, how velocity is programmed - and by sonic preferences reﬁned through per-
sonal experience. The exploration phase represents the meeting point of sensory intuition
and technical skill, where an artist’s individual relationship with sound emerges most dis-
tinctly. AI can contribute meaningfully at this stage by generating novel sound textures,
synthesizing new timbres, and transforming audio material. Neural synthesis models can
morph between instrument types, AI-assisted systems can design synthetic reverbs, and
adaptive AI can propose expressive variations that expand the artist’s creative palette.
composition and arrangement
This stage is where Embodied Subjectivity is most
explicit. The way musical elements are structured - whether harmonic progressions, rhyth-
mic patterns, or spatial relationships - reﬂects a deeply personal understanding of move-
ment, ﬂow, and emotional impact. The decision to leave space or to create tension, to
structure a drop or extend a phrase, is informed by an internalized sense of form devel-
oped through years of listening and creating. Here, personal intention is at its peak, as the
composer decides what musical narrative they wish to convey. In parallel, AI models can
generate melodies, harmonies, rhythms, and even entire arrangements based on training
data. It can function as a co-creator by suggesting complementary musical elements or
varying an existing composition.
editing and mixing
Although editing and mixing involve highly technical tasks (EQ
adjustments, balance reﬁnement, dynamics processing), they are not purely mechanical.
The choices made during mixing - whether to emphasize warmth, sharpness, depth, or
clarity - are guided by a subjective sense of balance and artistic vision. Two mixers working
with the same stems might arrive at different results because of their unique internalized
sonic aesthetics. Thus, while this stage requires technical precision, it is still shaped by
subjective habits and taste. On the other hand, AI excels in automating tedious mixing
processes and optimizing sound balance. It can analyze spectral content, apply EQ, and
adjust levels to ﬁt a reference mix.
mastering for distribution
Mastering is often seen as a more objective and tech-
nical step aimed at ensuring consistency and translation across different playback systems.
However, subtle subjective decisions still come into play. The mastering engineer’s criti-
cal ear and aesthetic sense inﬂuence ﬁnal tweaks - whether to preserve a raw texture or
enhance clarity, to push the loudness or maintain dynamic range. The degree of embod-
ied subjectivity depends on how much creative input is given versus simply optimizing
the track for technical delivery. AI-powered mastering services can also analyze loudness,
dynamics, and spectral balance to optimize a track for distribution.
peer reception and community response
At this stage, external perspectives
intertwine with the creator’s own subjectivity. How an artist interprets peer feedback,
chooses to accept or reject criticism, and navigates online discourse is closely linked to
their values, conﬁdence, and sense of artistic integrity.
Some artists adapt their work
in response to collective reception, while others resist external inﬂuence in favor of per-
sonal vision - both representing subjective reactions informed by individual experience
and social interaction. AI increasingly contributes to this feedback dynamic by analyzing
listener engagement through algorithmic loops. Streaming platforms employ AI to detect
listening patterns, anticipate audience preferences, and generate track recommendations.
Certain AI-based systems even offer real-time insights into a composition’s marketability,


<!-- ===== page 208 ===== -->

6.2 the impact on the creative process
187
potentially shaping creative choices. Yet, AI remains analytically detached: it identiﬁes
statistical correlations rather than participating in genuine critical or aesthetic discourse.
assessing success, failure, or personal growth
The assessment of what con-
stitutes success or failure is never purely external. While commercial metrics (streams,
sales, reviews) exist, the artist’s internal sense of fulﬁllment, creative growth, or personal
evolution determines whether they view the process as worthwhile. Some might see a lack
of recognition as failure; others might feel validated simply by completing a meaningful
piece. This is a moment of reﬂection where Embodied Subjectivity plays a central role, as
each artist frames their journey through the lens of their own expectations, motivations,
and artistic philosophy.
AI can provide quantitative analysis of a track’s performance (e.g., streaming numbers,
engagement rates), but it cannot assess qualitative artistic success, as examined earlier. It
can help track creative progress by analyzing an artist’s workﬂow or suggesting process
optimizations, but ultimately, the meaning of success remains a subjective, human-driven
evaluation.
Table 10 presents a summary of these considerations.
Embodied Subjectivity
AI Action
Internal Stimulus
Very Strong
Limited
Technical Selection, Assembling Libraries
Moderate
Strong
Sound Design, Recording, Exploration
Strong
Strong
Composition, Arrangement
Very Strong
Strong
Editing, Mixing
Moderate
Strong
Mastering
Moderate
Strong
Peer Reviews, Audience Reaction
Moderate
Moderate
Success/Failure Reﬂection
Strong
Moderate
Table 10: Comparison of Embodied Subjectivity and AI’s Role Across Creative Stages for Electronic
Music Composition.
6.2.3.2
Visualisation
Taking these results into account, we present our adapted model based on Amabile’s frame-
work for electronic music composition. As shown in Figure 32, we highlight in red the
steps where Embodied Subjectivity is strong or very strong, and in blue the steps where
AI can have a signiﬁcant impact. As illustrated in the ﬁgure, AI can smoothly integrate
with many technical or iterative tasks, but it cannot replace the role in which an existential
position -shaped by emotion, cultural context and deliberate intention - really ’makes the
difference’. When AI ventures too far into those territories, the results may exhibit surface-
level novelty but lack the impetus of a human agent seeking to shock, comfort, subvert or
exalt. This existential entwinement with one’s art marks the gulf between a craft that is
merely skillful and a creation that is transformative.


<!-- ===== page 209 ===== -->

188
artificial creativity
Building Up and/or Reactivating
Store of Relevant Information and
Response
Search Memory and Immediate
Environment to Generate
Response Possibility
Test Response Possibility
Against Creative Criteria
Internal
Stimulus
External
Stimulus
End
End
Return to
1, 2, 3 or 4
Success
Failure
Some Progress
 Toward Goal
Task Motivation
Domain-Relevant
Skill
Creativity- Relevant
Processes
OR
1.
Task Identification
2.
Preparation
3.
Response Generation
4.
Validation
6.
Outcome
Social
Environment
Feedback Loop
5.
 Communication
Technical Skills
Selecting Instruments
Assembling Libraries...
Sound Design
Recording
Exploration
Composition
&
Arrangement
Edit
Mix
Master
Peer reviews,
Audience Reaction,
Online Communities
Increase or Decrease
Figure 32: Modiﬁed version of Amabile’s model, adapted for AI-based composition. Steps coloured
in blue indicate strong possible AI actions and steps delineated in red represents the ones
where Embodied Subjectivity is strong or very strong.
key considerations from the model
Figure 32 illustrates two key insights con-
cerning the interplay between Embodied Subjectivity and AI integration. First, it pinpoints
the most sensitive zone of artistic intervention - namely Step 3: response generation, en-
compassing sound design, recording, exploration, composition, and arrangement - where
both human expressivity and AI capability reach their fullest expression. Second, it ex-
poses the potential for chaining AI processes across multiple stages, particularly within
preparation, response generation, and validation. These insights call for nuanced ethical
and creative reﬂection, as they bear signiﬁcant implications for authorship, artistic agency,
and the deeper experience of creative fulﬁlment.
the sensitive zone: response generation
The model pinpoints response genera-
tion in sound design, recording, and composition as the intersection where human creative inten-
tion is most powerfully expressed, yet where AI is also increasingly capable of intervention.
These stages - where raw material transforms into structured artistic intent - constitute the
core of creative authorship. In these moments, artistic identity is asserted: the artist explores,
experiments, selects, and reﬁnes, making deliberate decisions that shape the expressive and
aesthetic outcome of the work.
When AI is introduced into these stages, the consequences extend beyond efﬁciency;
they alter the very process of artistic discovery and self-expression. If AI assumes too large a
role in these steps, it risks diminishing the subjective stakes of creation, replacing the deep,
intentional labor of composition with probabilistic extrapolation.
Even if AI-generated
material is novel, its creation lacks the existential tension that deﬁnes human artistry - the
need to shock, comfort, subvert, or exalt. As such, reliance on AI in these stages can produce
work that is stylistically convincing but emotionally hollow, lacking the sense of risk and
personal investment that makes music meaningful.


<!-- ===== page 210 ===== -->

6.2 the impact on the creative process
189
Furthermore, when AI contributes substantially to response generation, questions of au-
thorship become more complex. If a generative system produces the primary building blocks
of a composition, to what extent can the ﬁnal output still be considered the artist’s own?
The deeper AI penetrates into these steps, the more it dissolves the boundary between composer
and computational assistant, raising concerns about artistic agency, originality, and the nature
of creative control.
For these reasons, any AI system developed for sound design, composition, or exploratory
processes must be treated with extreme care.
It should not replace the decision-making
authority of the artist but instead act as a tool that extends, challenges, or stimulates human
intuition. Attempting to automate these steps could stiﬂe the very core of artistic fulﬁllment
and reduce the creative process to a procedural task rather than a deeply personal act of
meaning-making.
ai chaining
Beyond individual creative steps, the model also highlights a second
signiﬁcant pattern: AI’s ability to operate across multiple stages in succession - particularly in
preparation, response generation, and validation. This chaining effect has become increasingly
evident in modern deep-learning models capable of generating entire tracks from text
prompts or minimal user input.
Recent advances in deep generative networks, diffusion models, and multi-modal architectures
enable systems to seamlessly move from dataset analysis (preparation) to sound genera-
tion (response) to automated reﬁnement (validation). These models can analyze stylistic
features, generate musical phrases, and even assess their own outputs based on statistical
patterns derived from training data. At ﬁrst glance, this chaining appears to be a powerful
asset, allowing for a more ﬂuid and efﬁcient creative workﬂow.
However, the consequences of such automation are profound.
When AI governs an
extended portion of the creative process, it risks suppressing the very qualities that de-
ﬁne artistic identity. By automating preparation, response generation, and validation in
sequence, the system redeﬁnes the role of the artist, shifting them from active creator to pas-
sive curator of algorithmic possibilities. In this context, the composer’s role is reduced to
selecting from AI-generated options, rather than engaging in the more strenuous - but ulti-
mately more meaningful - process of generating, reﬁning, and internalizing ideas. This
raises a fundamental concern: does AI’s increasing continuity across these phases dilute
the presence of human artistic will? If an AI system can analyze, generate, and reﬁne music
in a near-autonomous loop, the traditional interplay between inspiration, constraint, and
critical evaluation may be disrupted. The composer’s capacity to struggle with material,
explore and redeﬁne personal aesthetics, engage with uncertainty and risk, all essential
components of artistic growth, may be eroded in favour of algorithmically optimized re-
sults. Additionally, the integration of AI into validation introduces aesthetic standardization
risks. If veriﬁcation steps are dictated by machine-learning models trained on historical
trends, the end result may reinforce established norms rather than challenge them. This
could lead to homogenization, where tracks adhere to algorithmically favoured stylistic pref-
erences rather than representing genuine artistic divergence.
navigating the path forward
These insights underline the necessity for ethical
and intentional AI design in music composition. While AI can serve as a powerful collabo-
rator, its role in response generation and extended automation must be approached with
caution. Rather than surrendering core creative steps to algorithmic processes, composers
and technologists must strive for systems that enhance rather than replace human agency.


<!-- ===== page 211 ===== -->

190
artificial creativity
The risks of AI in these territories are not merely technological but philosophical. If
AI is to support meaningful artistic innovation, it must operate within frameworks that
respect human intention, cultural depth, and the complex interplay between constraint
and exploration. Tools that offer suggestions rather than decisions, augmentation rather than
replacement, and dialogue rather than direction may strike the right balance.
Ultimately, the question is not whether AI should be used in creative workﬂows - it
already is - but how it should be used to preserve the existential and artistic signiﬁcance of com-
position.
By critically assessing its role and impact, we can ensure that AI serves as a
true extension of artistic vision, rather than an automated shortcut that compromises the
integrity of the creative process.
The emergence of generative AI in creative ﬁelds presents a paradox that echoes the con-
cerns of ancient philosophical critiques of technological mediation. Just as writing, once
heralded as a tool for preserving knowledge, risked inducing forgetfulness by external-
izing memory, AI-generated creativity, despite its capacity to expand artistic possibilities,
raises fundamental questions about authorship, intentionality, and the essence of creative
agency. Having examined AI’s role in musical composition and the tensions it introduces,
we now turn to the broader philosophical stakes of this transformation. If creativity has
long been deﬁned by its ability to rupture norms and forge new expressive languages,
how does AI’s presence reshape its epistemic and ontological foundations? What happens
when artistic authorship shifts from direct engagement with a medium to the curation
and reﬁnement of machine-generated outputs? How much automation is too much, and
what are its implications for the sanctity of creative integrity? Does the advent of ad-
vanced musical AI transform our traditional assumptions about authorship, blurring the
lines between maker and medium? And what strategies or ethical considerations might
preserve human intention and existential commitment at the core of digital composition?
The following sections explore these critical questions, tracing the transition from artiﬁcial
creativity to meta-creativity, a paradigm in which human agency is redeﬁned not by manual
authorship but by its capacity to orchestrate and frame algorithmic processes.
6.3
from artificial creativity to meta-creativity
Returning to the myth of Theuth introduced at the beginning of this chapter, we encounter
a paradox: writing, originally envisioned as a technological enhancement of knowledge, ul-
timately subverts its own purpose. Artiﬁcial memory, rather than strengthening recall, fos-
ters habitual forgetting, while knowledge, once externalized into ﬁxed inscriptions, risks
stagnating into a series of clichés. What was intended as an enhancement turns into a
form of erosion, and what appeared to be a cure reveals itself as a potential poison. As
we have seen, a similar paradox emerges in the realm of AI applied to artistic creativity, a
theme that will be explored further in Sections 6.3.1 and 6.3.2.
Just as Plato does not ask whether a scroll can think, but rather examines the cognitive
and cultural effects of transferring thought to a new medium, the central question here is
not whether machines can be conscious creators, but how their presence reshapes human
artistic agency. Plato’s critique reminds us that there is no pure technological augmenta-
tion: every technical extension carries the risk of a corresponding psychological or cultural
decrease.
If the Theuthian dilemma concerns how writing, once detached from living
discourse, risks becoming a sophistic tool of persuasion rather than a means of dialectical
engagement, then AI-generated creativity faces an analogous challenge. Without human in-
tention, interpretation, and reinvention, these systems risk reinforcing cultural stasis rather


<!-- ===== page 212 ===== -->

6.3 from artificial creativity to meta-creativity
191
than fostering genuine innovation [8]. Just as ancient rhetoric, when reduced to persuasive
technique, could give Greek citizens the illusion of wisdom without effort, contemporary
algorithmic systems seduce us with the promise of effortless creativity, providing us the
illusion of creativity at the cost of our deeper artistic intentionality.
These questions become increasingly urgent when framed within the epistemic shift
introduced by generative AI. Once embedded in creative workﬂows, such systems do more
than streamline production - they reshape the very dynamics of artistic decision-making.
If Theuth’s lesson warns against the passive acceptance of technological mediation, and
it also invites us to critically engage with the structures we build. The question here is
not whether AI should participate in artistic creation, but under what conditions it fosters
genuine artistic agency rather than diminishing it. Section 6.3.3 turns toward this precise
issue: it is not merely a matter of automation or even authorship, but of ensuring that
creative practice retains its openness - its capacity for rupture, reinvention, and encounters
with the unknown.
Framing AI’s role in creative processes through the lens of Theuth’s dilemma highlights
an essential tension: technological mediation does not only enhance artistic practice; it also
reconﬁgures the very conditions under which creativity unfolds. This shift is particularly
apparent in the increasing automation of musical composition, where AI tools promise
greater efﬁciency yet introduce new risks of over-reliance. The next section examines these
dangers in detail, focusing on how excessive automation threatens not only individual
artistic integrity, but also the broader cultural ecology in which creative works emerge.
From the erosion of craftsmanship to the self-reinforcing loops of algorithmic homogeniza-
tion, we interrogate the ways in which AI’s seemingly boundless generative capacities may,
paradoxically, constrain the horizons of creative innovation.
6.3.1
Over-Automation and the Threat to Creative Integrity
While AI’s capacity to streamline and increase the creative process holds considerable
promise, it also raises pressing concerns about overautomation and its implications for
the authenticity, richness, and cultural diversity of artistic output. In music composition,
where the tangible craft of shaping sound is infused with personal expression and cul-
tural memory, excessive reliance on AI-driven tools may erode the very qualities that have
historically deﬁned creativity.
This subsection critically examines how overautomation
can undermine craftsmanship and intrinsic motivation, generate homogenizing feedback
loops, and diminish the imaginative depth that emerges from unconscious cognitive pro-
cesses. Drawing on a variety of philosophical perspectives, we shed new light on the ways
in which AI can both enhance and endanger the delicate ecology of cultural invention.
6.3.1.1
Erosion of Craftsmanship and Intrinsic Motivation
Richard Sennett’s reﬂections on craftsmanship [295] emphasize that meaningful creative
work arises from deliberate, sustained engagement with one’s materials. This hands-on
immersion not only reﬁnes technical skill but also nurtures a profound sense of intrinsic
motivation – an affective commitment to the creative act itself. Across historical examples,
from Bach’s meticulous contrapuntal studies to Pierre Boulez’s serial constructions, the
process of music-making has been as integral to artistic identity as the ﬁnished composition.
Yet when AI automates an ever-growing array of tasks - harmonic progression gener-
ation, timbral blending, stylistic interpolation, or even entire songs - the composer risks
drifting from the role of artisan to that of curator. Tasks once demanding reﬂective judg-


<!-- ===== page 213 ===== -->

192
artificial creativity
ment and interpretive risk taking may devolve into a series of choices from algorithmically
generated menus. The emotional resonance that arises from “getting one’s hands dirty” in
the compositional process can recede, replaced by a more detached kind of selection. As
Sennett would warn, this attenuation of direct skill-based confrontation with a medium
saps the potency of craft, diminishing the subtle joy of overcoming obstacles, reﬁning intu-
ition, and surmounting personal limitations. In the long run, such a frictionless workﬂow
can weaken the intrinsic motivation, as the composer’s sense of creative agency yields
what is effectively an automated compilation of formal possibilities.
Philosophical insights from Immanuel Kant’s analysis of genius [173] and Edward Young’s
celebration of irreducible originality [337] resonate in this context. Although Kant and
Young wrote in eras far removed from computational creativity, their emphasis on the
disruptive, non-imitative quality of true ’genius’ raises a cautionary note. While AI can
mimic style or generate novel combinations, it remains tied to data-driven correlations,
prompting the suspicion that large-scale imitation has simply become more efﬁcient. For
Young, imitation was the bane of authentic genius; for Kant, genius was that which gave
the rule to art, not something that merely absorbed and replicated established patterns. By
accelerating and institutionalizing a species of algorithmic imitation, AI risks diluting the
uniqueness and affective depth historically attributed to individual genius or craftsmanship,
turning once powerful creative gestures into mechanized variations of precedent.
6.3.1.2
Feedback Loops, Cultural Homogenization, and Critical Theory
Beyond its impact on individual craftsmanship, over-automation also reverberates through-
out the cultural sphere. Horkheimer and Adorno’s critique of the ’culture industry’ [157]
contends that mass-produced cultural products can dull critical faculties, perpetuating
societal norms and reducing art to a commodity. In a contemporary setting, AI-driven
musical generation may intensify such tendencies. Drawing on massive historical datasets,
AI learns the statistically dominant patterns and aesthetic templates that have succeeded
in the past. Then it reproduces or slightly modiﬁes these patterns, releasing them back
into the cultural bloodstream. Listeners and future models alike absorb these outputs, re-
inforcing the stylistic norms originally gleaned from the data. In other words, the same set
of stylistic markers keeps getting recirculated, setting up a closed feedback loop.
This loop can create a sort of aesthetic cul-de-sac, one in which truly radical diver-
gence struggles to gain traction. Rather than encouraging innovation akin to the revo-
lutionary transformations wrought by atonal pioneers, early electronic experimenters, or
genre-bending producers, AI defaults to historically validated strategies. Over time, these
strategies become self-reinforcing, narrowing rather than widening the spectrum of cul-
tural possibilities. Drawing on Adorno’s critique of standardized music forms [3], one
might argue that pervasive AI-based composition exacerbates the risk of creative stagna-
tion. Adorno contends that mass-produced popular music relies on formulaic structures
designed for immediate consumption, conditioning audiences to expect familiarity rather
than challenge. This process, he argues, dulls the capacity for critical reﬂection by sub-
stituting genuine novelty with superﬁcial variation. In a similar vein, AI-generated music
- often trained on extensive datasets of past works, tends to recombine existing patterns
rather than introduce true disruptions. As a result, both consumers and creators may come
to accept algorithmically reshufﬂed material as sufﬁciently ’new’, while the deeper poten-
tial for artistic rupture and avant-garde experimentation diminishes in a sea of seemingly
inﬁnite yet structurally predictable iterations.


<!-- ===== page 214 ===== -->

6.3 from artificial creativity to meta-creativity
193
Here, Stiegler’s warning about the fragility of transindividuation becomes especially per-
tinent. Transindividuation refers to the reciprocal process through which individual and
collective identities are continuously shaped, mediated, and transformed via technological
means. It involves the co-constitution of three interrelated dimensions - the individual
(psychic), the social (collective), and the technical (technological) - each dynamically inﬂu-
encing and transforming the others. In an era increasingly dominated by algorithmic medi-
ation of cultural production, this delicate balance becomes vulnerable. The feedback loops
generated by algorithmic systems risk reinforcing existing cultural norms rather than chal-
lenging or renewing them. Instead of facilitating genuine symbolic invention and critical
transformation, these systems amplify historically established patterns, thereby narrow-
ing the creative space rather than expanding it. Such algorithmic repetition jeopardizes
the transformative potential of transindividuation, reducing cultural creativity to iterative
permutations of familiar aesthetic forms and promoting a recursive cycle of aesthetic pre-
dictability and self-replication.
Creative output lacking a genuine personal or collective stake in symbolic invention risks
becoming superﬁcial, constrained to technical virtuosity and devoid of deeper signiﬁcance.
Although such output may momentarily captivate through sophisticated recombination of
established motifs, it forfeits the existential friction crucial to meaningful creativity. This
friction arises from self-discovery, moral and emotional tensions, and the rigorous trial-
and-error processes that challenge inherited traditions and personal boundaries. Without
these foundational struggles, artistic production is rendered ephemeral, "new" merely by
virtue of computational permutation rather than genuine confrontation with tradition or
the boundaries of selfhood.
This dynamic recalls Adorno’s critique of mass-produced art, wherein industrial mech-
anisms subtly but profoundly shape cultural output, steering it toward commodiﬁcation
and aesthetic conformity [4]. Similarly, the algorithmically-generated novelty prevalent
today remains structurally conservative, reinforcing consumer preferences and further en-
trenching aesthetic homogeneity. Genuine experimentation, therefore, becomes increas-
ingly marginalized, while creative practices risk degenerating into mere permutations
rather than radical acts of symbolic transformation.
These concerns converge in Bernard Stiegler’s notion of transindividuation, which de-
notes the ongoing interplay between individual psychic processes, collective social forma-
tions, and technological mediation - each continuously shaping and being shaped by the
others. When this delicate equilibrium is disrupted, it gives rise to what he calls disindivid-
uation, a process marked by the erosion of authentic identity formation and the breakdown
of symbolic meaning-making. Algorithmic overautomation, through the standardization
of cultural artifacts and the reduction of individual and communal participation, acceler-
ates this disindividuating tendency, weakening music’s capacity to evoke transformation
or convey meaning. As a result, artistic forms risk devolving into standardized commodi-
ties, stripped of their transformative potential and unable to sustain their vital role in
nurturing both individual and collective identity.
Stiegler does not merely caution against technological standardization; he emphasizes
the necessity of active, situated human engagement with cultural traditions. The artist’s
role extends beyond passive selection or curation of algorithmic outputs; it demands a com-
mitted entanglement with symbolic invention, cultural continuity, and emotional authen-
ticity. Overautomation, by eliminating the friction intrinsic to personal discovery, moral or
emotional conﬂict, and trial-and-error experimentation, thus threatens the transformative
potential inherent to authentic creativity. Rather than facilitating true transindividuation -
where individual, collective, and technological domains evolve symbiotically - automation,


<!-- ===== page 215 ===== -->

194
artificial creativity
unchecked, tends to ﬂatten and diminish creative complexity, substituting surface-level
novelty for genuine transformational impact.
In short, the threat posed by algorithmic overautomation extends beyond trivializing cre-
ativity; it fundamentally undermines the transformational essence of artistic individuation
and transindividuation. Without careful navigation of the interplay between individual
agency, social context, and technological mediation, creativity risks being reduced to mere
computational permutation - losing its vital capacity to challenge, transform, and renew
cultural identities and symbolic forms.
6.3.1.3
The Loss of Imaginative Depth and Unconscious Play
A subtler yet more profound danger of overautomation lies in the erosion of imaginative
depth - those elusive, partly unconscious processes that underpin many accounts of artis-
tic insight. Scholars such as Stokes [308] and Boden [30] contend that creativity thrives
when conceptual spaces are allowed to open, enabling the mind to wander freely beyond
immediate practical constraints. Likewise, Arthur Koestler’s notion of the subliminal self
[186] underscores how genuinely original ideas often arise from hidden cognitive pro-
cesses, where thoughts intersect, collide, and spontaneously reorganize before emerging
into conscious awareness.
imagination as non-truthbound cognition
Central to this discussion is the
distinction between problem-solving cognition, where thought is oriented toward achiev-
ing a predeﬁned goal, and the more exploratory and open-ended nature of imagination.
Since Kant, imagination has been closely tied to creativity, sometimes to the point of con-
ﬂation.
However, as Berys Gaut [118, 119] and Stokes [308] have argued, imagination
and creativity, while distinct, are intimately linked precisely because imagination is non-
truthbound. Unlike belief, which is constrained by its function of accurately representing
reality, imagination is decoupled from epistemic commitment. It is an act of cognitive
play that allows one to explore ideas, hypotheses, and conceptual recombinations without
being limited by empirical veriﬁcation.
This capacity for non-truthbound thinking is fundamental to creativity, as it allows indi-
viduals to generate and explore ideas beyond the limits of veridical reasoning. Stokes’
cognitive manipulation thesis [308] asserts that creative thought depends on cognitive pro-
cesses that are not constrained by truth conditions. The ability to manipulate concepts
independently of their factual accuracy underpins both artistic invention and scientiﬁc
discovery. Yet, empirical studies of imagination indicate that even when people attempt
to conceive radically novel entities - such as imaginary animals or unprecedented archi-
tectural forms - their creations often remain anchored to familiar conceptual frameworks
[174, 325]. This implies that even human imagination faces persistent structural constraints,
and that achieving genuine conceptual divergence demands sustained cognitive effort and
self-awareness.
ai as an inherently truthbound system
The fundamental contrast between hu-
man imagination and AI lies in their respective cognitive architectures. Whereas human
imagination is characterized by open-ended, exploratory, and non-truthbound cognitive
play, AI is intrinsically bound to problem-solving paradigms. The very construction of AI
systems necessitates the deﬁnition of objectives, which in turn dictate the formulation of
a loss function, a pivotal mechanism in all contemporary machine learning models. This
means that unlike human imagination, which can entertain possibilities without regard for


<!-- ===== page 216 ===== -->

6.3 from artificial creativity to meta-creativity
195
their practical feasibility or logical coherence, AI must always operate within an optimiza-
tion framework.
This distinction is not only technical but has also deep philosophical consequences. The
inability of AI to engage in non-truthbound cognition means that its creativity is always
constrained by predeﬁned parameters. Even in generative models designed to produce
novel artistic outputs, such systems rely on probability distributions learned from data.
Their capacity for variation is thus functionally derivative, exploring an existing represen-
tational space rather than creating entirely new conceptual territories. AI does not imagine
in the human sense; rather, it maximizes a function that evaluates similarity, coherence,
or stylistic alignment. In doing so, it lacks the very epistemic freedom that makes human
imagination such a fertile ground for innovation.
If imagination’s role in creativity is to probe beyond immediate constraints - often work-
ing against entrenched knowledge structures - then the increasing reliance on AI-generated
material may risk a kind of cognitive closure. Over time, creative agents who defer to AI
systems for combinatorial exploration may become accustomed to its outputs, subtly in-
ternalizing its probabilistic tendencies as the normative boundaries of innovation. This is
particularly concerning given that AI models, by design, reinforce the patterns most sta-
tistically prevalent in their training data. The result is a form of algorithmic inertia, where
stylistic conventions become self-reinforcing, producing an illusion of inﬁnite variation
that is, in fact, bounded by historical precedent.
the adaptive function of imagination in human evolution
A ﬁnal con-
sideration concerns the evolutionary dimension of imagination. The Geneplore model of
creativity suggests that imagination serves as a mechanism for generating and reﬁning
ideas before they are subjected to external validation [105]. Carruthers [48] argues that
imagination evolved as a form of cognitive rehearsal, providing humans with the capacity
to simulate counterfactual scenarios, envision alternative strategies, and engage in com-
plex problem-solving. This adaptive function suggests that human creativity is deeply
rooted in the ability to engage with uncertainty, to generate new possibilities without the
immediate necessity of practical implementation.
If imagination has historically functioned as a training ground for creativity, then its
erosion through over-reliance on AI poses a signiﬁcant risk. By outsourcing the generative
component of artistic production to algorithmic models, we may be curtailing the very
cognitive capacities that underpin human creative thought.
Just as rote memorization
can weaken problem-solving skills, externalization of imaginative exploration may lead
to a gradual atrophy of the human capacity for conceptual innovation. The long-term
consequences of this shift remain speculative, but invite serious philosophical reﬂection
on the implications of automating the generative processes that have historically deﬁned
artistic and intellectual advancement.
Ultimately, the distinction between truthbound and non-truthbound cognition highlights
a fundamental limitation of AI-generated creativity. While AI excels at producing sophis-
ticated variations within established conceptual spaces, it lacks the capacity for radical
open-ended imaginative play that deﬁnes human artistic exploration. By systematically
optimizing outputs within preexisting structures, it risks reinforcing rather than challeng-
ing stylistic norms. This is not merely an aesthetic concern but an epistemic one: creativity,
at its most transformative, demands a willingness to depart from inherited paradigms, to
engage in conceptual recombination without predetermined success criteria.
If AI is to be meaningfully integrated into creative practice, it must be done in a way that
preserves the irreplaceable role of human imagination. This requires a critical engagement


<!-- ===== page 217 ===== -->

196
artificial creativity
with its outputs, a refusal to conﬂate statistical novelty with genuine conceptual innova-
tion, and a recognition that the most profound acts of creativity are those that resist the
gravitational pull of convention. The challenge, then, is not simply to develop more pow-
erful generative models but to ensure that their use does not diminish the depth of human
imaginative play, an essential force in the ongoing evolution of artistic expression.
Over-automation, then, emerges as a multifaceted peril.
It erodes the material and
motivational texture of craft, intensiﬁes cultural homogenization through self-reinforcing
feedback loops, and undermines the unconscious and intuitive dimension of imaginative
play. In philosophical perspective, it transforms AI from a tool that might amplify creative
possibilities into a pharmakon that, if misapplied, corrodes the cultural and existential foun-
dations of artistic expression. But beyond concerns of skill erosion and cultural homoge-
nization, AI’s deep integration into composition raises an even more unsettling question:
Who, or what, is the true author of AI-assisted creative works? If AI-generated outputs
are derived from vast training datasets, recombined in ways that blur the lines between
human intention and computational extrapolation, then traditional notions of authorship
begin to collapse. The next section explores this issue in depth, tracing how the composer’s
role is increasingly shifting from that of an originator to that of a curator, and how this
transformation complicates philosophical and existential understandings of artistic agency.
6.3.2
Blurring Boundaries Between Creator and Creation
In an era where AI can generate entire compositional structures, the long-standing question
“Who made this?” takes on renewed urgency. The philosophical discourse on authorship,
from Foucault’s inquiry into the ’author function’ [108] to Barthes’ proclamation of the
’author’ death’ [16], has long challenged the romantic ideal of a solitary genius. Yet these
earlier critiques, largely predigital, could scarcely anticipate the emergence of generative
algorithms that transform the composer’s role into that of a ﬁlter, guide, or even a mere
bystander. This section examines how AI-driven composition reconﬁgures authorship and
agency, introducing dilemmas that range from tangled intellectual property rights to exis-
tential anxieties over creative selfhood.
6.3.2.1
Hybrid Authorship and Ownership Dilemmas
As AI systems increase in sophistication, many compositions that once would have re-
quired a painstaking human effort now emerge through partial or fully automated pro-
cesses. This shift raises pressing legal and philosophical questions about attribution and
ownership. Traditionally, the individual credited with writing a piece of music retained
not only moral rights to the work but also a profound sense of creative identity bound
up in authorship. However, in scenarios where a composer merely conﬁgures generative
parameters and then allows AI to produce the bulk of melodic, harmonic, or structural
content, does the composer truly originate the work? Or is the AI co-creating?
Legal frameworks built around intellectual property often hinge on a concept of au-
thorship as personal, intentional, and rooted in human intellect. In certain jurisdictions,
copyright law explicitly excludes non-humans from holding rights. Courts and scholars
alike have struggled to accommodate the possibility that an algorithm could be the de facto
originator of salient creative features. In practice, composers typically remain listed as
authors, if only because AI does not yet have legal personhood. Yet this arrangement can
obscure the reality that the generative logic of a machine may have introduced stylistic or
structural hallmarks that are not reducible to any single human design. The result is hybrid


<!-- ===== page 218 ===== -->

6.3 from artificial creativity to meta-creativity
197
authorship, an uneasy union of human and machine intentionalities. Philosophers of law
and art have begun to explore whether - and how - moral or economic rights should be
adjusted to reﬂect these newly decentered forms of creation [121, 260].
Adding another layer of complexity, AI models themselves rely on vast training datasets,
often appropriated from copyrighted materials. Does the ﬁnal composition partly ’belong’
to those myriad unnamed contributors whose works were mined to teach the algorithm?
This question resonates with Walter Benjamin’s reﬂections on mechanical reproduction,
wherein originality and authenticity become increasingly murky in an age of proliferating
copies [23]. Although Benjamin could not have foreseen AI-based collages of digital sound,
his insight - that each new technological reproduction alters the concept of the original
- applies powerfully in a domain where generative networks seamlessly weave together
fractional inﬂuences.
6.3.2.2
The Artist as Curator: Selecting from AI’s Proposals
Even when composers remain central to the creative act, many ﬁnd themselves assuming
a curatorial role, sifting through AI-generated passages rather than shaping every note by
hand.
This phenomenon evokes Benjamin’s aura concept [23]: the unique presence of
a handcrafted artwork stands at risk when mechanical processes intrude.
In a digital
setting, the aura is no longer merely threatened by reproducibility, it is threatened by the
composer’s partial abandonment of agency to algorithmic suggestions.
Such a shift in the role of the composer might initially seem liberating, freeing the hu-
man to focus on large-scale artistic decisions while the machine handles mundane details.
Yet, it also courts a ﬂattening of personal expression. If the composer’s main contribution
is selecting from a buffet of algorithmically conjured options, the stylistic or emotional core
of the piece may end up reﬂecting the statistical biases of the algorithm rather than the
distinctive vision of the composer. This echoes Adorno’s concern that cultural products
become standardized through mass reproduction [157]. Although Adorno wrote against
the backdrop of industrial capitalism, the same tension surfaces when AI outputs, them-
selves shaped by historical data patterns, become the ready-made raw material from which
human creators merely pick and choose.
From a phenomenological viewpoint, curation implies a step removed from direct aes-
thetic immersion. The composer no longer physically struggles with intervals, timbres, or
forms, but rather toggles between suggested modules. Borrowing language from Hans-
Georg Gadamer [116], the ’play’ between artist and medium risks diminishing if the com-
poser delegates too many choices to the algorithm. This arrangement might yield out-
comes that are polished yet lacking in the idiosyncratic intensity characteristic of a deeply
invested human process. As Michel Foucault asks, ’What matter who is speaking?’ [108]
- if the true progenitor is a black-box neural net, does the composer just sign off on a
performance of machine-labored creation?
6.3.2.3
Promethean Shame and Existential Realignment
The unsettling realization that one’s output might be overshadowed or even eclipsed by
the machine touches on Günther Anders’ concept of ’Promethean shame,’ the disquiet
felt when human achievements appear inferior to their own technical artifacts [11]. With
AI-driven composition, composers may grapple with a distinct kind of creative insecu-
rity: the feeling that the system’s ability to generate melodic lines or chordal progressions
outweighs their own. This sense of being outperformed by one’s own tricks produces a


<!-- ===== page 219 ===== -->

198
artificial creativity
peculiar self-consciousness, as if the machine is operating on a plane beyond the intuitive
or physical grasp of the composer.
Moreover, and as already examined, Stiegler’s insights into technics and individuation
offer a crucial perspective on the evolving relationship between artistic production and
collective identity. Artistic creation is not merely an individual act but a process through
which cultural memory and social meaning are transmitted and reshaped [307]. When
creative agency is increasingly ofﬂoaded to algorithmic systems, this process risks being
disrupted, not simply in terms of authorship but in how symbolic and aesthetic traditions
are sustained and transformed. In the case of music - long embedded in communal rites,
political resistance, and shared emotional expression - relying on machines to generate
artistic content raises questions about whether these works continue to foster transindivid-
uation, or whether they instead contribute to a state of disindividuation, where culture is
reproduced rather than truly reinvented.
From this perspective, the composer’s role is not reducible to generating new sonic mate-
rial. It is also about witnessing cultural memory, integrating social struggles and personal
histories into a coherent aesthetic statement, and reconﬁguring collective norms through
symbolic gestures. Surrendering that symbolic labor to automated processes leaves both
the composer and the broader musical community at risk of disindividuation, in which new
works fail to function as sites of shared meaning, emotional risk, or cultural commentary.
The existential realignment implied by AI-led production can thus evoke a sense of ’shame’
not simply by being outdone, but by losing control of the deeper vocation of music making
as a communal and self-afﬁrming act.
from ownership to authorship-as-action
Ultimately, the conﬂuence of hybrid
authorship, curation as the new creative mode, and existential anxieties hints at a broader
shift: authorship becomes less about what the composer owns and more about what the
composer does. If AI is to remain a tool in service of human creativity, composers must
reassert a guiding vision that transcends the merely functional or generative. As Anders’s
’Promethean shame’ suggests, once technology becomes an autonomous craftsman, humans
can feel displaced in their own creative domain. Stiegler’s countervailing idea of transin-
dividuation posits that real creativity still arises through symbolic exchange embedded in
social realities. Maintaining a living dialogue between composers, communities, and the
algorithmic medium itself may prevent the dissolution of authorship into the faceless pro-
cesses of machine-driven novelty.
Consequently, the debate around AI composition is not solely a matter of protecting
legal or moral rights - important though they are - but of defending the very conditions
under which music-making can still incite cultural renewal. If authorship once rested on
the ﬁgure of the solitary genius, and if modern theory deconstructed that myth, then the
AI age might demand a further evolution: an authorship grounded in conscious agency,
critical curation, and shared participation, capable of preserving the capacity of music to
disrupt norms, evoke profundity, and galvanize collective imagination.
The destabilization of authorship within AI-driven composition is far more than a tech-
nical evolution - it signiﬁes a profound epistemic rupture and an ontological realignment in
the very foundations of artistic creation. As AI systems move beyond the status of passive
instruments to assume the role of co-creators, they unsettle long-held assumptions about
human intentionality, originality, and aesthetic judgment.
This transformation extends
well beyond questions of technological mediation - it exposes the deeper philosophical
tensions surrounding artistic agency, creativity, and the boundaries of authorship itself.


<!-- ===== page 220 ===== -->

6.3 from artificial creativity to meta-creativity
199
But what follows from this over-automatisation and dissolution of authorship? If cre-
ative production is increasingly entangled with algorithmic inference, does human creativ-
ity retain its autonomy, or is it being subsumed into a logic of computational generation?
Are we witnessing a radical effacement of artistic values, where invention is reduced to a
frictionless recombination of pre-existing forms, or the emergence of a new paradigm that
reconﬁgures creativity itself? If AI does not simply replicate human decision-making but
actively restructures the space of creative possibility, what remains of artistic rupture, of
the unforeseen, of the singular force of aesthetic transformation?
The ﬁnal section turns to these urgent questions, interrogating whether creativity, in
its most profound sense, can still sustain itself in an era where the algorithmic archive
exerts an increasingly gravitational pull. Does generative AI signal an expansion of artistic
potential, or does it inscribe creativity within a recursive system that endlessly reorganizes
the past? At stake is not simply the evolution of artistic practice, but the very nature of the
new itself.
6.3.3
Fragments of Tomorrow
The story of creativity has always been one of negotiation - between tradition and rupture,
individual vision and collective memory, the material constraints of artistic practice and
the tools that both expand and delimit its horizons. As we have seen, the integration of
generative AI into creative workﬂows is not merely another technological development but
an epistemic shift that reconﬁgures the very conditions of artistic agency. If creativity was
once deﬁned by its resistance to convention, by the friction of craft, the depth of aesthetic
labour, and the fragile balance between conscious design and unconscious discovery, the
growing dependence on algorithmic processes now poses a disquieting question: what be-
comes of creation when it no longer entails a confrontation with the unknown, but instead
revolves around curating, ﬁltering, and recombining what has already been inscribed?
Having examined the risks of over-automation, the tendencies toward homogenization,
and the destabilization of authorship, we now turn to the deeper ontological implications
of this transformation. These reﬂections are not intended to echo familiar anxieties about
technological displacement, but to interrogate the conditions under which artistic creation
can still constitute an act of genuine discovery. If the preceding sections have shown how
AI redeﬁnes the who and the how of artistic authorship, the discussion that follows asks
whether it is also transforming the very ontology of artistic becoming - whether the future
of creativity remains open and indeterminate, or whether it is gradually being enclosed
within the predictive architectures of the very machines designed to extend it.
6.3.3.1
The Algorithmic Reshaping of Creativity
Generative AI has attained a degree of user-friendliness and ubiquity that drastically low-
ers the thresholds traditionally surrounding artistic production. This development builds
upon a historical reconﬁguration of how creativity is perceived and distributed. In earlier
periods, art was ascribed to transcendental forces, removing it from ordinary human en-
deavour. Romanticism then recast creativity as the domain of an exceptional individual, a
genius whose works manifested an innate and inscrutable capacity. The twentieth century,
propelled by new technologies and cultural currents, witnessed further openings, allowing
more widespread involvement in creative practices: from the rise of professional training
institutions to the ﬂourishing of mass media and the emergence of digital tools. Genera-
tive AI extends this trajectory to an unprecedented level: complex creative processes, once


<!-- ===== page 221 ===== -->

200
artificial creativity
the domain of trained specialists, become available to virtually anyone, thanks to intuitive
interfaces and automated workﬂows.
Economic imperatives have even further fueled this expansion, fastening generative AI
to the logic of proﬁt within creative industries. As engagement metrics and viral potential
grow paramount, an apparatus has emerged that reframes artistic production in increas-
ingly commercial terms. This goes beyond mere industrialization of creative processes,
signaling a deeper paradigm shift in how art is conceptualized, disseminated, and commod-
iﬁed. “Algorithmic pop” epitomizes this shift: music and other creative outputs that are
generated, optimized, or heavily informed by machine learning and platform-speciﬁc rec-
ommendation systems. Although popular art has long been governed by market forces,
algorithmic pop represents a novel threshold. This dynamic reshapes not only the ﬁnal
product but also listener expectations, prioritizing familiar formulas over unconventional
or avant-garde experimentation.
Such AI-driven frameworks transform the conditions under which artists operate, al-
tering the very notion of originality. Rather than cultivating reﬂective and unpredictable
forms of creative labour, an overarching paradigm of algorithmic capitalism consolidates a
service industry model of creativity. The horizon of possibility narrows as creators ﬁnd
themselves compelled to replicate time-tested patterns, diminishing the conditions essen-
tial for the profound aesthetic ruptures that historically have propelled artistic evolution.
the creators.
Widespread AI tools promise a democratized creative scene in which
even individuals with limited formal training can participate in arts once walled off by
expertise, leading to the emergence of ’creators’.
The boundary between professional
artist and casual creator is thus blurred, as interactive systems adapt outputs in real time,
tailoring and recalibrating content according to user preferences and, all too often, user
data harvested from various digital platforms.
This erosion of specialization and expertise raises profound questions about the meaning
of authorship. Where the ’artist’ once denoted singular vision, mastery, and social prestige,
the ’creator’ invokes a more inclusive but technologically mediated production process.
Authorship becomes distributed, facilitated by software rather than by painstaking craft.
Although this shift may be seen as expanding creative horizons, it also introduces new
forms of reliance on algorithms that shape, ﬁlter, and even predetermine creative choices.
In AI-generated works, technical skill is no longer a deﬁning factor in artistic judgment.
Traditional artistic merit has historically relied on both technical execution and aesthetic
impact, but AI automates the technical aspect, shifting the focus entirely to aesthetics.
However, even aesthetic choices in AI art are heavily dependent on training data, meaning
that artistic decisions are shaped by pre-existing styles and collective preferences rather
than individual expression. This leads to a paradox: even in terms of visual or sonic
aesthetics, self-expression is diminished because the creator has limited control over the
deep structural choices the AI makes. Hence, the ostensible liberation of artistic expression
coincides with a (more or less) subtler loss of autonomy, as computational architectures
set the boundaries of what is readily thinkable and easily reproducible.
abundance & value.
The proliferation of AI-assisted creators has led to an exponen-
tial growth in the volume of creative outputs, unsettling longstanding models of artistic
valuation. Historically, rarity has anchored the signiﬁcance of cultural products, whether
through material uniqueness, esoteric skill, or limited access. Classical aesthetics often
linked value to the difﬁculty of execution, a mark of human excellence manifested in feats


<!-- ===== page 222 ===== -->

6.3 from artificial creativity to meta-creativity
201
few could replicate. With the advent of mechanical reproduction, the “aura” of the artwork
is jeopardized when uniqueness dissolves under mass duplication [23].
Multiplicity has become the norm, but contemporary discussions increasingly locate rar-
ity in interpretative depth, conceptual ingenuity, or cultural resonance rather than in exclu-
sive possession. Nonetheless, AI-based processes introduce a paradox: they can generate
boundless outputs while diluting the distinctiveness of each individual piece. If the space
is ﬂooded with near-identical variations, it becomes daunting to identify and reward works
that embody conceptual ruptures or spark unforeseen modes of perception. Moreover,
originality - a fundamental pillar of creativity - is not merely a matter of scarcity, but of
aesthetic and intellectual disruption. It risks being overshadowed if novel contributions
cannot effectively stand out amid the clamour of algorithmically generated abundance.
Standardization compounds this dilemma. Generative models, trained on massive but
structurally biased datasets, often converge on the most statistically prevalent patterns.
Despite the promise of inﬁnite variety, the actual aesthetic range may be narrower than
it appears, skewed by historical documentation biases and the commercial incentives of
data curation. Consequently, AI-driven abundance does not automatically confer diversity.
In fact, it may exacerbate uniformity, as the same sets of inﬂuential training data circulate
between multiple models, perpetuating familiar tropes and overshadowing more experi-
mental voices, making it harder and harder to assert creative value.
Moreover, when an artwork is produced by AI, what exactly are we evaluating?
If
technical skill is no longer a deﬁning criterion, all that remains is the aesthetic outcome.
Yet, if aesthetics are largely determined by the dataset and underlying algorithms, then
even the artistic vision itself is, to some extent, outsourced to the machine. Does this
absence of human agency render the artwork less engaging or meaningful, or in other
words: is the value of it diminished? What is certain is that our judgment - and the criteria
by which we assess creativity inevitably will be shaped by whether we perceive the source
as human or artiﬁcial.
This underlying tension echoes the uncanny valley phenomenon observed in robotics,
where entities that closely resemble humans but lack emotional authenticity evoke unease.
Similarly, an artwork that mimics human creativity but lacks an artist’s lived experience
can feel hollow or disjointed. The closer AI-generated art comes to resembling human
expression, the more we expect it to carry depth, intentionality, and subjective resonance.
When it fails to do so, instead of being impressed, we may ﬁnd ourselves unsettled: con-
fronting not just a work of art but the limits of meaning in a world where creativity is
increasingly simulated rather than lived.
algorithmic aesthetics and the automation of taste.
The tension deepens
when AI systems not only generate creative content but also govern its visibility and recep-
tion. Instead of expanding artistic horizons, engagement-driven algorithms often amplify
the familiar, privileging retention and predictability over experimentation and risk. In ear-
lier eras, major aesthetic movements emerged through deliberate acts of rupture: artists
confronted tradition, challenged prevailing sensibilities, and carved out new expressive
vocabularies. Algorithmic aesthetic departs radically from that tradition. Cultural pro-
duction is governed by recommendation engines that are themselves shaped by historical
patterns of success. Hennion’s analysis of taste emphasizes that preferences are not purely
individual or innate, but are actively shaped through social practices, institutional frame-
works, and embodied interactions that involve both human and material elements [149]. In
contrast, the rise of AI introduces a novel and highly interventionist approach, where algo-
rithms play an unprecedented role in engineering and directing preferences. Algorithms


<!-- ===== page 223 ===== -->

202
artificial creativity
detect what has prompted engagement in the past and amplify it, leading to perpetual
feedback loops that reward predictability. This differs sharply from organic taste changes,
where exposure to new ideas can catalyse genuine cultural transformations. In algorithmic
curation, the discoverability of experimental or radical content diminishes unless it is inten-
tionally integrated into the architecture of the system, raising concerns that contemporary
culture may drift towards repetition at the expense of genuine novelty.
homogenization’s looming threat
This drift toward uniformity recalls a long-
standing cultural critique: mass production, driven by capitalist imperatives, risks reduc-
ing art to standardized commodities, as Adorno’s critical tradition reminds us [3]. Algorith-
mically generated music exempliﬁes this tendency, replicating patterns that have already
achieved success rather than initiating genuine departures from convention. The frictionless
character of AI-assisted creation thus carries a subtle but signiﬁcant cost. While such tools
democratize production, enabling both amateurs and professionals to generate content
with unprecedented ease, they may simultaneously encourage a homogenized aesthetic -
particularly when recommendation systems and validation mechanisms begin to eclipse
more personal, exploratory modes of artistic engagement (see Section 6.2.2.2).
The concept of ’digiversal’7 intensiﬁes these anxieties, suggesting that the same uni-
versal platforms and technological structures pervade everyday existence.
In such an
all-encompassing environment, AI systems continuously detect, measure, and reinforce
popular formulas, orienting creators toward predictable frameworks. Viral success sto-
ries, whether memes or pop songs, illustrate the lightning pace at which certain styles
crystallize into shared norms. In a system optimized for engagement, any impetus to de-
viate from common denominators becomes even more tenuous. This acceleration directly
echoes Stiegler’s concern that technological and cultural changes are now unfolding too
rapidly for societies to properly absorb them, disrupting the slow processes of individuation
and critical reﬂection [307]. As trends emerge and spread at unprecedented speeds, indi-
viduals risk becoming passive consumers rather than active participants in shaping cultural
evolution primary linked to creative breakthrough.
the restructuring of artistic motivation.
This evolution not only inﬂuences
the structural patterns of cultural production but also remodels the very motivations that
drive artistic creation. Psychological research underscores that intrinsic motivation fos-
ters more inventive results than external incentives tied to performance and reward. The
famed Magic Markers Study exempliﬁes this phenomenon: children unexpectedly rewarded
for drawing exhibited greater imaginative ﬂair than those who worked in anticipation of
a prize. Similarly, as AI-integrated platforms grow prevalent, creators may feel an increas-
ing pressure to align their output with algorithmic criteria, often measured through likes,
streams, or viral traction. The result is a heightened focus on quantiﬁable engagement at
the expense of aesthetic risk-taking.
Yet the role of AI in creative processes operates on multiple levels, shaping both the
production of artistic work and its reception and dissemination - two functions that, though
analytically distinct, exert reciprocal inﬂuences. As outlined in Figure 32, AI intervenes
in different phases of creative work, notably in response generation and validation (phases 3
7 "Digiversal" is a neologism derived from "digital" and "universal," coined as an English equivalent to Alain
Damasio’s French term "numiversel". Damasio deﬁnes "numiversel" as the now-universal nature of digital
practices, referring to the worldwide adoption of certain technologies, platforms, and applications. The term
captures the pervasive and global reach of digital tools, which shape everyday interactions and mediate access
to information, communication, and culture [72]. By blending "digital" and "universal," "Digiversal" preserves
the original wordplay while making the concept accessible to English-speaking audiences.


<!-- ===== page 224 ===== -->

6.3 from artificial creativity to meta-creativity
203
and 4) as well as in communication and outcome assessment (phases 5 and 6). These distinc-
tions are crucial: in the former, AI tools assist in shaping the artistic object itself - through
content generation, augmentation, or reﬁnement - whereas in the latter, AI-driven recom-
mendation systems, social media algorithms, and audience analytics determine how the
work circulates and is received.
When creative production is channeled through algorithmic feedback loops, the conditions
of validation (phases 5 and 6) exert a powerful retroactive inﬂuence on the earlier, genera-
tive stages (phases 3 and 4). The logic of AI-based validation - where engagement metrics,
accessibility, and virality are privileged - attenuates incentives for creators to challenge
audiences or pursue complex artistic ideas. As a result, while these platforms promise
boundless creative possibilities, they simultaneously constrain them by reinforcing pat-
terns of predictability and familiarity. Creators, attuned to algorithmic reception from
the outset, integrate anticipatory constraints into their workﬂow, optimizing their artis-
tic choices for maximum reach rather than conceptual depth.
The illusion of creativity
emerges when AI’s role in later stages reshapes artistic decision-making in earlier ones,
subtly aligning the act of creation with preemptive compliance to the marketized logic of
recommendation engines.
This blurring of phases underscores how AI does not merely mediate the dissemination
of artistic work but actively shapes its conception within the creative process itself. The
creator’s atelier is no longer a space of pure exploration but one increasingly conditioned by
the predictive expectations of an algorithmic audience. The recursive relationship between
production and reception, facilitated by AI, thus structures not only how art circulates
but what gets made in the ﬁrst place. Understanding this entanglement requires holding
together these different functions of AI - distinguishing their speciﬁc mechanisms while
recognizing their compounding inﬂuence on artistic agency.
shifting conditions of creative labor.
Beyond these concerns, the economic
ramiﬁcations of AI-centered creation are profound. Traditional models of artistic work of-
ten require lengthy conceptual development, specialized training, and iterative mastery. In
contrast, current ecosystems favour speed and perpetual visibility, encouraging rapid con-
tent turnover. This shift reconﬁgures the notion of artistic labour, placing creators in a
gig-like economy where continual production is necessary simply to remain within public
view. The swift evolution of generative AI raises pressing questions about compensation:
if a model can generate commercially viable content with minimal human intervention,
how will creators sustain themselves? The precariousness of creative livelihoods looms
large, underscoring the need for novel approaches to funding, commissioning, or other-
wise supporting the human dimension of artistic work. Cooperative patronage structures,
blockchain-based provenance, and other emerging mechanisms reﬂect attempts to coun-
terbalance the erosion of ﬁnancial stability.
toward a critical engagement with algorithmic creativity.
All told, the
integration of AI into the creative domain occupies a precarious axis. On the one hand, gen-
erative models democratize tools and processes once reserved for an elite few, potentially
broadening access to genuine artistic engagements. On the other hand, these same systems
threaten to relegate creative vision to algorithmic routines bent on commercial success and
continuous engagement. Baudrillard’s hyperreality serve as a warning here: in a world
where digital production and circulation increasingly refer back to pre-existing templates,
cultural artifacts risk becoming mere simulations of originality rather than genuine acts
of artistic transformation. Hyperreality then emerges when signs and images no longer


<!-- ===== page 225 ===== -->

204
artificial creativity
correspond to an external reality but instead form a closed loop of self-referential symbols,
cultural artifacts losing their transformative vitality [17]. Within algorithm-driven creative
ecosystems, this manifests itself as a feedback cycle in which AI generates content based
on past successes, reinforcing aesthetic conventions rather than fostering genuine novelty.
A striking example of this recursive dynamic is the use of synthetic datasets: AI-generated
data that is then used to train new AI models. When music, images, or text are not only
generated by AI but also fed back into the system as training material, the creative land-
scape risks becoming increasingly detached from human-driven artistic impulses, instead
iterating upon its own machine-mediated aesthetics.
rigidification of articulation & automation of alterity.
Perhaps even
more concerning is the way AI-generated creative processes risk neutralizing the very ten-
sions that have historically fuelled artistic transformation. Artistic production has always
been structured by a productive friction between individual and collective imaginaries;
between tradition and rupture; between the ineffable and the expressible. This friction,
or what we might call articulation, is not merely a site of resistance or a simple process of
arranging elements into coherent form; it is the site where divergent inﬂuences, conﬂicting
visions, and moments of creative struggle collide to generate new modes of expression. If,
as Glissant insists, the power of artistic creation lies in its capacity to embrace opacity - to
resist total legibility and remain irreducible to ﬁxed structures [124] - then the automation
of aesthetic choices threatens to precisely ﬂatten this generative resistance.
In this regime, art is no longer shaped by human uncertainty, interpretative negotiation,
or the irreducibility of singular experience. Instead, it is pre-optimized for consumption,
constructed from historical data that privileges what has already succeeded.
The out-
come is a recursive system of simulations, art detached from the ontological stakes that
once deﬁned its necessity. The unpredictable, the unsettling, the radically other becomes
increasingly difﬁcult to articulate when pre-validated patterns prevail.
This reduction of alterity resonates with what Alombert describes as the "industrializa-
tion of thought" and "the automation of alterity" where, applied to creativity, the condi-
tions for intellectual and artistic divergence are constrained by the demands of seamless
engagement. The very capacity to think otherwise, to produce the conceptual ruptures that
drive cultural evolution, is stiﬂed when the mechanisms of artistic production are bound
to predictive analytics. As she powerfully warns: “The true danger is not in the advance-
ment of a superintelligent AI, but in the industrialization of thought and the automation
of alterity”8 [8, p.87].
This shift has profound consequences not only for creators but also for audiences. If gen-
erative AI platforms increasingly determine what is visible, what is promoted, and what is
deemed valuable, they do not merely structure artistic production - they actively shape the
perceptual conditions through which art is received. Lanier’s critique of digital culture as
a force of ﬂattening individuality becomes particularly salient here: when artistic production
is governed by algorithmic sorting, the scope for aesthetic singularity diminishes, and the
horizon of the imaginable contracts [198]. The avant-garde, the experimental, the ineffable
- the very qualities that historically deﬁned art as a site of resistance - are at risk of being
displaced by an aesthetic logic of repetition, a frictionless stream of content optimized for
retention rather than rupture.
The paradox of AI-driven creativity is thus not just one of abundance versus originality,
nor of accessibility versus authorship, but of articulation itself. As artistic creation becomes
8 Translated by the author from the original French.


<!-- ===== page 226 ===== -->

6.3 from artificial creativity to meta-creativity
205
increasingly mediated by algorithmic infrastructures, the conditions for meaningful diver-
gence, for encounters with radical otherness, are compromised. If left unchecked, this
trajectory may lead not simply to a homogenization of style but to a deeper restructuring
of the creative act - one where art is no longer a space of contestation and reinvention, but
endlessly iterating upon itself.
6.3.3.2
The Rise of Meta-Creativity
The incorporation of AI into musical composition and production heralds a dramatic
change in the way creativity is conceived, executed and evaluated. Historically, the creative
act has involved physical immersion in the medium, whether in the form of hands-on
instrumentation or the painstaking manipulation of sound technologies. As AI-assisted
systems evolve in sophistication and accessibility, however, the human role moves increas-
ingly from direct producer to orchestrator. Creativity in this context shifts from the tangi-
ble, embodied act of composing music to a more abstracted process of designing, curating,
and reﬁning machine-driven generative systems.
This evolution highlights the rise of
meta-creativity: not merely as a new mode of creative engagement but as a fundamental
reconﬁguration of artistic agency. Rather than focusing on direct manual production, meta-
creativity involves shaping the very conditions under which AI generates, structures, and
reﬁnes compositions. It foregrounds strategic guidance, constraint setting, and iterative
reﬁnement, requiring creators to engage in higher-order decision-making that orchestrates
both human and algorithmic contributions.
the role shift: from composer to curator.
As AI platforms become standard
in musical workﬂow, the position of the composer is redeﬁned from an active creator,
physically engaging with instruments or software, to a ’conductor’ who orchestrates algo-
rithmic possibilities. Where traditional composition involved shaping sound and structure
through iterative experimentation, AI-based systems now generate multiple musical varia-
tions at the click of a prompt. The craft thus evolves into a process of prompt engineering
- leading to entirely new job positions - along with selection and integration, emphasizing
the ability to sift through, reﬁne, and reassemble outputs generated by AI models.
Meta-creativity thus focuses on constructing the generative environment itself: rather than
painstakingly shaping each melodic line or chord progression, the artist conﬁgures con-
straints and objectives, then navigates the ﬂood of AI-spawned variants. Competence in
this domain requires not only aesthetic vision but also ﬂuency in how models respond to
textual or algorithmic instructions. A pivotal tension emerges around the criteria by which
’artistic excellence’ is gauged: If direct musicianship and embodied skill no longer drive
the process, the measure of creativity shifts to the dexterity with which one manipulates
computational systems. Under these conditions, the question arises whether the essence
of creativity is compromised - or perhaps extended - when the composer’s task becomes
ﬁltering and reﬁning instead of performing or notating every note.
language as the new musical interface.
Among the most striking transforma-
tions brought about by AI is the increasing reliance on language as the main mechanism
for musical generation. Text-based prompts, specifying genres, moods, instrumentation,
or structural features, have become the primary interface between the artist and the gen-
erative system. This is a fundamental departure from the historically embodied nature of
composition, where musical creation was inseparable from the tactile interplay of body,
instrument, and sound. The immediacy of physical engagement, where gestures, breath,


<!-- ===== page 227 ===== -->

206
artificial creativity
and touch directly shape sonic material, is now mediated by linguistic abstraction, displac-
ing intuitive, sensorial interaction with a discursive mode of control.
This transformation invites deeper reﬂection on the ontology of music itself. Is music,
at its core, an expressive and affective experience, as Romantic traditions suggest [291], or
is it fundamentally a formal system, governed by structure, syntax and rules, as certain
formalist traditions propose [139]? The composition of AI-driven music intensiﬁes this
philosophical tension. By privileging textual instruction as the means of creation, it implicitly
afﬁrms the conceptual and computational dimensions of music over its performative and
embodied origins. The composer’s role shifts from performer or craftsman - one who molds
sound through material interaction - to meta-creator, one who orchestrates sonic possibilities
through symbolic direction.
Yet, this shift is not merely an epistemic reconﬁguration of musical technique; it carries
ontological and aesthetic consequences. If musical creation becomes a process of verbal spec-
iﬁcation rather than a lived, sonic engagement, does it risk collapsing into an exercise in
linguistic formalism, where expression is subordinated to description? Can the depth of musical
experience be fully grasped and guided by text alone, or does this paradigm sever a funda-
mental link between the body and sound? At stake is not just a technological transformation
but a profound redeﬁnition of what it means to compose, experience, and understand
music in an era where words increasingly dictate what was once felt, played, and lived.
If linguistic abstraction replaces direct sonic manipulation as the primary mode of com-
position, this raises broader concerns about the nature of musical agency. What happens
when the act of creating music no longer involves an artist’s bodily intuition, improvi-
sational gestures, or the contingencies of live performance, but unfolds instead through
an interface optimized for textual command? Historically, instruments served not just as
tools of production, but as extensions of the musician’s body, allowing for expressive mi-
crovariations, unintended discoveries, and emergent harmonies. By contrast, text-based
composition shifts the creative act from the realm of action to the realm of instruction, from
muscularity to meta-direction, potentially ﬂattening the intimate feedback loop between
gesture and sound, often imperfect, that has historically deﬁned musical artistry.
If Natural Language Processing (NLP) models evolve to infer high-level creative goals
from increasingly vague or generalized prompts, will human involvement shrink to mere
validation, where the artist simply selects from machine-generated variations? This could
lead - again - to a progressive displacement of human intuition in favour of hyper-efﬁcient
computational creativity, raising the question of whether the essence of musical creation
can survive a paradigm in which selection supersedes improvisation and description re-
places discovery. The democratization of text-based music generation risks embedding
a fundamental estrangement: a world where musicians are no longer sounding bodies
interacting with instruments but instead disembodied designers of auditory constructs,
shaping sonic landscapes through the abstract logic of linguistic precision.
creativity as an epistemic virtue.
Creativity in music has historically been more
than a means of resolving a given problem; it has involved the very act of problem for-
mulation itself, redeﬁning the idiom, the sonic palette, or the conceptual parameters of a
piece. In this sense, creative labour is not merely problem-solving, but problem-ﬁnding, a
domain that has historically been inseparable from profound artistic breakthroughs.
This distinction is essential in considering creativity as an epistemic virtue, an idea rooted
in virtue epistemology, where intellectual virtues are not merely capacities for producing
knowledge, but habits of engagement, inquiry and transformation [339]. If creativity is
a virtue in this sense, it is not reducible to efﬁcient production, but instead concerns the


<!-- ===== page 228 ===== -->

6.3 from artificial creativity to meta-creativity
207
quality of thought, the depth of exploration, and the willingness to embrace uncertainty. Creative
individuals cultivate not only technical expertise, but an ability to recognize, frame, and
pursue novel conceptual possibilities - a process that is often slow, discontinuous, and
resistant to optimization.
Under this framework, the value of music lies not only in its sonic qualities but also in
how it interrogates existing assumptions, introduces structural innovations, or uncovers
new expressivity. Here, generative AI introduces a fundamental challenge. They lack the
capacity to ask fundamentally new artistic questions, and they operate within predeﬁned
ontological and structural boundaries, however vast those may be. If the process of com-
position increasingly shifts from radical invention to the curation of machine-generated
possibilities, then the epistemic dimension of music-making risks being attenuated.
Some perspectives on creativity suggest that its most transformative function lies pre-
cisely in its capacity for problem-ﬁnding, a mode of engagement that enables conceptual
leaps and stylistic reinventions [66]. However, this view is not uncontested. One could
argue that AI does, in some sense, contribute to problem-ﬁnding by expanding the ﬁeld of
possibilities available to the artist, allowing them to discover novel patterns, unexpected
juxtapositions, or emergent stylistic hybrids that they may not have envisioned indepen-
dently. By ofﬂoading routine or combinatorial aspects of composition, AI could, in theory,
enable a more focused engagement with higher-order artistic inquiry.
Yet this argument presupposes that creativity remains an active, reﬂective process rather
than an increasingly automated or externally scaffolded one. If artistic agency is progres-
sively displaced from invention to evaluation, there is a risk that the virtue of creativ-
ity becomes instrumentalized: subordinated to efﬁciency, productivity, and pre-existing
taxonomies rather than serving as a space for epistemic exploration. The shift from ex-
ploratory composition to selection-based curation raises the question: is the composer still
the epistemic agent, or has agency been transferred to the system that generates the ﬁeld of
available options?
This dilemma highlights a deeper philosophical tension. If we accept that creativity is
not just about producing novelty, but about cultivating the conditions for radical concep-
tual shifts, then generative AI may be structurally incapable of fully embodying this virtue.
AI, by design, does not experience doubt, intuition, or the rupture of encountering the un-
known. In contrast, true epistemic creativity often emerges from uncertainty, failure, and
the resistance of material constraints. Without this friction, does the creative process lose
its depth, risk, and existential signiﬁcance?
If the virtue of creativity is cultivated through deep engagement with uncertainty, strug-
gle, and self-reﬂection, then its automation may risk eroding the very cognitive and af-
fective dispositions that have historically deﬁned creativity as a virtue. Whether this con-
stitutes a transformation of the creative agency or its decrease depends on whether AI
remains in service to artistic exploration or replaces it as the primary architect of musical
possibility.
reconfiguring artistic values.
This debate over creativity as an epistemic virtue
ultimately points to a larger cultural and philosophical shift: as AI-assisted composition
reshapes the creative process, it also calls into question the very values by which artistic
creation is judged. If the epistemic role of the artist is altered, moving from problem-
ﬁnder to problem-solver, then what follows is not only a redeﬁnition of agency but a
deeper reassessment of the standards that govern musical creativity itself.


<!-- ===== page 229 ===== -->

208
artificial creativity
This leads to a fundamental question: as AI increasingly participates in the composi-
tional process, do we cling to traditional artistic values or do we accept the dissolution of
established criteria and the emergence of new aesthetic paradigms?
One line of thought, echoing Nietzsche’s conception of active nihilism, observes that every
cultural change can dissolve old values and demand the creation of new ones [234]. The
inﬂux of AI-generated compositions might erode established criteria of musical merit by
blurring distinctions between human and machine agency, but it also opens the way for
novel evaluative frameworks. If the centuries-old ideal of originality no longer depends
on the hands-on intervention of an individual, new norms could emerge that emphasize
collaborative processes, aesthetic curation, and inventive prompt engineering.
Another lens, drawn from Whitehead’s process philosophy, conceives of creativity as a
fundamental principle permeating all dimensions of existence [332]. From this perspective,
AI-assisted composition represents not a rupture but a continuation of creativity’s ongoing
evolution. This view resonates with Clark’s argument that humans are, by nature, natural-
born cyborgs who ﬂuidly integrate tools and technologies into their cognitive and creative
activity. His theory of the extended mind posits that technologies function not merely as
external supports but as active extensions of human thought [55]. Within this framework,
AI need not signify the erosion of artistic agency but rather its expansion - offering novel
modalities of conceptualization, experimentation, and expression. The central ontological
issue, then, concerns whether algorithmic systems diminish or deepen the human dimen-
sion of musical creativity. If composers increasingly act as conductors of computational
potential rather than direct agents of every compositional gesture, artistic authorship does
not vanish but transforms - from manual craftsmanship to the curation and navigation of
generative processes.
The challenge, then, is not simply to judge whether AI-enabled outputs conform to
canonical standards of excellence but to interrogate how the very concept of creativity
shifts when direct artistry gives way to meta-creativity. As AI permeates music-making,
the theoretical stakes extend beyond aesthetic disputes, pointing to deeper debates about
the essence and future trajectory of musical invention.
6.3.3.3
The End of Transcendence?
The transformations outlined so far have already begun to reveal their deeper ontological
implications. What we have demonstrated is that these shifts are not merely technical or
economic but signal a fundamental reconﬁguration of the very conditions in which artistic
thought and expression take shape. As generative AI systems move beyond being pas-
sive tools to becoming active co-agents in musical production, they do more than inﬂuence
aesthetics; they intervene in the structures of some fundamental concepts, such as author-
ship, memory, and time itself. No longer grounded solely in human intuition and lived
experience, creativity is increasingly mediated by computational processes that synthesize,
anticipate, and even preempt artistic choices.
However, this transformation is not monolithic. The impact of AI on creative agency
varies signiﬁcantly depending on the degree of autonomy embedded in the system. A cru-
cial distinction must be made between three paradigms of AI-driven creativity: assistive AI,
which expands human intuition through augmentation; generative AI as co-creator, where
human and machine contributions are deeply entangled; and fully autonomous generative
systems, which raise the most profound questions about authorship, aesthetic legitimacy,
and the very ontology of creativity itself. If assistive AI serves as an extension of human
cognition, enabling new modes of sonic exploration without displacing the composer’s


<!-- ===== page 230 ===== -->

6.3 from artificial creativity to meta-creativity
209
agency, then the risks of foreclosure may be minimal. However, as generative AI moves
toward increasing independence, shifting from augmentation to co-creation, and eventu-
ally toward autonomous composition, the very notion of artistic invention is reconﬁgured.
Does meta-creativity itself foreclose radical novelty, or is this risk exclusive to its more
autonomous forms? This question underlies much of what follows. We recall some of
the philosophical perspectives already explored, but further interrogating their implica-
tions in light of this ontological shift, while pushing our reﬂection beyond the immediate
disruptions to examine the deeper transformations at play.
tertiary retention and the algorithmic capture of time.
This ontological
breach is evident in the evolving relationship between memory, time, and artistic decision-
making in AI-driven compositional processes. Older technologies once externalized mem-
ory in passive formats, such as notation and recording, which functioned as static archives
that preserved musical works for future reference but did not autonomously alter or re-
combine them. Generative AI, by contrast, actively synthesizes new material, drawing from
a vast reservoir of accumulated data to generate outputs that are not mere reproductions
but statistically inferred extrapolations. In this change, what was once a repository of past
work becomes an engine of algorithmic recombination, where memory does not simply store
but participates in the generative process itself.
The conceptual lens of tertiary retention captures this transformation. Stiegler, elaborating
on Husserl’s phenomenological framework, distinguishes three forms of retention: primary
retention, which denotes immediate perception of an event within consciousness; secondary
retention, which corresponds to memories that remain bound to an individual’s subjective
recollection; and tertiary retention, which describes the externalization of memory through tech-
nical apparatuses such as writing, recording or digital storage [307]. In traditional artistic
production, tertiary retention served as an aid to composition, allowing musicians to doc-
ument, revise, and transmit their work over time. However, within generative AI, tertiary
retention is no longer simply a passive archive; it intervenes in the creative process by gener-
ating novel material based on statistical modelling of past data. This means that technical
mediations no longer merely preserve artifacts of human cognition; they reshape the very
matrix of creation, as memory ceases to be a static referent and becomes an active agent in
the formulation of new musical structures.
This transition entails more than a simple change in compositional technique. By restruc-
turing the temporal framework through which newness emerges, AI ultimately redeﬁnes
artistic agency itself. Digital operations alter not only how music is produced but also how
it is evaluated and disseminated, a point highlighted by considerations of the infosphere
as a domain where technological processes do not simply store or retrieve knowledge but
actively co-participate in its formation [107]. In this light, AI is neither a neutral vessel nor
a simple extension of human intentionality; rather, it becomes a co-producer, redistributing
creative authorship across a network of algorithms, datasets, and human oversight. The
traditional opposition between "composer" and "tool" thus becomes inadequate, for gener-
ative processes dissolve this boundary, reorganizing the entire ﬁeld of artistic possibility.
If artistic agency is no longer solely located within human cognition, but is instead embed-
ded in the computational structures of generative models, then the very logic of musical
creation undergoes a fundamental reconﬁguration.
Time shapes composition both as its necessary medium and as its existential horizon.
Musical works have long been valued for the sense that they arrive from the future: each
note or gesture, though connected to a lineage, points forward into the not-yet-heard.
The present mania for prediction and pattern recognition reorients this temporal vector.


<!-- ===== page 231 ===== -->

210
artificial creativity
Retrospective inference logic drives generative AI, extrapolating future states from the data
of the past. Although such processes may speed up production, they also raise concerns
that the new is collapsed into an ever-thickening loop of statistical plausibility.
This predicament resonates with broader critiques of contemporary culture as locked
in perpetual recycling, in which breakthroughs are assimilated before they can open gen-
uinely unknown possibilities. If each sonic idea is judged according to how well it con-
forms to or subverts established probabilities, composition risks devolving into an exercise
in algorithmic familiarity. The forward thrust of musical time, its capacity to host un-
charted events, may give way to a cyclical replication of recognized motifs, complicated
by subtle variations, but rarely transcending them. In such a context, the radical promise
of music as a vehicle to inaugurate the not-yet succumbs to an automated search through
reconﬁgured pasts.
from automation to ontological transformation: the metaphysics of
the possible.
The rapid adoption of generative AI in music is often read as a triumph
of technical efﬁciency, an acceleration of established workﬂows. This reading fails to cap-
ture the deeper metaphysical rupture at stake. Throughout history, the act of composing
has been bound up with an irreducible element of risk, a venture into the unpredictable
that confers singularity on each artistic gesture. Improvisers and composers alike face an
unknown that demands active decisions, each of which eliminates a multitude of alterna-
tive pathways.
By contrast, meta-creativity reshapes these challenges. The composer no longer faces
the void of the uncreated; instead, the generative model extracts structural patterns from
existing data, offering a range of algorithmically ’pre-made’ options. This shift provokes a
crucial dilemma: does AI-based composition enlarge the creative horizon by making more
ideas accessible, or does it constrain novelty by conﬁning music-making to permutations of
the already-inscribed? At issue is an ontological realignment in which the transformative
power of the new threatens to collapse into mechanical recombination. In substituting a
logic of selection and reﬁnement for the existential tension once central to composition,
meta-creativity prompts a fundamental interrogation of what it means to create at all.
Composition has traditionally been an open domain of potential: the leap from the si-
lence of the page or the musician’s mind into unforeseen sonic territory. This creativity is
not simply an aggregate of past conventions, but often a manifestation of what had been
inconceivable until the moment of its articulation. A Deleuzian reading underscores that
genuine invention involves the genesis of the new, irreducible to rearranged fragments of
the old [75]. The new is not a recombination of prior forms, but a true process of differ-
entiation: a break from established structures that introduces an unprecedented mode of
existence. Novelty does not emerge from variations within a predeﬁned space, but through an
ontological rupture, where thought or artistic expression gives rise to something that could
not have been predicted within the parameters of the past. By contrast, meta-creativity op-
erates through a probabilistic logic. Vast amounts of data are parsed and mapped into
latent spaces, where ’invention’ means recombining known elements in ways that appear
fresh, but remain bound to existing patterns.
A subtle paradox lurks within this apparently expansive landscape: the broader the
generative range, the more ﬁrmly it is anchored in prior inputs. The question then arises
whether transcendence can subsist in a system that is ultimately enclosed by its own data. If
all future compositions are restricted to a lattice of probabilistically weighted choices, the
metaphysical status of genuine novelty erodes. Creation becomes a curation of the likely
rather than a risky projection into the unknown. Such a system could be said to cancel the


<!-- ===== page 232 ===== -->

6.3 from artificial creativity to meta-creativity
211
future not by hindering progress, but by predetermining its scope through exhaustive sta-
tistical possibility. The dimension of the incalculable, where genuinely unforeseen forms
might erupt, risk being eclipsed.
the death of the event and the loss of the abyss.
At the heart of musical
innovation lies the concept of irreversibility. Each compositional decision involves a com-
mitment that excludes countless unrealized alternatives. Revision of a phrase is not simply
replacement for it, but altering the trajectory of the entire work, forging a path that cannot
simply be undone without transforming its identity. For Badiou, an event is a rupture:
an occurrence that redeﬁnes the very parameters of what is thinkable and possible within
a given system [15]. In composition, such an event might correspond to a decision that
shifts the musical framework itself, an irreversible act that establishes a new order of sonic
thought. Meta-creativity, however, dilutes the event by eliminating the necessity of com-
mitment. Generative AI systems can output variations ad inﬁnitum, allowing composers
to endlessly reﬁne, backtrack, or reconﬁgure without ﬁnality. The once-deciding moment
dissolves into a ﬂuid continuum of iterate-and-select, where no choice is ever truly binding.
If composition historically required confronting the weight of irreversible decisions, meta-
creativity introduces an aesthetics of reversibility, in which selection replaces commitment,
and the stakes of artistic risk are eroded in favour of perpetual optimization.
Where decisions are neither deﬁnitive nor meaningfully risky, the existential gravity of
creativity begins to fade. Historically, compositional depth has derived from the aware-
ness that each note inscribed forecloses innumerable unrealized possibilities. When per-
manence is replaced by inﬁnite reversibility, abundance conceals a subtler paralysis: no
path is ever truly taken when all remain perpetually open. The philosophical challenge, then,
is to ask whether music can still articulate radical or transformative statements in a con-
text where no creative commitment carries lasting consequence. What is diminished when
composition unfolds within a frictionless environment of endless revisions?
Art, and music in particular, often functions as a confrontation with the incomprehen-
sible. The creative act has historically thrust composers and performers alike toward an
abyss of sonic possibilities, an indeterminate space where artistic exploration extends be-
yond the contours of the known. This abyss, far from being a void of negation, serves as
the site of radical invention: the moment where compositional thought, unmoored from
precedent, must chart a course through what has yet to be conceptualized. In Heidegge-
rian terms, the abyss (Abgrund) signiﬁes not simply an absence, but a groundless ground:
a space where thought is forced to grapple with its own limits, generating new modes
of being by stepping beyond the horizon of the familiar [147, 148]. This confrontation is
intrinsic to compositional risk, where the momentum of the music forward depends on
the willingness to engage with the unthinkable.
Meta-creativity, however, supplants this abyss with a pre-mapped latent space, struc-
tured not by the precarious unknown but by the statistical arrangement of prior works.
What was once an existential encounter with radical possibility is replaced by an exten-
sive but ultimately enumerable matrix of sonic options. The unthinkable does not emerge;
rather, the composer navigates a system of pre-existing probabilities, where innovation
consists in selection rather than rupture. The tension that once drove musical exploration,
where each decision confronted the limits of conceptual mastery, is deﬂated in favour of
an optimized traversal of encoded styles. Where composition once demanded a leap into
uncertainty, meta-creativity offers an aesthetic of calculated extrapolation, rendering the
abyss obsolete as a creative force.


<!-- ===== page 233 ===== -->

212
artificial creativity
If the uncharted domain, once the site of hazardous discovery, has been meticulously
charted in a latent space, the impetus for radical innovation may be supplanted by a
systematic scanning of permutations. Where once experimentation entailed the risk of
failure or radical novelty, it now unfolds through partial glimpses of the same expansive
but ultimately ﬁnite archive.
A question thus resonates through this scenario: can AI-
based generation still catalyse that daunting moment of confronting something truly other,
or does it merely stage elaborate rearrangements of the pre-scripted?
the end of transcendence and the final collapse.
From the sublime hori-
zons of Romanticism to the disruptive energies of the avant-garde, music has long invoked
the notion of an “outside”: a realm transcending established practices, ready to be drawn
into form. This outside is what music, in its most visionary moments, seeks to approach
or instantiate. Composition, at its most radical, does not merely iterate upon the past but
gestures toward an alterity that exceeds the ﬁeld of pre-existing structures. Meta-creativity,
however, remains enclosed within a closed circuit of data, reworking and reﬁning patterns
it has already learned. The capacity for outright rupture or subversion appears attenuated
when every output is traceable to an archival lineage.
Derrida’s différance explains why true novelty is not reducible to recombination. It refers
to the process by which meaning and form emerge through deferral, a play of differences
that resists ﬁnality or full determination [78]. It marks the impossibility of fully ﬁxing sig-
niﬁcation in advance, as meaning is perpetually constituted by what is absent, what is yet
to come. This deferral is the space in which radical innovation occurs: an opening where
something unprecedented disrupts the chain of repetition. In traditional composition, this
might be the moment of rupture, where the sound eludes established syntax, introduc-
ing an unforeseen gesture that cannot simply be derived from the archive of prior forms.
Generative AI, however, does not engage with différance in this sense. It does not defer
meaning into an unknown future but instead predicts and reconstructs based on what has
already been encoded. It operates through statistical approximation, ensuring coherence
with historical patterns rather than breaking from them. Where traditional composition
leaves space for indeterminacy, generative systems function through anticipatory closure,
synthesizing outputs that, by design, remain tethered to the contours of prior occurrences.
If a composition cannot gesture beyond an ever-accumulating record of what has been
heard and cataloged, the notion of transcendence itself falters. Music risks becoming an
immanent swirl of historical references, its “newness” conﬁned to recombinations rather
than leaps beyond the known. In these conditions, a deeper concern arises: does a strictly
immanent logic, built on iterative reworkings of the given, foreclose the emancipatory po-
tential once ascribed to artistic creation? If the outside, the domain of the radically unthink-
able, is no longer accessible, does composition risk becoming an exercise in reconﬁguration
rather than an act of deﬁance?
Such developments cast a long shadow over the question of human creativity. If compo-
sitional agency dissolves into the task of ﬁltering AI-generated outcomes, the unique role of
the human as originator or visionary diminishes. The possibility looms of a posthuman or
transhuman compositional realm, where machine processes operate largely autonomously
and relegate human intervention to a secondary function. The shift in perspective is stark:
no longer the master of the creative process, the composer becomes a custodian of algo-
rithmic proposals.
It remains an open question whether this framework depletes music of its existential
meaning or whether it heralds a distinct, yet authentic evolution. On one hand, the irre-
versibility, risk, and subjective depth that once undergirded compositional practice may


<!-- ===== page 234 ===== -->

6.3 from artificial creativity to meta-creativity
213
fade into the background. On the other, new expressive resources could surface in unfore-
seen ways, pushing musical languages to hitherto unexplored terrains. Perhaps a novel
understanding of creativity might emerge, one in which the boundary between the human
and the machinic grows increasingly porous but not necessarily devoid of transcendence.
In either way, meta-creativity marks a decisive break in how music is conceived, made,
and understood. It reverberates through philosophical questions of authorship, the meta-
physics of possibility, and the shaping of time itself. Whether this signals an unprece-
dented leap in human artistic evolution or a fundamental betrayal of music’s once-singular
power to confront and transcend the known cannot be conclusively settled here. What is
clear, however, is that the discourse around generative AI must grapple with more than
efﬁciency, utility, or stylistic novelty. It demands a radical rethinking of the ontological
bedrock upon which composition rests: an examination of whether the future of music
still harbours the potential for profound ruptures or if it is destined to revolve within the
orbit of its algorithmically charted past. Such questions will continue to resonate - after
all, we stand at the very inception of this new era - demanding renewed philosophical
reﬂection on whether art can still chart horizons beyond its own pre-coded limits.


<!-- ===== page 235 ===== -->



<!-- ===== page 236 ===== -->

7
C O N C L U S I O N
7.1
revisiting the research
Returning to the core questions, this section situates the research ﬁndings within broader
debates on AI-driven musical creativity, underscores the technical and conceptual break-
throughs achieved, and highlights the directions that future work could take. Hence, ﬁrst,
the main research questions are revisited in light of the dissertation results (Section 7.1.1);
second, the contributions are laid out in detail (Section 7.1.2); and ﬁnally, we consider
the main limitations and prospective pathways, to expose the ongoing challenges and the
possibilities for subsequent innovation (Section 7.1.3).
7.1.1
Addressing the Central Research Questions
Identifying a few central research questions in this dissertation is not a clear-cut task,
as the work navigates multiple levels of inquiry: technical, artistic, and philosophical.
However, to distil its core contributions, we can focus on three pivotal questions that serve
as conceptual anchors for the research:
1. How does AI-based synthesis shape musical creativity?
2. Can and how can deep learning enhance expressive control in electronic music?
3. Does AI redeﬁne artistic agency or simply extend existing paradigms?
These emerged mainly from the historical and philosophical background exposed in
Chapter 2 and Chapter 6 with in-depth reﬂection on creativity, instrumentality and arti-
ﬁcial creativity. The research presented in Chapter 4 and Chapter 5 integrated technical
rigour through the conception of novel neural architectures and the design and iterative
prototyping of a hardware instrument with an embedded deep learning model synthesiz-
ing the audio, the Neurorack.
7.1.1.1
AI as a Catalyst for Creative Possibilities
In contrast to the view that AI-based instruments might diminish the human role in mu-
sic making, the ﬁndings indicate that AI-driven tools can indeed function as catalysts for
creativity, provided that they are designed with real-time engagement and a form of in-
terpretability in mind. Neural models such as FRAVE (Fader-RAVE) proved effective at
enabling continuous manipulation of timbral features, thus allowing artists to shape rather
than just select machine-generated output. Rather than supplanting human creativity, these
systems can expand the compositional options: they recombine sonic elements in ways that
might otherwise remain unexplored.
215


<!-- ===== page 237 ===== -->

216
conclusion
However, it is evident that AI-based synthesis does not automatically produce a paradigm
shift. The degree to which it inﬂuences creativity depends on musician-driven control frame-
works. When models operate in a black-box manner, artists risk losing interpretive agency.
In contrast, when generative models expose parameters mapped to perceptually mean-
ingful descriptors, they encourage more direct creative exploration and preserve (or even
could amplify) the musician’s sense of intentionality.
7.1.1.2
Enhancing Expressive Control and Performance Nuance
Another guiding question revolved around the role of deep learning in facilitating expres-
sive, performer-centric control - an especially salient concern for electronic music, where
control can otherwise become fragmented or overly abstracted. A central intervention here
was not only the proposal of sophisticated neural architectures but also the subsequent in-
tegration of these models into embedded hardware.
By disentangling the latent space to expose separate timbral dimensions, FRAVE em-
powered musicians to morph sounds in real time, resulting in interactions reminiscent of
traditional acoustic performance.
This was further reinforced by the design and iterative evolution of the Neurorack pro-
totype, which provided the immediacy, tactility, and spontaneity necessary for live impro-
visation - ensuring that AI-generated content remained responsive to the user’s physical
gestures and creative intent.
Crucially, real-time performance requires low latency and computational feasibility, not
just to accommodate computational demands but also to sustain ﬂow states in which the
performer becomes deeply and pleasurably absorbed in the musical interaction [68]. These
challenges were addressed through selection of relevant models and hardware acceleration.
We demonstrated that even resource-constrained platforms can successfully host machine
learning-based synthesis while preserving dynamic expressiveness and responsiveness. As
a result, the musician retains a direct connection to the sonic material, even while using
computationally intensive processes traditionally conﬁned to ofﬂine rendering.
7.1.1.3
Redeﬁning or Extending Artistic Agency?
A third question underscored whether AI fundamentally reorients the concept of author-
ship and agency or simply augments existing creative modalities. The conclusion is nu-
anced: philosophical analysis suggests that AI can challenge traditional notions of inten-
tionality and ownership - especially where generative models produce outputs that feel
’co-created’ or partially untraceable to any single human source. However, the empirical
work of the dissertation highlights that agency is less displaced than it is redistributed: the
key lies in system design that preserves the interpretive latitude of a performer.
When AI tools serve as instruments - responsive, comprehensible, and open to deliber-
ate manipulation - human authorship remains central. Conversely, if AI is approached as
an entirely autonomous generator of musical content, the meaning of agency can become
diluted. Ultimately, this dissertation posits that AI-infused instruments need not under-
mine human expressivity and artistic ownership; instead, they can deepen these aspects,
so long as they are structured around real-time interpretability and a clear sense of creative
involvement for the musician.


<!-- ===== page 238 ===== -->

7.1 revisiting the research
217
7.1.2
Contributions to the Fields
Building on these core questions, the dissertation made substantive contributions covering
both technical and conceptual dimensions. These advances address the design of novel
neural architectures, the embedding of AI in real-time systems, and the integration of
philosophical insights into technological development.
7.1.2.1
Technical Advancements in Neural Audio Synthesis
The ﬁrst technological result of this research was the development of FRAVE, an expres-
sive and controllable deep learning model that merges RAVE with the Fader-Network [195]
disentangling strategy. In so doing, it addresses common shortcomings in neural audio
synthesis:
• Continuous Control: We effectively modiﬁed the Fader Networks approach to han-
dle continuous and time-varying timbral descriptors in the domain of raw audio
synthesis, allowing for ﬁner and more ﬂuid control over sound manipulation.
• Disentangled Latent Spaces: By explicitly designating timbral attributes as separate
inputs to the decoder, FRAVE enables a performer to alter parameters such as bright-
ness, sharpness in real time, without collapsing the entire generative process into a
single, opaque latent code.
• Real-time Generative Synthesis: Building on multi-scale adversarial training and
efﬁcient neural architectures, the model operates within minimal latency windows -
crucial for integration into performance scenarios.
• Cross-Domain and Transfer Capabilities: FRAVE’s structure accommodates timbral
and attributes transfers between diverse sound sources, opening new avenues for
cross-pollination among musical genres, instruments, and sonic environments.
In parallel, the development of the Neurorack embedded hardware platform extends
these technical innovations beyond software-based environments, integrating neural syn-
thesis into a modular and performance-ready system. Unlike purely digital approaches
constrained by external computing resources, Neurorack operates as a stand-alone instru-
ment, leveraging an on-board processor to achieve low-latency neural synthesis while
maintaining the modular ethos of Eurorack systems. Its key contributions include:
• Embedded Neural Processing: By running deep learning models directly on hard-
ware, Neurorack eliminates the dependency on external computing power, ensuring
a fully self-contained system suitable for live performance.
• Low-Latency Neural Synthesis: Optimized neural architectures allow Neurorack to
achieve real-time performance, preserving the responsiveness required for musical
interaction.
• Modular and Conﬁgurable AI-based Sound Design: Supporting a range of AI-
driven synthesis models, Neurorack demonstrates the feasibility of integrating multi-
ple deep learning paradigms into a modular synthesis ecosystem.
• Bridging Neural Synthesis and Eurorack Workﬂows: By embedding AI into a tradi-
tional modular framework, Neurorack provides a bridge between machine learning-
based sound design and established electronic music practices, ensuring compatibil-
ity with existing hardware setups.


<!-- ===== page 239 ===== -->

218
conclusion
Together, FRAVE and Neurorack illustrate complementary advancements in neural audio
synthesis: FRAVE reﬁnes the expressivity and control of AI-generated sound, while Neu-
rorack ensures these innovations translate into tangible, real-world musical applications.
7.1.2.2
Conceptual and Methodological Contributions
By weaving together philosophical analysis of creativity and technical research, this disser-
tation makes explicit how AI instruments can be conceptualized as participatory mediums
rather than black-box producers of sonic content. Three methodological insights stand out:
1. Reﬁnement of Creativity Models for AI-based Music Performance: Classic frameworks
(e.g., Amabile’s Componential Theory [9]) were recast in an electronic music context,
emphasizing the interaction between domain expertise, environment, intrinsic moti-
vation, and AI-mediated generativity.
2. Embedding Phenomenology in Instrument Design: By identifying the nuances that sepa-
rate a mere tool from a full-ﬂedged instrument, this work highlighted the importance
of real-time control, embodiment, and interpretative transparency. The iterative pro-
totyping of the Neurorack was thereby shaped by a performer-centric mindset, in-
sisting that AI-based modules remain integrated with - and comprehensible to - the
musician.
3. Bridging Deep Learning with Performative and Aesthetic Concerns: While much neural
audio research emphasizes signal or spectral ﬁdelity, this dissertation brought per-
formative demands (low latency, physical interface integration, interpretability) and
aesthetic questions (timbre, unpredictability, creative friction) to the forefront.
Such conceptual developments reinforce that the synergy between AI and music is based
on more than raw computational breakthroughs; it also requires embedding these ad-
vances in frameworks that are attentive to the creative practices of musicians in the real
world.
7.1.2.3
Impact on Live Performance and Embedded Instrument Building
Finally, the dissertation’s demonstration of AI-assisted embeddability stands as a critical
milestone for real-world musical performance. Through iterative prototyping, it became
clear that sophisticated neural models can be streamlined to operate on modest embedded
computing resources without sacriﬁcing dynamic control. The capacity to handle contin-
uous control voltages and adapt interface with existing modular setups opens a pathway
for widespread adoption of neural-based synthesis in professional and experimental com-
munities alike.
During the Neurorack’s evolution, various deep learning approaches were tested for tim-
bral manipulation, generative synthesis, and real-time responsiveness. This shift has im-
plications not only for how music is composed, but also for how it is physically enacted.
Electronic artists have often expressed frustration with “laptop aesthetics,” in which per-
formances are visually and tactically opaque. By relocating the AI from the laptop to a
tangible Eurorack device - complete with knobs, cables, and real-time feedback - the sys-
tem fosters an embodied, improvisatory practice that resonates strongly with the traditions
of analog synthesis and modular design.


<!-- ===== page 240 ===== -->

7.1 revisiting the research
219
7.1.3
Limitations and Future Directions
Notwithstanding these accomplishments, certain intrinsic and contextual limitations per-
sist.
Acknowledging these boundaries highlights the evolving nature of the ﬁeld and
delineates new directions for future inquiry and experimentation.
7.1.3.1
Technical and Computational Limitations
timbre representation and control
Our model leverages a set of perceptually
meaningful timbral descriptors but does not fully capture the multidimensional complex-
ity of timbre.
Future work could explore richer feature representations, incorporating
high-level attributes such as articulation, spectral evolution, or emotional tone. Addition-
ally, improving the disentanglement of timbral properties could enhance interpretability
and user control.
model generalization and musical semantics
Though the dissertation demon-
strated cross-domain timbral transfers and successful attribute manipulations, neural mod-
els still lack a deep understanding of musical structures such as harmony, phrase, or me-
ter. Future efforts might integrate symbolic or score-based constraints to augment purely
audio-based generation, improving generative coherence in multi-instrumental or multi-
layered contexts.
7.1.3.2
Conceptual Boundaries and Philosophical Questions
intention, spontaneity, and authorship
While the system design emphasized
transparency and user agency, AI instruments continue to raise unresolved questions about
the nature of creativity. Unscripted glitches or “machine-inspired” directions can drastically
shape a composition, complicating the question of whose intention is truly reﬂected in the
ﬁnal outcome. Additional research is required to articulate frameworks of co-authorship
that satisfy both legal complexities and philosophical nuance.
ethical concerns and cultural impact
As AI saturates music production, ethi-
cal questions proliferate: from possible job displacement to the homogenization of musical
output. Systems that facilitate instantaneous generation of near-limitless sonic variations
risk accelerating cultural ﬂattening, particularly if platforms privilege AI-derived content
for cost or speed. The dissertation noted the importance of explicit labeling, transparent
design, and policies that protect creative diversity, but these remain largely at the concep-
tual stage.
7.1.3.3
Potential Trajectories and Expansions
ai-human improvisational systems
Hybrid frameworks could move beyond sim-
ple fader manipulation or timbral modeling to create responsive AI improvisers - systems
that adapt to the performer’s micro-gestures, structural intentions, and even personal style
in real time. Such designs would place AI in genuine conversational interplay with humans,
further destabilizing the distinction between “tool” and “co-creator.”
multimodal and cross-reality integration
The success of real-time embed-
ded AI in audio suggests fertile ground for expansions into visual or haptic feedback,


<!-- ===== page 241 ===== -->

220
conclusion
enabling immersive and synesthetic performance experiences. Virtual or augmented real-
ity platforms might beneﬁt from the same real-time neural frameworks, bridging music
creation with interactive visual environments or physical gestures.
interpretable deep architectures for sound synthesis
Finally, a pressing
need is to deepen interpretability without diminishing expressive ﬂexibility. Techniques
such as attention-based layering, prototypical part learning, or post-hoc explanation meth-
ods could illuminate how neural models generate particular sonic outcomes. The aim is
to unify the reliability and adaptability of advanced machine learning with the clarity of
interface typical in well-designed analog synths or traditional acoustic instruments.
Together, these prospective pathways highlight the dynamic and ever-evolving nature of
AI-based musical innovation.
The dissertation conﬁrms the viability - and indeed, the
vibrancy - of AI-assisted composition and performance, anchored by a rigorous exploration
of hardware-based instrument design through the Neurorack. However, it also underscores
the importance of treating computational breakthroughs as part of a broader cultural and
philosophical conversation on creativity, agency, and the future of artistic expression.
7.2
concluding reflections on ai, creativity, and musical expression
7.2.1
Preserving Human Intentionality
7.2.1.1
The Paradox of Automation vs. Expressivity
The steady advance of computational music-making brings with it a striking contradiction:
AI-driven tools can accelerate composition and sound design, yet they also risk eroding the
depth of artistic intentionality that has traditionally deﬁned the composer’s craft. When
automation becomes the norm, the act of composing may dissolve into the curation of out-
puts drawn from a near-inﬁnite array of generated possibilities. Such abundance ampliﬁes
efﬁciency but may simultaneously weaken the sense of personal imprint, narrative coher-
ence, and contextual nuance that sustain a distinctive creative voice.
At a broader level, this paradox reﬂects a recurring theme in the history of art and
technology: tools that streamline production often reduce the very friction that enables
aesthetic breakthroughs. By pre-populating musical forms according to statistical likeli-
hood, generative architectures risk steering composers toward “probable” outcomes rather
than encouraging imaginative leaps into the unknown. Although these architectures can
indeed yield new textures and ideas, the concern remains that, without sustained critical
engagement, AI-driven workﬂows may normalize the passive acceptance of algorithmic
output.
7.2.1.2
The Danger of Homogenization
Closely tied to intentionality is the risk of homogenization. Generative systems, trained on
large-scale datasets, inevitably extrapolate dominant patterns - those that are most repre-
sented, commercially validated, or statistically reinforced. Whether shaped by streaming
metrics, user ratings, or algorithmic feedback loops, such data tend to amplify hegemonic
tastes. As a result, musical output may drift toward an aesthetic mean, raising concerns
that AI-generated tracks could gradually replace human diversity of expression with a
narrower sonic palette.


<!-- ===== page 242 ===== -->

7.2 concluding reflections on ai, creativity, and musical expression
221
This homogenizing effect echoes long-standing critiques of mass culture: mechaniza-
tion can foster standardization, rendering artistic works formulaic [4]. Within AI-assisted
composition, such standardization may deepen, particularly when models are optimized
for replication of historical success. In the absence of conscious resistance, the distinctive-
ness of an individual artist’s voice risks dilution, lost amid a sea of statistically optimized
conventions.
7.2.1.3
Novelty as “Error” in Deep Learning
Paradoxically, many of the most vital musical innovations have arisen from “errors,” “mis-
ﬁres,” and unforeseen accidents. Across rock, free jazz, glitch, and numerous other genres,
the sound of a malfunctioning ampliﬁer, a feedback loop, or a “wrong” note has often
served as the spark for entire new aesthetics. These moments of tension, where intention
diverges from result, propel creative evolution.
Deep networks, however, are built to minimize error.
Yet by intentionally inducing
what Broad terms active divergence [39] - through skewed datasets, deliberately incomplete
training, or disruptive input conditioning - artists can reintroduce unpredictability and
counteract the ﬂattening tendencies of error minimization. By reframing noise and devi-
ation as catalysts rather than ﬂaws, composers harness the glitch-like potential of neural
models to rekindle the generative value of imperfection, expanding the expressive horizon
beyond conventional solutions.
7.2.2
Subversion, Resistance, and Alternative Modes of Creativity
7.2.2.1
AI as a Means of Rupture
Amid concerns about automation, a growing number of artists explore AI-assisted rupture.
Rather than deploying models to streamline composition or reproduce existing genres,
they push algorithms toward instability, coaxing emergent and unpredictable sonic be-
haviours. Here, AI becomes a conceptual provocateur rather than a passive assistant.
This pursuit of unpredictability centers on exploring a model’s thresholds - the points
at which the generative engine produces contradictory, raw, or unstable material. The
gesture aligns with a long artistic lineage: from overblown saxophones to distorted guitars
and hacked samplers, musicians have historically stretched instruments to their limits to
uncover new textures and expressive extremes. Such acts of resistance redeﬁne the tool by
testing and transgressing its boundaries.
A new dimension of this practice arises when AI operates across multiple modalities. By
linking sound, text, and image through recursive generative processes, artists cultivate a
dynamic interplay between sensory domains. An AI-generated soundscape might inspire
a synthetic poem, which in turn drives an evolving video, feeding back into sound - each
stage introducing fresh instability and reinterpretation. In deliberately misaligning these
modalities, artists create cross-domain friction that resists computational predictability,
producing a feedback loop of controlled creative chaos.
Through this friction, musicians transform AI from a system of optimization into a medium
of transgression and discovery. What emerges is not merely unpredictable sound but a wider
ecology of cross-modal disruption, where the borders between media dissolve in an ongoing
process of reinterpretation.


<!-- ===== page 243 ===== -->

222
conclusion
7.2.2.2
The Resilience of Niche Creativity
Against this backdrop of standardization, smaller musical subcultures continue to em-
body creative resistance. By emphasizing physical gesture, micro-timing, and culturally
rooted practices, these communities sustain nuances that evade algorithmic capture. Im-
provisational forms, in particular, highlight the immediacy of embodied dialogue between
performers (and sometimes machines), privileging presence over prediction.
A similar evolution is likely within synthesis culture. Just as analog methods acquired
renewed cultural value after the rise of digital production - shifting from necessity to
deliberate artisanal choice - traditional synthesis practices may gain prestige for their tac-
tility and depth of control. As AI-based tools become ubiquitous, workﬂows that demand
manual parameter sculpting and deep engagement with sound design will increasingly
be viewed as a form of creative craftsmanship. These practices may thrive as specialized,
niche approaches, forming a countercurrent to automated generation and preserving a
diversity of expressive traditions.
7.2.2.3
The Emergence of Meta-Creativity
The concept of meta-creativity extends this dynamic further: here, artists do not only gener-
ate music but interrogate the frameworks that generate it. The creative act shifts from pro-
ducing sonic artifacts to reshaping the generative logic itself. By manipulating constraints,
altering training data, or disrupting optimization objectives, artists effectively reprogram
the aesthetics of the model.
Such interventions demand an intimate understanding of machine learning mechanisms.
Provoking meaningful deviations often requires ﬂuency in model training, parameter tun-
ing, and the structure of latent representations. Consequently, the line between artist and
engineer begins to blur. Practitioners of meta-creativity are both composers and system
architects - reconﬁguring networks, redeﬁning loss functions, and encoding aesthetic prin-
ciples directly into the architecture.
Meta-creativity thus recasts the artist as both collaborator and adversary of the machine:
one who provokes the system into uncharted behaviour while critically examining how
its computational logic shapes aesthetic outcomes.
Creativity no longer resides solely
in the ﬁnished piece but unfolds across the entire process, embedding conceptual and
philosophical intent within the architecture itself. In this way, meta-creativity not only
bridges artistic and technical practice - it redeﬁnes their relationship.
7.2.3
Ethical and Pedagogical Implications
7.2.3.1
Pedagogical Shifts: From Passive Adoption to Critical Engagement
As AI permeates composition curricula and electronic music practice, the primary risk lies
in passive adoption. Students may grow reliant on generative tools as creative shortcuts,
without critically examining architectural biases, training set limitations, or the ways these
systems reconﬁgure compositional meaning. A more rigorous pedagogy must therefore
cultivate methodological literacy - grounding students in neural network fundamentals, in-
terpretive pitfalls of machine-generated style, and strategies for subversive engagement
with model behaviour.
Educators can strengthen this approach through experimental tasks: inviting students
to analyze what a model fails to generate, examine AI “errors” across different cultural
contexts, or push architectures to the brink of collapse. Such exercises emphasize that


<!-- ===== page 244 ===== -->

7.3 toward a new understanding of creativity and instrumentality
223
AI is neither neutral nor purely technical but profoundly interwoven with social norms,
historical biases, and economic imperatives.
7.2.3.2
Industrial and Commercial Responsibilities
On an industrial level, the widespread adoption of AI-based tools in ﬁlm, gaming, and
advertising raises complex questions of labor and authorship.
AI-generated tracks can
undercut professional musicianship if clients prioritize speed and cost over originality.
The challenge, then, is to establish frameworks that ensure fair attribution and equitable
compensation, particularly for artists whose work has informed model training.
Industry stakeholders must therefore commit to transparent practices: clearly disclosing
when and how AI systems are used, maintaining traceability of training data, and imple-
menting guidelines that protect space for human creativity. Without such measures, the
pursuit of algorithmic efﬁciency risks devaluing artistic expertise and reinforcing aesthetic
uniformity. As Simondon reminds us, technology is never neutral - its impact depends
on how it is socially and culturally integrated [299]. The future of AI-assisted music thus
depends on collective vigilance: maintaining transparency, preserving diversity, and en-
suring that automation augments rather than replaces creative labor.
7.2.3.3
From Pragmatic Use to Ethical Stewardship
Finally, the tension between AI as a pragmatic tool and as a cultural force underscores the
need for broader ethical reﬂection. AI not only accelerates production but reshapes how
agency, originality, and cultural value are distributed. Institutions ranging from streaming
platforms to educational programs must confront questions of visibility and attribution.
Should AI-generated works be categorized differently? Should platforms guarantee expo-
sure to human-made or hybrid works that resist algorithmic norms?
Such considerations point toward a future in which AI must be treated not as a neutral
facilitator but as a formative cultural agent. By acknowledging that generative systems
both expand creative horizons and amplify the risks of homogenization, stakeholders can
pursue a balanced integration - one that supports, rather than supplants, the richness and
unpredictability of human musicianship. The sustainability of musical creativity will thus
depend on a shared commitment to ethical stewardship: viewing AI as augmentation, not
automation; as a means of extending the ﬁeld of creative play rather than narrowing it.
7.3
toward a new understanding of creativity and instrumentality
This ﬁnal section offers a conceptual synthesis of the philosophical currents and technolog-
ical developments underlying the dissertation. Although the preceding chapters examined
technical innovations, creative practices, and ethical implications, the focus here turns to-
ward deeper ontological reﬂection - situating AI-driven music-making within broader dis-
courses on embodiment, temporality, and the irreducible complexity of musical experience.
By drawing on Gestalt theory, temporal phenomenology, and speculative perspectives on
the future of art, this chapter reafﬁrms that AI-based music systems neither exhaust the
vastness of musical possibility nor exist outside the evolving continuum of human creativ-
ity. Instead, they invite a redeﬁnition of what it means to create in the digital era, uniting
philosophical inquiry with computational design.


<!-- ===== page 245 ===== -->

224
conclusion
7.3.1
Gestalt, Form, and Music
From Plato and Pythagoras to twentieth-century phenomenological thinkers, music has
often been described as a “permanent intellectual scandal” [165] - a form that transcends
rational explanation. The expression points to music’s enduring resistance to conceptual
capture. More than any other art, music escapes reduction to discrete parts: it operates
through patterns, resonances, and relations apprehended holistically. In Gestalt psychology,
perception is not an additive process but an emergent synthesis - tones and timbres coa-
lesce into melodies, harmonies, and textures that evoke emotional and cognitive coherence.
This view challenges reductionist approaches that attempt to dissect or label every isolated
element [4, 291].
holistic emergence vs. algorithmic reasoning.
Even the most advanced AI-
based systems, capable of generating convincing stylistic or timbral imitations, operate
through algorithmic reasoning that reduces musical form to patterns of learned correlation.
While such models excel at reproducing regularities, they cannot replicate the embodied
immediacy of musical experience. Gestalt thought reminds us that musical meaning arises
from the interplay of micro and macro levels - transient gestures, timbral shadings, and
dynamic contours merging into a coherent perceptual whole. Machine learning can map
statistical relationships among sonic features, but it does not inhabit them through move-
ment, breath, or lived perception. Its logic is representational rather than experiential.
embodied context and phenomenological limits.
The absence of embodi-
ment marks a crucial limit of computation.
Human musicians draw upon bodily sen-
sation, emotional states, and cultural context - dimensions that shape interpretation and
performance in real time. While AI-driven composition can reproduce structural patterns
extracted from large corpora, it cannot access the bodily intentionality or intersubjective
awareness that give music its depth. The “intellectual scandal” of music endures precisely
because music is a phenomenon that fuses conceptual form with affective embodiment. This
gap between data-driven logic and lived experience underscores the need for a dialogical
model of creativity: AI may simulate many facets of musical structure, but only through
human intentionality can it approach the deeper stratum of meaning.
7.3.2
Time as the Vehicle of Unfolding Form
A deﬁning property of music is its temporal becoming. Unlike visual arts, which permit
near-instantaneous apprehension, music reveals itself through duration - it must be expe-
rienced as a process. This unfolding gives rise to movement, anticipation, and resolution,
anchoring its emotional power.
performance, presence, and the lived instant.
In AI-assisted contexts, how-
ever, a tension emerges. Generative models often treat music as discrete units - spectral
frames, waveforms, symbolic tokens - processed without full continuity. While these frag-
ments can reassemble into coherent sequences, they risk neglecting the lived temporality
of performance. What makes a musical moment vital is not simply its notes but their place-
ment within the fragile continuity of the present. Improvisers embody this principle: each
gesture converses with the immediacy of what has just occurred. By contrast, AI-generated
compositions may ﬂatten this sense of presence, detaching sound from the embodied now
in which performance takes place.


<!-- ===== page 246 ===== -->

7.3 toward a new understanding of creativity and instrumentality
225
real-time control and artistic agency.
Designing AI-based instruments that
preserve temporal authenticity requires more than computational sophistication. It de-
mands architectures capable of low-latency response and interfaces that translate physi-
cal gesture into immediate sonic transformation. Without this coupling, musicians risk
becoming operators of delayed feedback loops rather than participants in the unfolding
event. The prototypes described earlier sought to prevent such disconnects by prioritizing
real-time responsiveness and haptic engagement. Through efﬁcient neural architectures
and tactile design, these systems sustain the feedback loop between human intention and
machine response, transforming AI from a distant processor into a partner in the shared
temporality of performance.
7.3.3
On the Future of Artistic Expression
Building on these reﬂections, a central question arises: Where does creativity reside once AI
assumes a major role in generation? If musical creativity is best understood as a process of
discovery rather than a static outcome, then AI transforms - but does not abolish - the
relationship between agency, authorship, and expression. The position developed here
is that AI can augment creativity if - and only if - it remains grounded in interpretable,
responsive, and ethically framed systems.
from chronology to presence: the musical convergence on the now.
Mu-
sic’s vitality lies in its capacity to unify time: to draw listeners into a shared present where
each sound reshapes the horizon of expectation. While AI can emulate music, the most
compelling musical experiences still depend on the performer’s embodied presence. Pre-
serving this presence means ensuring that AI functions as an extension of human intent
rather than a substitute for it.
new synthesis in instrument design and artistic practice.
Looking ahead,
AI-assisted instruments may evolve into co-creative agents, engaging in a genuine dialogue
with musicians. Advances in reinforcement learning, multimodal perception, and embod-
ied interface design could allow systems to interpret not only what is played but also how
it is played, adapting in real time to expressive nuance. In networked environments, multi-
ple AI modules might interact within ensembles, shaping and responding to micro-gestures
collectively. Yet to prevent a drift toward purely technocentric novelty, these developments
must remain anchored in clear aesthetic and ethical principles - privileging expressivity, in-
terpretability, and cultural resonance over mere spectacle. If AI serves as a mirror, it is
the artist’s task to determine whether that mirror reﬂects, distorts, or deepens the act of
creation.
in the present lies the shape.
The signiﬁcance of AI-driven music thus extends
beyond tools and techniques; it prompts a revaluation of the relationship between technol-
ogy, embodiment, and transformation in art. No system, however advanced, can replace
the fundamental human capacity to experience music - its emotional urgency, corporeal vi-
bration, and social immediacy. Rather than signaling the end of creative autonomy, these
technologies challenge us to rediscover how artistic thought can unfold in synergy with
intelligent computation. Music, by its very nature, resists closure: it demands continuous
engagement with the ﬂow of time, where the presence of performer and listener remains as
vital as any generative process.


<!-- ===== page 247 ===== -->

226
conclusion
In ﬁnal reﬂection, we must look beyond present achievements toward the open horizon
of meta-creativity. While AI-based composition excels at reorganizing existing structures,
the history of music thrives on ruptures that break from precedent. True invention emerges
when artists confront the abyss of the unthought - a domain no dataset can contain. No
matter how sophisticated a generative model becomes, it cannot stand at the threshold
where creation risks itself in the unknown.
This tension reveals that AI may multiply musical possibilities, yet it does not extinguish
the creative act of rupture. Art endures as a gesture toward what escapes classiﬁcation.
If algorithms enclose possibility within probabilistic bounds, the composer’s task is to
subvert them - to introduce noise, ambiguity, and contradiction where optimization seeks
smoothness. Only through this resistance can creativity remain open to the unforeseen,
preserving the radical potential of the new.
The essential question, then, is whether we can sustain a practice that transcends best-ﬁt
logic. For some, this may mean hybridizing computation with analog instability; for others,
designing deliberately “incomplete” systems that reward improvisation and failure. Still
others may cultivate collaborative ensembles of generative agents that push one another
beyond learned limits.
In every case, the guiding principle is the same: to safeguard
creativity’s power to surprise.
Ultimately, the future of music depends on preserving the liberty to reinvent - to shape
technology in pursuit of uncharted sonic horizons. If that liberty endures, composition
remains a perpetual quest for what deﬁes codiﬁcation. Within this dynamic lies the endur-
ing capacity of music to express the inexpressible, ensuring that even the most advanced
generative systems are continually challenged by the inﬁnite reach of human imagination.
Only through an ethically guided and collectively intelligent approach to AI can this hori-
zon remain open, sustaining the dialogue between mind, machine, and the mystery of
sound.


<!-- ===== page 248 ===== -->

B I B L I O G R A P H Y
references for chapter 1
[6]
Andrea Agostinelli et al. “Musiclm: Generating music from text.” In: arXiv preprint
arXiv:2301.11325 (2023).
[9]
Teresa Amabile. Componential theory of creativity. Harvard Business School Boston,
MA, 2011.
[27]
Frédéric Bevilacqua et al. “Continuous realtime gesture following and recognition.”
In: International gesture workshop. Springer. 2009, pp. 73–84.
[30]
Margaret A Boden. The creative mind: Myths and mechanisms. Routledge, 2004.
[31]
Margaret A Boden. Creativity and art: Three roads to surprise. Oxford University Press,
2010.
[36]
Pierre Boulez. Orientations: collected writings. Harvard University Press, 1990.
[44]
Antoine Caillon and Philippe Esling. “RAVE: A variational autoencoder for fast and
high-quality neural audio synthesis.” In: arXiv preprint arXiv:2111.05011 (2021).
[50]
Joel Chadabe. “Electric sound: the past and promise of electronic music.” In: (No
Title) (1997).
[57]
Nicolas Collins. Handmade electronic music: the art of hardware hacking. Routledge,
2009.
[59]
Simon Colton and Geraint A Wiggins. “Computational creativity: The ﬁnal fron-
tier?” In: ECAI 2012. IOS Press, 2012, pp. 21–26.
[60]
Nicholas Cook. Beyond the score: Music as performance. Oxford University Press, 2013.
[61]
John M Cooper, Douglas S Hutchinson, et al. Plato: complete works. Hackett Publish-
ing, 1997.
[64]
Jonathan Cott and Karlheinz Stockhausen. “Stockhausen: conversations with the
composer.” In: (No Title) (1974).
[67]
Mihaly Csikszentmihalyi. “Flow and the psychology of discovery and invention.”
In: HarperPerennial, New York 39 (1997), pp. 1–16.
[68]
Mihaly Csikszentmihalyi. Flow: The psychology of happiness. Random House, 2013.
[70]
Mihaly Csikszentmihalyi and Mihaly Csikszentmihalyi. Society, culture, and person:
A systems view of creativity. Springer, 2014.
[73]
Cathy N Davidson, David Theo Goldberg, and Zoë Marie Jones. The future of think-
ing: Learning institutions in a digital age. The MIT Press, 2010.
[82]
Prafulla Dhariwal and Alexander Nichol. “Diffusion models beat gans on image
synthesis.” In: Advances in neural information processing systems 34 (2021), pp. 8780–
8794.
227


<!-- ===== page 249 ===== -->

228
conclusion
[83]
Denis Diderot and Jean le Rond d’Alembert, eds. Encyclopédie, ou dictionnaire raisonné
des sciences, des arts et des métiers, etc. Autumn 2022 Edition. University of Chicago:
ARTFL Encyclopédie Project, 2022. url: http://encyclopedie.uchicago.edu/.
[94]
Brian Eno. “Ambient music.” In: Audio Culture. Readings in Modern Music 9497
(2004).
[114]
Enrico Fubini. Les philosophes et la musique. Librairie Honoré Champion, 1983.
[119]
Berys Gaut. “Creativity and rationality.” In: The Journal of Aesthetics and Art Criticism
70.3 (2012), pp. 259–270.
[127]
Johann Wolfgang von Goethe. Maxims and Reﬂections. Ed. by Johann Peter Ecker-
mann and Elsa Bernstein. Trans. by Bailey Saunders. Original work published in
1833. London: Penguin Classics, 1998.
[155]
Homer. The Iliad. Trans. by Robert Fagles. New York: Penguin Books, 1990.
[156]
Homer. The Odyssey. Trans. by Robert Fagles. New York: Penguin Books, 1996.
[173]
Immanuel Kant. Critique of the Power of Judgment. Cambridge University Press, 2000.
[195]
Guillaume Lample et al. “Fader networks: Manipulating images by sliding attributes.”
In: Advances in neural information processing systems 30 (2017).
[223]
Marshall McLuhan. Understanding media: The extensions of man. MIT press, 1994.
[227]
Peter Meusburger et al. “Milieus of creativity: The role of places, environments, and
spatial contexts.” In: Milieus of creativity: An interdisciplinary approach to spatiality of
creativity 2 (2009), pp. 97–153.
[229]
Gautam Mittal et al. “Symbolic music generation with diffusion models.” In: arXiv
preprint arXiv:2103.16091 (2021).
[233]
Friedrich Nietzsche. “The birth of tragedy.” In: Aesthetics. Routledge, 2017, pp. 330–
334.
[249]
Plato. “Phaedrus.” In: Plato: Complete Works. Ed. by John M. Cooper. Trans. by
Alexander Nehamas and Paul Woodruff. Indianapolis: Hackett Publishing Com-
pany, 1997, pp. 506–556.
[250]
Plato. “The Republic.” In: Plato: Complete Works. Ed. by John M. Cooper. Trans.
by revised by C. D. C. Reeve G. M. A. Grube. Indianapolis: Hackett Publishing
Company, 1997, pp. 971–1223.
[255]
Pseudo-Plutarch. De Musica. Ed. by William W. Goodwin. Trans. by John Phillips.
Included in Plutarch’s Morals, Volume 1. Boston: Little, Brown, and Company, 1874.
[288]
Arnold Schoenberg. Style and idea: Selected writings. Univ of California Press, 2010.
[321]
Graham Wallas. The art of thought. 24. Harcourt, Brace, 1926.
references for chapter 2
[2]
Theodor W Adorno. Philosophy of new music. U of Minnesota Press, 2020.
[5]
Giorgio Agamben. “Potentialities: Collected Essays in Philosophy.” In: Standford UP
(1999).
[9]
Teresa Amabile. Componential theory of creativity. Harvard Business School Boston,
MA, 2011.


<!-- ===== page 250 ===== -->

References for Chapter 2
229
[10]
Teresa M Amabile. “The social psychology of creativity: A componential conceptu-
alization.” In: Journal of personality and social psychology 45.2 (1983), p. 357.
[16]
Roland Barthes. “The death of the author.” In: Readings in the Theory of Religion.
Routledge, 2016, pp. 141–145.
[18]
Roger E Beaty et al. “The roles of associative and executive processes in creative
cognition.” In: Memory & cognition 42 (2014), pp. 1186–1197.
[23]
Walter Benjamin. “The work of art in the age of mechanical reproduction.” In: A
museum studies approach to heritage. Routledge, 2018, pp. 226–243.
[24]
Henri Bergson. Time and free will. e-artnow, 2018.
[25]
Henri Bergson, Donald Landes, and Elizabeth Grosz. Creative evolution. Routledge,
2022.
[30]
Margaret A Boden. The creative mind: Myths and mechanisms. Routledge, 2004.
[31]
Margaret A Boden. Creativity and art: Three roads to surprise. Oxford University Press,
2010.
[32]
Georgina Born. “On musical mediation: Ontology, technology and creativity.” In:
Twentieth-century music 2.1 (2005), pp. 7–36.
[35]
Pierre Boulez. Relevés d’apprenti. FeniXX, 1966.
[37]
Gisèle Brelet. Esthétique et création musicale. FeniXX, 1947.
[40]
Jerome S Bruner. “The conditions of creativity.” In: Contemporary Approaches to Cre-
ative Thinking, 1958, University of Colorado, CO, US; This paper was presented at the
aforementioned symposium. Atherton Press. 1962.
[42]
Mark Jonathan Butler. Unlocking the groove: Rhythm, meter, and musical design in elec-
tronic dance music. Indiana University Press, 2006.
[43]
John Cage. Silence: lectures and writings. Wesleyan University Press, 2012.
[45]
Donald T Campbell. “Blind variation and selective retentions in creative thought as
in other knowledge processes.” In: Psychological review 67.6 (1960), p. 380.
[47]
Linda Candy and Ernest Edmonds. “Modeling co-creativity in art and technology.”
In: Proceedings of the 4th conference on Creativity & cognition. 2002, pp. 134–141.
[54]
Andy Clark and David J Chalmers. “The extended mind.” In: (2010).
[61]
John M Cooper, Douglas S Hutchinson, et al. Plato: complete works. Hackett Publish-
ing, 1997.
[62]
David Cope. Computers and musical style. Vol. 6. Citeseer, 1991.
[65]
David H Cropley et al. The dark side of creativity. Cambridge university press, 2010.
[67]
Mihaly Csikszentmihalyi. “Flow and the psychology of discovery and invention.”
In: HarperPerennial, New York 39 (1997), pp. 1–16.
[68]
Mihaly Csikszentmihalyi. Flow: The psychology of happiness. Random House, 2013.
[69]
Mihaly Csikszentmihalyi. The systems model of creativity: The collected works of Mihaly
Csikszentmihalyi. Springer, 2015.
[74]
Edward De Bono. La boite à outils de la créativité: Par l’inventeur de la pensée latérale.
Editions Eyrolles, 2013.
[81]
John Dewey. “Art as experience.” In: The richness of art education. Brill, 2008, pp. 33–
48.


<!-- ===== page 251 ===== -->

230
conclusion
[89]
Simon Emmerson and Leigh Landy. Expanding the horizon of electroacoustic music
analysis. Cambridge University Press, 2016.
[96]
A Ericsson. Peak: Secrets from the New Science of Expertise. Houghton Mifﬂin Harcourt,
2016.
[98]
Kodwo Eshun. More brilliant than the sun: Adventures in sonic ﬁction. Verso, 2025.
[103]
Guattari Felix and D Guattari. “A thousand plateaus: Capitalism and schizophre-
nia.” In: Trans. by Massumi, B.)., University of Minnesota, Minneapolis (1987).
[105]
Ronald A Finke, Thomas B Ward, and Steven M Smith. Creative cognition: Theory,
research, and applications. MIT press, 1996.
[106]
Mark Fisher. Capitalist realism: Is there no alternative? John Hunt Publishing, 2022.
[108]
Michel Foucault. “What is an Author?” In: Reading architectural history. Routledge,
2003, pp. 71–81.
[109]
Michel Foucault and Jay Miskowiec. “Of other spaces.” In: diacritics 16.1 (1986),
pp. 22–27.
[114]
Enrico Fubini. Les philosophes et la musique. Librairie Honoré Champion, 1983.
[115]
Joaquın M Fuster. “Upper processing stages of the perception–action cycle.” In:
Trends in cognitive sciences 8.4 (2004), pp. 143–145.
[117]
Howard E Gardner. Frames of mind: The theory of multiple intelligences. Basic books,
2011.
[118]
Berys Gaut. “The philosophy of creativity.” In: Philosophy Compass 5.12 (2010), pp. 1034–
1046.
[122]
Malcolm Gladwell. Outliers: The story of success. Little, Brown, 2008.
[126]
Stan Godlovitch. Musical performance: A philosophical study. Routledge, 2002.
[132]
Joy Paul Guilford. “The nature of human intelligence.” In: (1967).
[140]
Jonathan Harvey and Michael John Downes. “Music and inspiration.” In: (1999).
[142]
John R Hayes. “Cognitive processes in creativity.” In: Handbook of creativity. Springer,
1989, pp. 135–145.
[146]
Martin Heidegger et al. “The question concerning technology.” In: (1977).
[161]
Edmund Husserl. The phenomenology of internal time-consciousness. Indiana Univer-
sity Press, 2019.
[162]
Don Ihde. The Indiana series in the philosophy of technology. Indiana University Press,
1990.
[164]
William James’s. Principles of psychology. 1863.
[168]
Henry Jenkins and Mark Deuze. Convergence culture. 2008.
[169]
Alexander Refsum Jensenius and Marcelo M Wanderley. “Musical gestures: Con-
cepts and methods in research.” In: Musical gestures. Routledge, 2010, pp. 24–47.
[170]
Anna Jordanous. “A standardised procedure for evaluating creative systems: Com-
putational creativity evaluation based on what it is to be creative.” In: Cognitive
Computation 4 (2012), pp. 246–279.
[173]
Immanuel Kant. Critique of the Power of Judgment. Cambridge University Press, 2000.
[186]
Arthur Koestler. “The act of creation.” In: (1964).


<!-- ===== page 252 ===== -->

References for Chapter 2
231
[188]
John Kounios and Mark Beeman. The Eureka factor: Creative insights and the brain.
Random House, 2015.
[191]
Maria E Kronfeldner. “Creativity naturalized.” In: The Philosophical Quarterly 59.237
(2009), pp. 577–592.
[194]
Helmut Lachenmann. “Music as an existential experience: writings 1966-1995.” In:
(1996).
[196]
Susanne K Langer. “Feeling and form.” In: Charles Scribner’s Sons 34 (1953).
[204]
Claude Lévi-Strauss. The raw and the cooked: Mythologiques, Volume 1. Vol. 1. Univer-
sity of Chicago Press, 1983.
[211]
Thor Magnusson. “Designing constraints: Composing and performing with digital
musical systems.” In: Computer music journal 34.4 (2010), pp. 62–73.
[215]
Lev Manovich. The language of new media. MIT press, 2002.
[217]
Elizabeth Hellmuth Margulis. On repeat: How music plays the mind. Oxford Univer-
sity Press, 2013.
[223]
Marshall McLuhan. Understanding media: The extensions of man. MIT press, 1994.
[224]
Martha T Mednick, Sarnoff A Mednick, and Edward V Mednick. “Incubation of
creative performance and speciﬁc associative priming.” In: The Journal of Abnormal
and Social Psychology 69.1 (1964), p. 84.
[226]
Maurice Merleau-Ponty et al. Phenomenology of perception. Routledge, 2013.
[232]
Bruno Nettl. The study of ethnomusicology: Thirty-three discussions. University of Illi-
nois Press, 2015.
[233]
Friedrich Nietzsche. “The birth of tragedy.” In: Aesthetics. Routledge, 2017, pp. 330–
334.
[235]
Alva Noë. “Action in perception.” In: Massachusetts Institute of Technology (2004).
[252]
Henri Poincaré and J Newman. “Mathematical creation.” In: Scientiﬁc Work and
Creativity: Advice from the Masters 1 (1908), pp. 177–183.
[259]
Laureano Ralon and Marcelo Vieta. “McLuhan and phenomenology.” In: Explo-
rations in Media Ecology 10.3-4 (2012), pp. 185–206.
[262]
Simon Reynolds. Retromania: Pop culture’s addiction to its own past. Macmillan, 2011.
[271]
Guillaume Robin. Berghain-Berlin Bacchanales, Editions Le Murmure, Collection Border-
line. 2020.
[273]
Josiah Royce. “The psychology of invention.” In: Psychological Review 5.2 (1898),
p. 113.
[274]
Mark A Runco and Ivonne Chand. “Cognition and creativity.” In: Educational psy-
chology review 7 (1995), pp. 243–267.
[275]
Mark A Runco and Garrett J Jaeger. “The standard deﬁnition of creativity.” In:
Creativity research journal 24.1 (2012), pp. 92–96.
[280]
R Keith Sawyer and Danah Henriksen. Explaining creativity: The science of human
innovation. Oxford university press, 2024.
[281]
Pierre Schaeffer. In search of a concrete music. Vol. 15. Univ of California Press, 2012.
[282]
Pierre Schaeffer. Treatise on musical objects: An essay across disciplines. Vol. 20. Univ of
California Press, 2017.


<!-- ===== page 253 ===== -->

232
conclusion
[283]
Boris de Schlœzer. Introduction à J.-S. Bach : essai d’esthétique musicale. Gallimard,
1947.
[289]
Donald A Schön. The reﬂective practitioner: How professionals think in action. Rout-
ledge, 2017.
[294]
John Searle. Minds, Brains, and Programs. 1980.
[300]
Gilbert Simondon. “The Physico-Biological Genesis of the Individual.” In: Chapter
One. (1964).
[301]
Dean Keith Simonton. Scientiﬁc genius: A psychology of science. Cambridge University
Press, 1988.
[306]
Robert J Sternberg. Handbook of creativity. Cambridge University Press, 1999.
[307]
Bernard Stiegler. Technics and time, 2: Disorientation. Vol. 2. Stanford University Press,
1998.
[309]
Igor Stravinsky. Poetics of music in the form of six lessons. Vol. 66. Harvard University
Press, 1970.
[314]
Victor Turner, Roger Abrahams, and Alfred Harris. The ritual process: Structure and
anti-structure. Routledge, 2017.
[320]
Lev S Vygotsky. Mind in society: The development of higher psychological processes.
Vol. 86. Harvard university press, 1978.
[321]
Graham Wallas. The art of thought. 24. Harcourt, Brace, 1926.
[330]
Chou Wen-Chung. “Varèse: A Sketch of the Man and his Music.” In: Musical Quar-
terly (1966), pp. 151–170.
[331]
Max Wertheimer. “Laws of organization in perceptual forms.” In: (1938).
references for chapter 3
[6]
Andrea Agostinelli et al. “Musiclm: Generating music from text.” In: arXiv preprint
arXiv:2301.11325 (2023).
[7]
Zeyuan Allen-Zhu, Yuanzhi Li, and Zhao Song. “A convergence theory for deep
learning via over-parameterization.” In: International Conference on Machine Learning.
2019, pp. 242–252.
[13]
Martin Arjovsky, Soumith Chintala, and Léon Bottou. “Wasserstein generative ad-
versarial networks.” In: International conference on machine learning. PMLR. 2017,
pp. 214–223.
[14]
Sanjeev Arora, N Cohen, and Elad Hazan. “On the optimization of deep networks:
Implicit acceleration by overparameterization.” In: 35th International Conference on
Machine Learning. 2018.
[19]
Mikhail Belkin et al. “Reconciling modern machine-learning practice and the classi-
cal bias–variance trade-off.” In: Proceedings of the National Academy of Sciences 116.32
(2019).
[20]
Yoshua Bengio. Learning deep architectures for AI. Now Publishers Inc, 2009.
[22]
Yoshua Bengio, Patrice Simard, and Paolo Frasconi. “Learning long-term dependen-
cies with gradient descent is difﬁcult.” In: IEEE transactions on neural networks 5.2
(1994), pp. 157–166.


<!-- ===== page 254 ===== -->

References for Chapter 3
233
[26]
JM Bernardo et al. “Generative or discriminative? getting the best of both worlds.”
In: Bayesian statistics 8.3 (2007), pp. 3–24.
[28]
Christopher M Bishop. Pattern recognition and machine learning. springer, 2006.
[29]
David M Blei, Alp Kucukelbir, and Jon D McAuliffe. “Variational inference: A re-
view for statisticians.” In: Journal of the American statistical Association 112.518 (2017).
[33]
Léon Bottou. “Stochastic gradient descent tricks.” In: (2012), pp. 421–436.
[34]
Nicolas Boulanger-Lewandowski, Yoshua Bengio, and Pascal Vincent. “Modeling
temporal dependencies in high-dimensional sequences: application to polyphonic
music generation and transcription.” In: Proceedings of the 29th International Coference
on International Conference on Machine Learning. 2012, pp. 1881–1888.
[44]
Antoine Caillon and Philippe Esling. “RAVE: A variational autoencoder for fast and
high-quality neural audio synthesis.” In: arXiv preprint arXiv:2111.05011 (2021).
[50]
Joel Chadabe. “Electric sound: the past and promise of electronic music.” In: (No
Title) (1997).
[51]
Xi Chen et al. “Infogan: Interpretable representation learning by information max-
imizing generative adversarial nets.” In: Advances in neural information processing
systems 29 (2016).
[52]
Kyunghyun Cho et al. “Learning phrase representations using RNN encoder-decoder
for statistical machine translation.” In: arXiv preprint arXiv:1406.1078 (2014).
[53]
John M Chowning. “The synthesis of complex audio spectra by means of frequency
modulation.” In: Journal of the audio engineering society 21.7 (1973), pp. 526–534.
[63]
Jade Copet et al. “Simple and controllable music generation.” In: Advances in Neural
Information Processing Systems 36 (2024).
[71]
Haskell B Curry and frankord Arsenal. “The method of steepest descent for non-
linear minimization problems.” In: Quarterly of Applied Mathematics 2.3 (1944), pp. 258–
261. issn: 0033-569X. doi: 10.1090/QAM/10667. url: https://www.ams.org/qam/
1944-02-03/S0033-569X-1944-10667-3/.
[77]
Nils Demerlé et al. “Combining audio control and style transfer using latent diffu-
sion.” In: arXiv preprint arXiv:2408.00196 (2024).
[80]
Jacob Devlin et al. “Bert: Pre-training of deep bidirectional transformers for lan-
guage understanding.” In: arXiv preprint arXiv:1810.04805 (2018).
[82]
Prafulla Dhariwal and Alexander Nichol. “Diffusion models beat gans on image
synthesis.” In: Advances in neural information processing systems 34 (2021), pp. 8780–
8794.
[85]
Chris Donahue, Julian McAuley, and Miller Puckette. “Adversarial audio synthe-
sis.” In: International Conference on Learning Representations (2019).
[86]
Constance Douwes et al. “Is Quality Enoughƒ Integrating Energy Consumption
in a Large-Scale Evaluation of Neural Audio Synthesis Models.” In: ICASSP 2023-
2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP).
IEEE. 2023, pp. 1–5.
[90]
Jesse Engel, Matthew Hoffman, and Adam Roberts. “Latent constraints: Learning
to generate conditionally from unconditional generative models.” In: arXiv preprint
arXiv:1711.05772 (2017).


<!-- ===== page 255 ===== -->

234
conclusion
[92]
Jesse Engel et al. “Gansynth: Adversarial neural audio synthesis.” In: arXiv preprint
arXiv:1902.08710 (2019).
[93]
Jesse Engel et al. “DDSP: Differentiable Digital Signal Processing.” In: International
Conference on Learning Representations (2020).
[99]
Philippe Esling et al. “Diet deep generative audio models with structured lottery.”
In: Proceedings of the International Conference on Digital Audio Effects (DAFx). 2020.
[100]
Philippe Esling et al. “Ultra-light deep MIR by trimming lottery tickets.” In: Pro-
ceedings of the International Society for Music Information Retrieval (ISMIR). 2020.
[101]
Zach Evans et al. “Fast Timing-Conditioned Latent Audio Diffusion.” In: arXiv
preprint arXiv:2402.04825 (2024).
[111]
Jonathan Frankle, David J. Schwab, and Ari S. Morcos. “The Early Phase of Neural
Network Training.” In: International Conference on Learning Representations. 2020. url:
https://openreview.net/forum?id=Hkl1iRNFwS.
[112]
Jonathan Frankle et al. “Stabilizing the Lottery Ticket Hypothesis.” In: arXiv preprint
arXiv:1903.01611 (2019).
[123]
Albert Glinsky. Theremin: ether music and espionage. University of Illinois Press, 2000.
[125]
Xavier Glorot and Yoshua Bengio. “Understanding the difﬁculty of training deep
feedforward neural networks.” In: Proceedings of the thirteenth international conference
on artiﬁcial intelligence and statistics. 2010, pp. 249–256.
[128]
Ian Goodfellow, Yoshua Bengio, and Aaron Courville. Deep Learning. http://www.
deeplearningbook.org. MIT Press, 2016.
[129]
Ian Goodfellow et al. “Generative adversarial nets.” In: Advances in neural informa-
tion processing systems 27 (2014).
[130]
Alex Graves, Abdel-rahman Mohamed, and Geoffrey Hinton. “Speech recognition
with deep recurrent neural networks.” In: 2013 IEEE international conference on acous-
tics, speech and signal processing. IEEE. 2013, pp. 6645–6649.
[133]
Ishaan Gulrajani et al. “Improved training of wasserstein gans.” In: Advances in
neural information processing systems 30 (2017).
[134]
Gaëtan Hadjeres, François Pachet, and Frank Nielsen. “Deepbach: a steerable model
for bach chorales generation.” In: ICML. 2017, pp. 1362–1371.
[137]
Song Han et al. “EIE: Efﬁcient inference engine on compressed deep neural net-
work.” In: ACM SIGARCH Computer Architecture News 44.3 (2016), pp. 243–254.
[143]
Kaiming He et al. “Delving deep into rectiﬁers: Surpassing human-level perfor-
mance on imagenet classiﬁcation.” In: Proceedings of the IEEE international conference
on computer vision. 2015, pp. 1026–1034.
[150]
Shawn Hershey et al. “CNN architectures for large-scale audio classiﬁcation.” In:
2017 ieee international conference on acoustics, speech and signal processing (icassp). IEEE.
2017, pp. 131–135.
[151]
Irina Higgins et al. “beta-VAE: Learning Basic Visual Concepts with a Constrained
Variational Framework.” In: ICLR 2.5 (2017), p. 6.
[152]
Geoffrey E Hinton and Ruslan R Salakhutdinov. “Reducing the dimensionality of
data with neural networks.” In: science 313.5786 (2006), pp. 504–507.
[153]
Jonathan Ho, Ajay Jain, and Pieter Abbeel. “Denoising diffusion probabilistic mod-
els.” In: Advances in neural information processing systems 33 (2020), pp. 6840–6851.


<!-- ===== page 256 ===== -->

References for Chapter 3
235
[154]
Sepp Hochreiter and Jürgen Schmidhuber. “Long short-term memory.” In: Neural
computation 9.8 (1997), pp. 1735–1780.
[158]
Cheng-Zhi Anna Huang et al. “Music transformer.” In: arXiv preprint arXiv:1809.04281
(2018).
[163]
Sergey Ioffe and Christian Szegedy. “Batch Normalization: Accelerating Deep Net-
work Training by Reducing Internal Covariate Shift.” In: 32nd International Confer-
ence on Machine Learning, ICML 2015 1 (Feb. 2015), pp. 448–456. doi: 10 . 48550 /
arxiv.1502.03167. url: https://arxiv.org/abs/1502.03167v3.
[166]
Natasha Jaques et al. “Sequence tutor: Conservative ﬁne-tuning of sequence genera-
tion models with kl-control.” In: International Conference on Machine Learning. PMLR.
2017, pp. 1645–1654.
[171]
Norman P Jouppi et al. “In-datacenter performance analysis of a tensor processing
unit.” In: Proceedings of the 44th annual international symposium on computer architec-
ture. 2017, pp. 1–12.
[175]
Kevin Karplus and Alex Strong. “Digital synthesis of plucked-string and drum
timbres.” In: Computer Music Journal 7.2 (1983), pp. 43–55.
[176]
Angelos Katharopoulos et al. “Transformers are rnns: Fast autoregressive trans-
formers with linear attention.” In: International conference on machine learning. PMLR.
2020, pp. 5156–5165.
[180]
Kevin Kilgour et al. “Fréchet audio distance: A metric for evaluating music enhance-
ment algorithms.” In: arXiv preprint arXiv:1812.08466 (2018).
[181]
Diederik P Kingma and Jimmy Ba. “Adam: A method for stochastic optimization.”
In: arXiv preprint arXiv:1412.6980 (2014).
[182]
Diederik P Kingma and Max Welling. “Auto-encoding variational bayes.” In: arXiv
preprint arXiv:1312.6114 (2013).
[183]
Durk P Kingma and Prafulla Dhariwal. “Glow: Generative ﬂow with invertible 1x1
convolutions.” In: Advances in neural information processing systems 31 (2018).
[185]
Durk P Kingma et al. “Semi-supervised learning with deep generative models.” In:
Advances in neural information processing systems 27 (2014).
[187]
Zhifeng Kong et al. “Diffwave: A versatile diffusion model for audio synthesis.” In:
arXiv preprint arXiv:2009.09761 (2020).
[190]
Alex Krizhevsky, Ilya Sutskever, and Geoffrey E Hinton. “Imagenet classiﬁcation
with deep convolutional neural networks.” In: Advances in neural information process-
ing systems. 2012, pp. 1097–1105.
[193]
Kundan Kumar et al. “Melgan: Generative adversarial networks for conditional
waveform synthesis.” In: Advances in neural information processing systems 32 (2019).
[195]
Guillaume Lample et al. “Fader networks: Manipulating images by sliding attributes.”
In: Advances in neural information processing systems 30 (2017).
[199]
Yann LeCun, Yoshua Bengio, et al. “Convolutional networks for images, speech,
and time series.” In: The handbook of brain theory and neural networks 3361.10 (1995),
p. 1995.
[200]
Yann LeCun, Yoshua Bengio, and Geoffrey Hinton. “Deep learning.” In: nature
521.7553 (2015), pp. 436–444.


<!-- ===== page 257 ===== -->

236
conclusion
[201]
Yann LeCun, John S Denker, and Sara A Solla. “Optimal brain damage.” In: Ad-
vances in neural information processing systems. 1990, pp. 598–605.
[202]
Yann LeCun et al. “Gradient-based learning applied to document recognition.” In:
Proceedings of the IEEE 86.11 (1998), pp. 2278–2324.
[203]
Yann A LeCun et al. “Efﬁcient backprop.” In: Neural networks: Tricks of the trade.
Springer, 2012, pp. 9–48.
[207]
Cort Lippe et al. “The IRCAM Musical Workstation: A Prototyping and Produc-
tion Tool for Real-Time Computer Music.” In: Proceedings, 9th Italian Colloquium of
Computer Music. 1991.
[208]
Zhuang Liu et al. “Rethinking the Value of Network Pruning.” In: ICLR. 2019.
[209]
Yin-Jyun Luo, Kat Agres, and Dorien Herremans. “Learning disentangled represen-
tations of timbre and pitch for musical instrument sounds using gaussian mixture
variational autoencoders.” In: arXiv preprint arXiv:1906.08152 (2019).
[212]
Alireza Makhzani et al. “Adversarial autoencoders.” In: arXiv preprint arXiv:1511.05644
(2015).
[214]
Pranay Manocha et al. “A differentiable perceptual audio metric learned from just
noticeable differences.” In: arXiv preprint arXiv:2001.04460 (2020).
[219]
Max V Mathews. “The digital computer as a musical instrument.” In: Science 142.3592
(1963), pp. 553–557.
[220]
Max V Mathews and John R Pierce. “The computer as a musical instrument.” In:
Scientiﬁc American 256.2 (1987), pp. 126–133.
[222]
Warren S McCulloch and Walter Pitts. “A logical calculus of the ideas immanent in
nervous activity.” In: The bulletin of mathematical biophysics 5.4 (1943), pp. 115–133.
[225]
Soroush Mehri et al. “SampleRNN: An unconditional end-to-end neural audio gen-
eration model.” In: ICLR. 2017.
[228]
Mehdi Mirza and Simon Osindero. “Conditional generative adversarial nets.” In:
arXiv preprint arXiv:1411.1784 (2014).
[229]
Gautam Mittal et al. “Symbolic music generation with diffusion models.” In: arXiv
preprint arXiv:2103.16091 (2021).
[230]
Vinod Nair and Geoffrey E Hinton. “Rectiﬁed linear units improve restricted boltz-
mann machines.” In: ICML. 2010.
[231]
Shahan Nercessian et al. “Generating Sample-Based Musical Instruments Using
Neural Audio Codec Language Models.” In: arXiv preprint arXiv:2407.15641 (2024).
[238]
Aaron Oord et al. “Parallel wavenet: Fast high-ﬁdelity speech synthesis.” In: Inter-
national conference on machine learning. PMLR. 2018, pp. 3918–3926.
[239]
Aäron van den Oord et al. “WaveNet: A Generative Model for Raw Audio.” In: 9th
ISCA Speech Synthesis Workshop. 2016, pp. 125–125.
[241]
George Papamakarios et al. “Normalizing ﬂows for probabilistic modeling and in-
ference.” In: The Journal of Machine Learning Research 22.1 (2021), pp. 2617–2680.
[242]
R Pascanu. “On the difﬁculty of training recurrent neural networks.” In: arXiv
preprint arXiv:1211.5063 (2013).
[243]
Christine Payne. “MuseNet.” In: OpenAI Blog 3 (2019).


<!-- ===== page 258 ===== -->

References for Chapter 3
237
[246]
Karol J Piczak. “Environmental sound classiﬁcation with convolutional neural net-
works.” In: 2015 IEEE 25th international workshop on machine learning for signal pro-
cessing (MLSP). IEEE. 2015, pp. 1–6.
[247]
Trevor Pinch and Frank Trocco. Analog days: The invention and impact of the Moog
synthesizer. Harvard University Press, 2004.
[248]
Wei Ping, Kainan Peng, and Jitong Chen. “Clarinet: Parallel wave generation in
end-to-end text-to-speech.” In: arXiv preprint arXiv:1807.07281 (2018).
[254]
Ryan Prenger, Rafael Valle, and Bryan Catanzaro. “Waveglow: A ﬂow-based gener-
ative network for speech synthesis.” In: ICASSP 2019-2019 IEEE International Confer-
ence on Acoustics, Speech and Signal Processing (ICASSP). IEEE. 2019, pp. 3617–3621.
[256]
Miller Puckette. The theory and technique of electronic music. World Scientiﬁc Co., 2007.
[258]
Alec Radford et al. “Language models are unsupervised multitask learners.” In:
OpenAI blog 1.8 (2019), p. 9.
[263]
Danilo Rezende and Shakir Mohamed. “Variational inference with normalizing
ﬂows.” In: International conference on machine learning. PMLR. 2015, pp. 1530–1538.
[264]
Danilo Jimenez Rezende, Shakir Mohamed, and Daan Wierstra. “Stochastic back-
propagation and approximate inference in deep generative models.” In: arXiv preprint
arXiv:1401.4082 (2014).
[266]
Jean-Claude Risset. An introductory catalogue of computer synthesized sounds. Bell Tele-
phone Laboratories Murray Hill, NJ, 1969.
[267]
Curtis Roads. The computer music tutorial. MIT press, 1996.
[268]
Curtis Roads. Microsound. The MIT Press, 2004.
[269]
Curtis Roads. “The evolution of granular synthesis: an overview of current re-
search.” In: International Symposium on The Creative and Scientiﬁc Legacies of Iannis
Xenakis. 2006, pp. 8–10.
[270]
Adam Roberts et al. “A hierarchical latent vector model for learning long-term
structure in music.” In: arXiv preprint arXiv:1803.05428 (2018).
[276]
Martin Russ. Sound synthesis and sampling. Routledge, 2012.
[277]
Hasim Sak, Andrew W Senior, and Françoise Beaufays. “Long short-term memory
recurrent neural network architectures for large scale acoustic modeling.” In: (2014).
[278]
Shibani Santurkar et al. “How does batch normalization help optimization?” In:
Advances in Neural Information Processing Systems. 2018, pp. 2483–2493.
[284]
Jan Schlüter and Sebastian Böck. “Improved musical onset detection with convolu-
tional neural networks.” In: 2014 ieee international conference on acoustics, speech and
signal processing (icassp). IEEE. 2014, pp. 6979–6983.
[287]
Flavio Schneider et al. “Mo\ˆ usai: Text-to-music generation with long-context la-
tent diffusion.” In: arXiv preprint arXiv:2301.11757 (2023).
[292]
Mike Schuster and Kuldip K Paliwal. “Bidirectional recurrent neural networks.” In:
IEEE transactions on Signal Processing 45.11 (1997), pp. 2673–2681.
[293]
Diemo Schwarz. “Corpus-based concatenative synthesis.” In: IEEE signal processing
magazine 24.2 (2007), pp. 92–104.
[296]
Xavier Serra and Julius O Smith. “Spectral modeling synthesis.” In: Proceedings of the
1989 International Computer Music Conference; 1989 Nov 2-5; Columbus, Ohio.[Michigan]:
Michigan Publishing; 1989. p. 281-4. International Computer Music Conference. 1989.


<!-- ===== page 259 ===== -->

238
conclusion
[297]
Connor Shorten and Taghi M Khoshgoftaar. “A survey on image data augmentation
for deep learning.” In: Journal of big data 6.1 (2019), pp. 1–48.
[302]
Julius O Smith III. “Physical audio signal processing: For virtual musical instru-
ments and audio effects.” In: (No Title) (2010).
[303]
Jascha Sohl-Dickstein et al. “Deep unsupervised learning using nonequilibrium
thermodynamics.” In: International conference on machine learning. PMLR. 2015, pp. 2256–
2265.
[304]
Kihyuk Sohn, Honglak Lee, and Xinchen Yan. “Learning structured output repre-
sentation using deep conditional generative models.” In: Advances in neural informa-
tion processing systems 28 (2015).
[305]
Nitish Srivastava et al. “Dropout: a simple way to prevent neural networks from
overﬁtting.” In: The journal of machine learning research 15.1 (2014), pp. 1929–1958.
[310]
Emma Strubell, Ananya Ganesh, and Andrew McCallum. “Energy and policy con-
siderations for modern deep learning research.” In: Proceedings of the AAAI confer-
ence on artiﬁcial intelligence. Vol. 34. 09. 2020, pp. 13693–13696.
[311]
Richard S Sutton and Andrew G Barto. Reinforcement learning: An introduction. MIT
press, 2018.
[313]
Sergey Tulyakov et al. “Mocogan: Decomposing motion and content for video gen-
eration.” In: Proceedings of the IEEE conference on computer vision and pattern recogni-
tion. 2018, pp. 1526–1535.
[315]
Mark Vail. The synthesizer: a comprehensive guide to understanding, programming, play-
ing, and recording the ultimate electronic music instrument. Oxford University Press,
2014.
[316]
Aaron Van Den Oord, Oriol Vinyals, et al. “Neural discrete representation learn-
ing.” In: Advances in neural information processing systems 30 (2017).
[317]
Aaron Van den Oord et al. “Conditional image generation with pixelcnn decoders.”
In: Advances in neural information processing systems 29 (2016).
[318]
Aäron Van Den Oord, Nal Kalchbrenner, and Koray Kavukcuoglu. “Pixel recur-
rent neural networks.” In: International conference on machine learning. PMLR. 2016,
pp. 1747–1756.
[319]
Ashish Vaswani et al. “Attention is all you need.” In: Advances in neural information
processing systems 30 (2017).
[322]
Xin Wang, Shinji Takaki, and Junichi Yamagishi. “Neural source-ﬁlter waveform
models for statistical parametric speech synthesis.” In: IEEE Transactions on Audio,
Speech, and Language Processing 28 (2019), pp. 402–415.
[323]
Yaqing Wang et al. “Generalizing from a few examples: A survey on few-shot learn-
ing.” In: ACM computing surveys (csur) 53.3 (2020), pp. 1–34.
[324]
Yuxuan Wang et al. “Tacotron: Towards end-to-end speech synthesis.” In: arXiv
preprint arXiv:1703.10135 (2017).
[329]
Reynold Weidenaar. Magic music from the telharmonium. Reynold Weidenaar, 1995.
[334]
Yonghui Wu et al. “Google’s neural machine translation system: Bridging the gap
between human and machine translation.” In: arXiv preprint arXiv:1609.08144 (2016).


<!-- ===== page 260 ===== -->

References for Chapter 4
239
[335]
Yongqin Xian et al. “Zero-shot learning—a comprehensive evaluation of the good,
the bad and the ugly.” In: IEEE transactions on pattern analysis and machine intelligence
41.9 (2018), pp. 2251–2265.
[338]
Chengzhu Yu et al. “Durian: Duration informed attention network for multimodal
synthesis.” In: arXiv preprint arXiv:1909.01700 (2019).
[341]
Y-T Zhou et al. “Image restoration using a neural network.” In: IEEE transactions on
acoustics, speech, and signal processing 36.7 (1988), pp. 1141–1151.
[342]
Jun-Yan Zhu et al. “Unpaired image-to-image translation using cycle-consistent ad-
versarial networks.” In: Proceedings of the IEEE international conference on computer
vision. 2017, pp. 2223–2232.
[343]
Fuzhen Zhuang et al. “A comprehensive survey on transfer learning.” In: Proceed-
ings of the IEEE 109.1 (2020), pp. 43–76.
references for chapter 4
[44]
Antoine Caillon and Philippe Esling. “RAVE: A variational autoencoder for fast and
high-quality neural audio synthesis.” In: arXiv preprint arXiv:2111.05011 (2021).
[91]
Jesse Engel et al. “Neural audio synthesis of musical notes with WaveNet autoen-
coders.” In: International Conference on Machine Learning 70 (2017), pp. 1068–1077.
[93]
Jesse Engel et al. “DDSP: Differentiable Digital Signal Processing.” In: International
Conference on Learning Representations (2020).
[99]
Philippe Esling et al. “Diet deep generative audio models with structured lottery.”
In: Proceedings of the International Conference on Digital Audio Effects (DAFx). 2020.
[104]
Rebecca Anne Fiebrink. Real-time human interaction with supervised learning algorithms
for music composition and performance. Princeton University, 2011.
[129]
Ian Goodfellow et al. “Generative adversarial nets.” In: Advances in neural informa-
tion processing systems 27 (2014).
[159]
Andy Hunt, Marcelo M Wanderley, and Matthew Paradis. “The importance of pa-
rameter mapping in electronic instrument design.” In: Journal of New Music Research
32.4 (2003), pp. 429–440.
[177]
Lisa Kawai, Philippe Esling, and Tatsuya Harada. “Attributes-Aware Deep Music
Transformation.” In: ISMIR. 2020, pp. 670–677.
[181]
Diederik P Kingma and Jimmy Ba. “Adam: A method for stochastic optimization.”
In: arXiv preprint arXiv:1412.6980 (2014).
[184]
Durk P Kingma, Tim Salimans, and Max Welling. “Variational dropout and the local
reparameterization trick.” In: Advances in Neural Information Processing Systems. 2015,
pp. 2575–2583.
[193]
Kundan Kumar et al. “Melgan: Generative adversarial networks for conditional
waveform synthesis.” In: Advances in neural information processing systems 32 (2019).
[195]
Guillaume Lample et al. “Fader networks: Manipulating images by sliding attributes.”
In: Advances in neural information processing systems 30 (2017).
[206]
Jae Hyun Lim and Jong Chul Ye. “Geometric gan.” In: arXiv preprint arXiv:1705.02894
(2017).


<!-- ===== page 261 ===== -->

240
conclusion
[214]
Pranay Manocha et al. “A differentiable perceptual audio metric learned from just
noticeable differences.” In: arXiv preprint arXiv:2001.04460 (2020).
[221]
Stephen McAdams. “Musical timbre perception.” In: The psychology of music 3 (2013).
[225]
Soroush Mehri et al. “SampleRNN: An unconditional end-to-end neural audio gen-
eration model.” In: ICLR. 2017.
[228]
Mehdi Mirza and Simon Osindero. “Conditional generative adversarial nets.” In:
arXiv preprint arXiv:1411.1784 (2014).
[238]
Aaron Oord et al. “Parallel wavenet: Fast high-ﬁdelity speech synthesis.” In: Inter-
national conference on machine learning. PMLR. 2018, pp. 3918–3926.
[244]
Geoffroy Peeters et al. “The timbre toolbox: Extracting audio descriptors from musi-
cal signals.” In: The Journal of the Acoustical Society of America 130.5 (2011), pp. 2902–
2916.
[267]
Curtis Roads. The computer music tutorial. MIT press, 1996.
[304]
Kihyuk Sohn, Honglak Lee, and Xinchen Yan. “Learning structured output repre-
sentation using deep conditional generative models.” In: Advances in neural informa-
tion processing systems 28 (2015).
[322]
Xin Wang, Shinji Takaki, and Junichi Yamagishi. “Neural source-ﬁlter waveform
models for statistical parametric speech synthesis.” In: IEEE Transactions on Audio,
Speech, and Language Processing 28 (2019), pp. 402–415.
[327]
Pete Warden. “Speech commands: A dataset for limited-vocabulary speech recogni-
tion.” In: arXiv preprint arXiv:1804.03209 (2018).
[342]
Jun-Yan Zhu et al. “Unpaired image-to-image translation using cycle-consistent ad-
versarial networks.” In: Proceedings of the IEEE international conference on computer
vision. 2017, pp. 2223–2232.
references for chapter 5
[44]
Antoine Caillon and Philippe Esling. “RAVE: A variational autoencoder for fast and
high-quality neural audio synthesis.” In: arXiv preprint arXiv:2111.05011 (2021).
[85]
Chris Donahue, Julian McAuley, and Miller Puckette. “Adversarial audio synthe-
sis.” In: International Conference on Learning Representations (2019).
[86]
Constance Douwes et al. “Is Quality Enoughƒ Integrating Energy Consumption
in a Large-Scale Evaluation of Neural Audio Synthesis Models.” In: ICASSP 2023-
2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP).
IEEE. 2023, pp. 1–5.
[93]
Jesse Engel et al. “DDSP: Differentiable Digital Signal Processing.” In: International
Conference on Learning Representations (2020).
[99]
Philippe Esling et al. “Diet deep generative audio models with structured lottery.”
In: Proceedings of the International Conference on Digital Audio Effects (DAFx). 2020.
[110]
Jonathan Frankle and Michael Carbin. “The lottery ticket hypothesis: Finding sparse,
trainable neural networks.” In: ICLR. 2019.
[135]
Behzad Haki, Nicholas Evans, and Sergi Jordà. “GrooveTransformer: A Generative
Drum Sequencer Eurorack Module.” In: Proceedings of the International Conference on
New Interfaces for Musical Expression (NIME). 2024. doi: 10.5281/zenodo.13904848.


<!-- ===== page 262 ===== -->

References for Chapter 6
241
[187]
Zhifeng Kong et al. “Diffwave: A versatile diffusion model for audio synthesis.” In:
arXiv preprint arXiv:2009.09761 (2020).
[201]
Yann LeCun, John S Denker, and Sara A Solla. “Optimal brain damage.” In: Ad-
vances in neural information processing systems. 1990, pp. 598–605.
[205]
Hao Li et al. “Pruning ﬁlters for efﬁcient convnets.” In: arXiv preprint arXiv:1608.08710
(2016).
[225]
Soroush Mehri et al. “SampleRNN: An unconditional end-to-end neural audio gen-
eration model.” In: ICLR. 2017.
[239]
Aäron van den Oord et al. “WaveNet: A Generative Model for Raw Audio.” In: 9th
ISCA Speech Synthesis Workshop. 2016, pp. 125–125.
[257]
Hendrik Purwins et al. “Deep learning for audio signal processing.” In: IEEE Journal
of Selected Topics in Signal Processing 13.2 (2019), pp. 206–219.
[261]
Mirco Ravanelli and Yoshua Bengio. “Speaker recognition from raw waveform
with sincnet.” In: 2018 IEEE spoken language technology workshop (SLT). IEEE. 2018,
pp. 1021–1028.
[322]
Xin Wang, Shinji Takaki, and Junichi Yamagishi. “Neural source-ﬁlter waveform
models for statistical parametric speech synthesis.” In: IEEE Transactions on Audio,
Speech, and Language Processing 28 (2019), pp. 402–415.
[336]
Jiwei Yang et al. “Quantization networks.” In: Proceedings of the IEEE/CVF conference
on computer vision and pattern recognition. 2019, pp. 7308–7316.
references for chapter 6
[1]
Lev Semenoviˇc forme avant 2007 Vygotskij and Vera John-Steiner. Mind in society:
The development of higher psychological processes. Harvard University Press, 1979.
[3]
Theodor W Adorno and George Simpson. “On popular music.” In: Zeitschrift für
Sozialforschung 9.1 (1941), pp. 17–48.
[4]
Theodor W. Adorno. The Culture Industry: Selected Essays on Mass Culture. Ed. by
J. M. Bernstein. London, UK: Routledge, 2001. isbn: 978-0415253802.
[8]
Anne Alombert. Schizophrénie numérique: La crise de l’esprit, à l’ère des nouvelles tech-
nologie. Éditions Allia, 2024.
[9]
Teresa Amabile. Componential theory of creativity. Harvard Business School Boston,
MA, 2011.
[11]
Günther Anders. “On promethean shame.” In: Prometheanism: Technology, Digital
Culture and Human Obsolescence (2016), pp. 29–95.
[12]
Hannah Arendt. The human condition. University of Chicago press, 2013.
[15]
Alain Badiou. Being and Event. Trans. by Oliver Feltham. Original work published
1988. London: Continuum, 2005.
[16]
Roland Barthes. “The death of the author.” In: Readings in the Theory of Religion.
Routledge, 2016, pp. 141–145.
[17]
Jean Baudrillard and Sheila Faria Glaser. Simulacra and simulation. Vol. 312. Univer-
sity of Michigan press Ann Arbor, 1994.


<!-- ===== page 263 ===== -->

242
conclusion
[21]
Yoshua Bengio, Aaron Courville, and Pascal Vincent. “Representation learning: A
review and new perspectives.” In: IEEE transactions on pattern analysis and machine
intelligence 35.8 (2013), pp. 1798–1828.
[23]
Walter Benjamin. “The work of art in the age of mechanical reproduction.” In: A
museum studies approach to heritage. Routledge, 2018, pp. 226–243.
[25]
Henri Bergson, Donald Landes, and Elizabeth Grosz. Creative evolution. Routledge,
2022.
[30]
Margaret A Boden. The creative mind: Myths and mechanisms. Routledge, 2004.
[31]
Margaret A Boden. Creativity and art: Three roads to surprise. Oxford University Press,
2010.
[38]
Franz Brentano. Psychology from an empirical standpoint. Routledge, 2012.
[41]
Martin Buber. I and Thou. Vol. 243. Simon and Schuster, 1970.
[46]
Albert Camus. The myth of Sisyphus. Penguin UK, 2013.
[48]
Peter Carruthers. “Human creativity: Its cognitive basis, its evolution, and its con-
nections with childhood pretence.” In: The British journal for the philosophy of science
53.2 (2002), pp. 225–249.
[49]
Peter Carruthers. The architecture of the mind. Oxford University Press, 2006.
[55]
Andy Clark and Mark Erickson. “Natural-born cyborgs: Minds, technologies, and
the future of human intelligence.” In: Canadian Journal of Sociology 29.3 (2004), p. 471.
[56]
Robin George Collingwood. The principles of art. Vol. 11. Oxford University Press,
1958.
[58]
Simon Colton. “Creativity Versus the Perception of Creativity in Computational
Systems.” In: AAAI spring symposium: creative intelligent systems. Vol. 8. Palo Alto,
CA. 2008, p. 7.
[61]
John M Cooper, Douglas S Hutchinson, et al. Plato: complete works. Hackett Publish-
ing, 1997.
[66]
Mihaly Csikszentmihalyi. “On Runco’s problem ﬁnding, problem solving, and cre-
ativity.” In: Creativity Research Journal 9.2-3 (1996), pp. 267–268.
[68]
Mihaly Csikszentmihalyi. Flow: The psychology of happiness. Random House, 2013.
[72]
Alain Damasio. Vallée du silicium. Seuil, 2024.
[75]
Gilles Deleuze. Difference and Repetition. Trans. by Paul Patton. Original work pub-
lished 1968. New York: Columbia University Press, 1994.
[76]
Giovanni Pico Della Mirandola. Oration on the Dignity of Man. Regnery Publishing,
1996.
[78]
Jacques Derrida. Margins of Philosophy. Trans. by Alan Bass. Original work pub-
lished 1972. University of Chicago Press, 1982.
[79]
Ninon Devis et al. “Continuous descriptor-based control for deep audio synthesis.”
In: ICASSP 2023-2023 IEEE International Conference on Acoustics, Speech and Signal
Processing (ICASSP). IEEE. 2023, pp. 1–5.
[81]
John Dewey. “Art as experience.” In: The richness of art education. Brill, 2008, pp. 33–
48.


<!-- ===== page 264 ===== -->

References for Chapter 6
243
[83]
Denis Diderot and Jean le Rond d’Alembert, eds. Encyclopédie, ou dictionnaire raisonné
des sciences, des arts et des métiers, etc. Autumn 2022 Edition. University of Chicago:
ARTFL Encyclopédie Project, 2022. url: http://encyclopedie.uchicago.edu/.
[84]
Arne Dietrich. “Brain Mechanisms of Creativity: What We Know, What We Don’t.”
In: Mobile Brain-Body Imaging and the Neuroscience of Art, Innovation and Creativity.
Springer, 2019, pp. 23–28.
[87]
Jean-Baptiste Du Bos. Critical Reﬂections on Poetry and Painting (2 vols.): Translated
with an Introduction and Notes by James O. Young and Margaret Cameron. Vol. 330. Brill,
2021.
[88]
Emile Durkheim. “The division of labor in society.” In: Social stratiﬁcation. Rout-
ledge, 2018, pp. 217–222.
[95]
Brian Eno. A year with swollen appendices: Brian Eno’s Diary. Faber & Faber, 2020.
[97]
Johannes Scotus Erigena and O’Meara John Joseph. Periphyseon. Bellarmin, 1987.
[102]
Gregory J Feist. “The function of personality in creativity.” In: The Cambridge hand-
book of creativity (2010), pp. 113–130.
[105]
Ronald A Finke, Thomas B Ward, and Steven M Smith. Creative cognition: Theory,
research, and applications. MIT press, 1996.
[107]
Luciano Floridi. The fourth revolution: How the infosphere is reshaping human reality.
OUP Oxford, 2014.
[108]
Michel Foucault. “What is an Author?” In: Reading architectural history. Routledge,
2003, pp. 71–81.
[113]
Sigmund Freud. Civilization and its discontents. Broadview Press, 2015.
[114]
Enrico Fubini. Les philosophes et la musique. Librairie Honoré Champion, 1983.
[116]
Hans-Georg Gadamer. Truth and method. A&C Black, 2013.
[118]
Berys Gaut. “The philosophy of creativity.” In: Philosophy Compass 5.12 (2010), pp. 1034–
1046.
[119]
Berys Gaut. “Creativity and rationality.” In: The Journal of Aesthetics and Art Criticism
70.3 (2012), pp. 259–270.
[120]
Clifford Geertz. The interpretation of cultures. Basic books, 2017.
[121]
Daniel J Gervais. “The machine as author.” In: Iowa L. Rev. 105 (2019), p. 2053.
[124]
Édouard Glissant. Poetics of relation. University of Michigan Press, 2024.
[131]
Joy Guilford. “Creativity.” In: American psychologist 5.9 (1950), pp. 444–454.
[138]
Robert Hanna. “What is the self?” In: Annals of the New York Academy of Sciences
1234.1 (2011), pp. 121–123.
[139]
Eduard Hanslick. On the musically beautiful: A contribution towards the revision of the
aesthetics of music. Hackett Publishing, 1986.
[144]
Georg Wilhelm Friedrich Hegel and GWF Hegel. Aesthetics: Lectures on ﬁne art. Vol. 1.
Oxford University Press, 1998.
[145]
Martin Heidegger. Being and Time. trans. Stambaugh, Revised (SUNY 2010)., 1927.
[147]
Martin Heidegger. Nietzsche, Vol. II: The Eternal Recurrence of the Same. Trans. by
David Farrell Krell. Harper & Row, 1991.
[148]
Martin Heidegger. Basic Writings. Ed. by David Farrell Krell. Routledge, 1993.


<!-- ===== page 265 ===== -->

244
conclusion
[149]
Antoine Hennion. “Music lovers: Taste as performance.” In: Theory, culture & society
18.5 (2001), pp. 1–22.
[157]
Max Horkheimer, Theodor W Adorno, and Gunzelin Noeri. Dialectic of enlighten-
ment. Stanford University Press, 2002.
[160]
Edmund Husserl. The shorter logical investigations. Routledge, 2002.
[167]
Karl Jaspers. Philosophy of existence. Vol. 1010. University of Pennsylvania Press,
1971.
[172]
Carl Gustav Jung. The archetypes and the collective unconscious. Routledge, 2014.
[173]
Immanuel Kant. Critique of the Power of Judgment. Cambridge University Press, 2000.
[174]
Annette Karmiloff-Smith. “Constraints on representational change: Evidence from
children’s drawing.” In: Cognition 34.1 (1990), pp. 57–83.
[178]
Matthew Kieran. “Creativity as a Virtue of Character.” In: The philosophy of creativity:
New essays (2014), pp. 125–144.
[179]
Søren Kierkegaard. The concept of anxiety: A simple psychologically oriented deliberation
in view of the dogmatic problem of hereditary sin. WW Norton & Company, 2014.
[186]
Arthur Koestler. “The act of creation.” In: (1964).
[189]
Aaron Kozbelt, Ronald A Beghetto, and Mark A Runco. “Theories of creativity.” In:
The Cambridge handbook of creativity 2 (2010), pp. 20–47.
[191]
Maria E Kronfeldner. “Creativity naturalized.” In: The Philosophical Quarterly 59.237
(2009), pp. 577–592.
[192]
Thomas S Kuhn. The structure of scientiﬁc revolutions. Vol. 962. University of Chicago
press Chicago, 1997.
[197]
Susanne K Langer. Philosophy in a new key: A study in the symbolism of reason, rite, and
art. Harvard University Press, 2009.
[198]
Jaron Lanier. You are not a gadget. Vintage, 2010.
[210]
Jean-François Lyotard. “The postmodern condition.” In: The postmodern turn: new
perspectives on modern theory (1994), pp. 27–38.
[213]
Cathy A Malchiodi. Handbook of art therapy. Guilford Press, 2011.
[216]
Herbert Marcuse. The aesthetic dimension: Toward a critique of Marxist aesthetics. Bea-
con Press, 2014.
[218]
Abraham Maslow. A theory of human motivation. Lulu. com, 2013.
[226]
Maurice Merleau-Ponty et al. Phenomenology of perception. Routledge, 2013.
[233]
Friedrich Nietzsche. “The birth of tragedy.” In: Aesthetics. Routledge, 2017, pp. 330–
334.
[234]
Friedrich Nietzsche and Reginald John Hollingdale. “Thus spoke zarathustra.” In:
The Routledge Circus Studies Reader. Routledge, 2020, pp. 461–466.
[237]
Martha C Nussbaum. Upheavals of thought: The intelligence of emotions. Cambridge
University Press, 2003.
[240]
Rudolf Otto. “The idea of the holy.” In: The Insider/Outsider Problem in the Study of
Religion’. A Reader (1995).
[245]
Jean Piaget. The psychology of intelligence. Routledge, 2005.


<!-- ===== page 266 ===== -->

References for Chapter 6
245
[251]
Jonathan A Plucker and Matthew C Makel. “Assessment of creativity.” In: The Cam-
bridge handbook of creativity (2010), pp. 48–73.
[253]
Karl Popper. Conjectures and refutations: The growth of scientiﬁc knowledge. routledge,
2014.
[260]
Ana Ramalho. “Will robots rule the (artistic) world? A proposed model for the
legal status of creations by artiﬁcial intelligence systems.” In: A Proposed Model for
the Legal Status of Creations by Artiﬁcial Intelligence Systems (June 13, 2017) (2017).
[265]
Paul Ricoeur. “Narrative time.” In: Critical inquiry 7.1 (1980), pp. 169–190.
[272]
Carl Ransom Rogers. On becoming a person: A therapist’s view of psychotherapy. Houghton
Mifﬂin Harcourt, 1995.
[279]
Jean-Paul Sartre, Sarah Richmond, and Richard Moran. Being and nothingness: An
essay in phenomenological ontology. Routledge, 2022.
[285]
Jürgen Schmidhuber. “A possibility for implementing curiosity and boredom in
model-building neural controllers.” In: (1991).
[286]
Jürgen Schmidhuber. “Formal theory of creativity, fun, and intrinsic motivation
(1990–2010).” In: IEEE transactions on autonomous mental development 2.3 (2010), pp. 230–
247.
[290]
Arthur Schopenhauer. Parerga and paralipomena: Short philosophical essays. Vol. 1.
Clarendon Press, 2000.
[291]
Arthur Schopenhauer. The world as will and representation, vol. 1. Vol. 1. Courier
Corporation, 2012.
[294]
John Searle. Minds, Brains, and Programs. 1980.
[295]
Richard Sennett. The craftsman. Yale University Press, 2008.
[298]
Herbert A Simon et al. “The Sciences of the Artiﬁcial.” In: MIT Press Books 1 (1996).
[307]
Bernard Stiegler. Technics and time, 2: Disorientation. Vol. 2. Stanford University Press,
1998.
[308]
Patricia D Stokes. Creativity from constraints: The psychology of breakthrough. Springer
Publishing Company, 2005.
[312]
Paul Tillich. The courage to be. Yale University Press, 2008.
[319]
Ashish Vaswani et al. “Attention is all you need.” In: Advances in neural information
processing systems 30 (2017).
[321]
Graham Wallas. The art of thought. 24. Harcourt, Brace, 1926.
[325]
Thomas B Ward. “Structured imagination: The role of category structure in exem-
plar generation.” In: Cognitive psychology 27.1 (1994), pp. 1–40.
[326]
Thomas B Ward and Yuliya Kolomyts. “Cognition and creativity.” In: The Cambridge
handbook of creativity (2010), pp. 93–112.
[328]
Max Weber. The Rational and Social Foundations of Music. Originally published in
German in 1921. Carbondale: Southern Illinois University Press, 1958.
[332]
Alfred North Whitehead. Process and reality. Simon and Schuster, 2010.
[333]
Ludwig Wittgenstein. Philosophical investigations. John Wiley & Sons, 2009.
[337]
Edward Young. Conjectures on original composition. Scolar Press Leeds, 1966.
[339]
Linda Trinkaus Zagzebski. Virtues of the mind: An inquiry into the nature of virtue and
the ethical foundations of knowledge. Cambridge University Press, 1996.


<!-- ===== page 267 ===== -->

246
conclusion
references for chapter 7
[4]
Theodor W. Adorno. The Culture Industry: Selected Essays on Mass Culture. Ed. by
J. M. Bernstein. London, UK: Routledge, 2001. isbn: 978-0415253802.
[9]
Teresa Amabile. Componential theory of creativity. Harvard Business School Boston,
MA, 2011.
[39]
Terence Broad et al. “Active Divergence with Generative Deep Learning–A Survey
and Taxonomy.” In: arXiv preprint arXiv:2107.05599 (2021).
[68]
Mihaly Csikszentmihalyi. Flow: The psychology of happiness. Random House, 2013.
[165]
Vladimir Jankélévitch. La musique et l’ineffable. Armand Colin, 1961.
[195]
Guillaume Lample et al. “Fader networks: Manipulating images by sliding attributes.”
In: Advances in neural information processing systems 30 (2017).
[291]
Arthur Schopenhauer. The world as will and representation, vol. 1. Vol. 1. Courier
Corporation, 2012.
[299]
Gilbert Simondon. Du mode d’existence des objets techniques. French. Paris: Aubier,
1958.


<!-- ===== page 268 ===== -->

A P P E N D I X E S
247


<!-- ===== page 269 ===== -->



<!-- ===== page 270 ===== -->

A
E X T E N D E D E X P E R I M E N T S O N F - R AV E
a.1
introduction
In this section, we present additional experiments conducted to further explore the capa-
bilities of our proposed Fader-RAVE (F-RAVE) model (see Chapter 4). To contextualize our
work within the broader landscape of deep generative models for audio, we conducted a
comprehensive comparison between F-RAVE and the DDSP model [93].
DDSP models offer explicit control over audio synthesis parameters and have shown im-
pressive results in tasks like timbre transfer and instrument modeling. However, DDSP is
primarily designed for monophonic sources and relies heavily on external conditioning
inputs such as fundamental frequency (F0) and loudness. In contrast, F-RAVE aims to pro-
vide implicit control over timbral attributes without requiring explicit pitch information,
making it more ﬂexible for a wider range of applications.
a.2
experimental setup
We trained both DDSP and F-RAVE models on the NSynth dataset for a fair comparison.
Due to the monophonic limitation of DDSP, we focused on a subset of NSynth containing
monophonic instrument notes. We evaluated the models on their ability to reconstruct
audio and provide control over timbral characteristics, using the same evaluation metrics
described in Section 4.3.
a.3
results
reconstruction quality comparison
Table 11 presents the reconstruction per-
formance of Fader-DDSP and F-RAVE for multi-attribute training, measured using JND,
Mel-spectrogram distance, and mSTFT distance.
Model
JND ↓
Mel ↓
mSTFT ↓
Fader-DDSP
0.39
36.69
7.10
F-RAVE
0.24∗
14.58∗
4.93∗
Table 11: Comparison of the reconstruction quality between Fader-DDSP and F-RAVE for multi-
attribute training on the NSynth dataset. Best values are indicated by ∗.
control effectiveness comparison
Table 12 shows the control effectiveness when
changing one or multiple descriptors simultaneously, measured by the correlation between
target and output attributes.
249


<!-- ===== page 271 ===== -->

250
extended experiments on f-rave
Model
1 Attr ↑
2 Attrs ↑
3 Attrs ↑
4 Attrs ↑
Fader-DDSP
0.78
0.73
0.67
0.61
F-RAVE
0.83∗
0.78∗
0.75∗
0.75∗
Table 12: Comparison of control effectiveness between Fader-DDSP and F-RAVE when changing
one or multiple descriptors (up to 4). Best values are indicated by ∗.
mono-attribute training comparison
Table 13 compares the reconstruction per-
formance of models trained on a single attribute (RMS). We include Conditional-DDSP (C-
DDSP) and Fader-DDSP (F-DDSP) alongside C-RAVE and F-RAVE for a comprehensive
comparison.
Model
JND ↓
Mel ↓
mSTFT ↓
Centroid ↑
C-DDSP
0.28
36.65
7.14
0.52
F-DDSP
0.39
36.69
7.10
0.47
C-RAVE
0.235∗
13.92∗
4.88∗
0.74
F-RAVE
0.240
14.58
4.93
0.78∗
Table 13: Comparison of reconstruction quality and control effectiveness for mono-attribute train-
ing (RMS) among different models. Best values are indicated by ∗.
a.4
analysis
The results from Tables 11 to 13 indicate that F-RAVE consistently outperforms DDSP mod-
els across multiple metrics. In multi-attribute training, F-RAVE achieves lower reconstruc-
tion errors (JND, Mel, mSTFT) and higher control effectiveness. When controlling multi-
ple attributes simultaneously, F-RAVE maintains higher correlation coefﬁcients, suggesting
better control ﬁdelity.
In the mono-attribute training scenario, both C-RAVE and F-RAVE outperform their
DDSP counterparts in reconstruction quality. F-RAVE achieves the highest correlation in
controlling the Centroid attribute, indicating superior capability in manipulating speciﬁc
timbral characteristics.
While DDSP models provide explicit control over synthesis parameters, their reliance
on external conditioning like F0 and loudness, along with their monophonic limitations,
may hinder their performance in tasks involving complex timbral control. In contrast, F-
RAVE’s implicit control mechanism and ability to handle polyphonic sounds make it more
versatile and effective for a broader range of audio synthesis applications.
a.5
conclusion
Our comprehensive comparison demonstrates that F-RAVE offers signiﬁcant advantages
over DDSP models in terms of both reconstruction quality and control effectiveness. By
providing implicit control over timbral attributes without the need for explicit pitch in-
formation, F-RAVE is better suited for applications requiring real-time interaction and
handling diverse audio signals, thereby enhancing its potential for creative and artistic
uses.


<!-- ===== page 272 ===== -->

B
I N T E RV I E W S
b.1
contextualisation of the process
This appendix provides an overview of the qualitative interview process conducted as
part of this dissertation’s investigation. These interviews were conceived as opportunities
to engage in meaningful dialogue with individuals whose expertise and lived experience
shed light on the complex questions surrounding AI-mediated artistic practice.
The conversations followed a structured yet open-ended format, tailored to three distinct
groups: electronic music artists, philosophers, and psychotherapists. Each group brought
unique perspectives that enriched both the theoretical and practical dimensions of this
research.
Rather than serving as a direct source of formal data or citations, these interviews were
intended to deepen the intellectual and conceptual foundations of the study. The insights
gained informed the dissertation’s analysis, revealing nuances, challenges, and possibili-
ties that a literature review alone might not fully capture.
A core set of questions was prepared for each group, ensuring consistency while allow-
ing for ﬂexibility in the ﬂow of discussion. Participants were encouraged to share personal
experiences, critical reﬂections, and speculative thoughts, ensuring that conversations were
both rigorous and organic. Some questions were shared across all groups, while others were
tailored to each participant’s background to fully engage their expertise. Spontaneous
discussions emerged beyond this predeﬁned structure; however, only the foundational
questions are documented here.
Interviewees were informed that their responses would not be attributed or quoted ver-
batim but rather used to contextualize and shape the research. This approach encouraged
open, candid discussion, focusing on the exchange of ideas rather than the production of
codiﬁable data, aligning with the interpretivist epistemology underpinning this study.
These interviews were not just an academic exercise but a profoundly enriching expe-
rience. The generosity with which artists, thinkers, and practitioners shared their knowl-
edge, reﬂections, and even uncertainties was both humbling and inspiring. This disserta-
tion would not have been possible without their contributions, and I am deeply grateful
for the time, insight, and passion they brought to these discussions. To all those who
participated: thank you.
b.2
questions for electronic music artists
Exploring how AI impacts artistic practice, performance, and creative agency in electronic
music.
251


<!-- ===== page 273 ===== -->

252
interviews
b.2.1
A. Understanding Creativity in Electronic Music
1. How would you deﬁne creativity in the context of electronic music?
2. Do you see a distinction between composing, performing, and improvising in terms
of creativity?
3. How important is physical interaction with an instrument in shaping your creative
process?
b.2.2
B. AI as a Tool or a Collaborator?
1. Have you used AI-based tools in your practice? If so, how do they inﬂuence your
workﬂow?
2. Do you feel that AI-generated music can possess artistic intention, or does it merely
extend human creativity?
3. What aspects of musical control do you feel are often lost when working with AI-
generated sounds?
4. If you could design an AI system tailored to your needs, what would it do differently
from existing tools?
b.2.3
C. Expressivity and Performance Challenges
1. What role does expressivity play in your music-making, and how do you maintain it
in electronic performances?
2. Do you think AI can be integrated into live performance environments without dis-
rupting human agency? Why or why not?
3. How much unpredictability do you tolerate (or enjoy) in your instruments during a
performance?
4. Would you consider an AI-driven instrument a “partner” in performance, or just a
reactive tool?
b.2.4
D. The Future of Electronic Music with AI
1. Are you concerned that AI tools may homogenize musical creativity, leading to a loss
of personal artistic identity?
2. How do you think AI might shape the future of electronic music in the next decade?
3. Do you see AI as a democratizing force in music production, or could it reinforce
existing power structures?
4. What advice would you give to young artists trying to navigate the balance between
human intuition and computational assistance?


<!-- ===== page 274 ===== -->

B.3 questions for philosophers
253
b.3
questions for philosophers
Investigating the ontological, epistemological, and ethical implications of AI in music and
creativity.
b.3.1
A. Deﬁning Creativity and Artistic Agency
1. What, in your view, deﬁnes human creativity, and can it be meaningfully replicated
by AI?
2. How do you differentiate between creativity as a cognitive process and creativity as
an embodied practice?
3. Do you think AI-generated art lacks intentionality, or is it simply a new form of
creative agency?
b.3.2
B. AI, Authorship, and Instrumentality
1. In the context of music-making, when does a tool become an instrument?
2. How do you interpret the role of AI in authorship—does it challenge our traditional
notions of who or what can be an artist?
3. Do you see AI’s role in music as fundamentally different from that of previous tech-
nological innovations, such as the synthesizer?
b.3.3
C. Philosophical Tensions in Human-Machine Collaboration
1. Can a machine be a creative partner, or does it always function as an extension of
human intention?
2. What ethical concerns arise when AI systems are designed to emulate human creativ-
ity?
3. How does AI-driven music challenge existing philosophical distinctions between the
“original” and the “derivative”?
4. Could AI reshape our understanding of artistic labor, and if so, how?
b.3.4
D. The Ontology of AI-Generated Music
1. Do you believe that AI-created music has an ontological status distinct from human-
composed music?
2. What do you think about the argument that AI-generated art lacks cultural embed-
dedness and therefore remains fundamentally artiﬁcial?
3. How does AI-driven creativity challenge or reinforce our current epistemological
frameworks of musical knowledge?
4. Is there a fundamental limit to what AI can contribute to artistic expression, or could
it reach a level of self-generating creativity?


<!-- ===== page 275 ===== -->

254
interviews
5. Would a sufﬁciently advanced AI still be constrained by its dataset, or could it engage
in the kind of transformational creativity that Boden describes?
b.4
questions for psychotherapists
Exploring the psychological and emotional dimensions of AI in creativity, human expres-
sion, and agency.
b.4.1
A. Psychological Dimensions of Creativity
1. How would you describe the relationship between creativity and human psycholog-
ical well-being?
2. Do you think creative agency is essential for self-expression and mental health?
3. What cognitive or emotional mechanisms do you believe are at play when an artist
enters a “ﬂow state” during music creation?
b.4.2
B. AI and Emotional Connection in Music
1. Do you think AI-generated music can evoke emotions in the same way as human-
created music?
2. From a psychological perspective, what distinguishes an emotionally compelling
piece of music from an algorithmically sophisticated one?
3. Could AI-generated music ever hold the same therapeutic potential as human-composed
music? Why or why not?
b.4.3
C. Impact of AI on Creative Identity
1. If artists increasingly rely on AI, do you foresee any potential identity crises in their
creative self-perception?
2. What are the psychological effects of losing direct control over an artistic process due
to automation?
3. How does working with AI tools inﬂuence an artist’s sense of authorship and owner-
ship over their work?
4. Can outsourcing creativity to AI impact self-esteem or the feeling of personal accom-
plishment in artists?
b.4.4
D. AI, Cognitive Load, and Human Adaptation
1. AI-generated tools are often designed to “assist” human creativity—do you think
they reduce cognitive load, or could they increase creative anxiety?
2. How does working with complex AI systems affect cognitive ﬂexibility and problem-
solving in musicians?


<!-- ===== page 276 ===== -->

B.4 questions for psychotherapists
255
3. Is there a psychological difference between interacting with a human collaborator
and an AI system when creating music?
4. Could reliance on AI for music-making contribute to a loss of intuitive decision-
making skills?
5. If an AI system “surprises” a musician with an unexpected musical suggestion, does
that spark creativity or diminish a sense of control?


<!-- ===== page 277 ===== -->



<!-- ===== page 278 ===== -->

C
C O M P R E S S I O N S T U D Y
c.1
introduction
The following appendix presents our study on model compression techniques, a topic that
was the focus of previous work. As such, it is not exposed in the main dissertation, but
serves as a complementary aspect.
c.1.1
Limitations
Recent advancements in deep learning have led to increasingly complex models with bil-
lions of parameters, imposing immense computational and energy demands. Such com-
plexity severely restricts real-time applications on embedded systems, a crucial concern in
generative music. Existing deep generative models exceed the computational constraints
necessary for deployment on lightweight hardware, raising fundamental questions about
the trade-off between model capacity and usability [14].
c.1.2
Existing solutions
Deep models are highly over-parameterized, with a signiﬁcant portion of their parameters
contributing minimally to performance [19]. While pruning techniques [201] aim to re-
move redundant weights, standard methods typically achieve only moderate compression
to maintain accuracy [208]. The lottery ticket hypothesis [112] suggests that sparse, efﬁcient
sub-networks already exist within large models. By iteratively pruning and rewinding
weights to earlier training states, up to 99.5% of parameters can be removed without sig-
niﬁcant accuracy degradation. However, this method relies on masking rather than truly
reducing model size and inference cost.
c.2
embedding deep generative models
To tackle these challenges in symbolic music generation, our work focuses on three key
objectives:
1. Developing an efﬁcient generative model that produces polyphonic music with
creative control mechanisms.
2. Minimizing model complexity by eliminating redundant computations rather than
merely masking weights.
3. Deploying lightweight architectures on embedded hardware, such as the Raspberry
Pi.
257


<!-- ===== page 279 ===== -->

258
compression study
Our approach aims to retain generative expressiveness while ensuring real-time perfor-
mance and energy efﬁciency for creative applications. The following sections present our
methodological framework and experimental validation.
c.3
symbolic music generation and model compression
c.3.1
Music Representations
Music notation is an abstraction that aims to represent musical performance. Depending
on the aspects emphasized, various notation systems have been proposed. An effective
notation should accurately convey musical intent while being computationally efﬁcient for
learning models.
[ (0, 0, 60, 70, 1, 4),
  (0, 0, 67, 70, 1, 4),
  (0, 50, 65, 94, 1, 4),
  (0, 50, 71, 30, 2, 9) ]
SET_VELOCITY<70>,
NOTE_ON<60> ,
,
NOTE_ON<67>
,
TIME_SHIFT<50>
NOTE_OFF<60> ,
...
(a) Score
(b) Piano-roll
(c) MIDI-like
(d) NoteTuple
60
65
70
Figure 33: Examples of common representations used to encode musical data.
music sheet.
Western musical notation (Figure 34a) is the most widely used and so-
phisticated form, incorporating notes, rhythm, dynamics, and other expressive elements.
However, its graphical nature makes it computationally unsuitable.
midi.
Originally designed for recording live performance, the Musical Instrument Digital
Interface (MIDI) format serves as an efﬁcient symbolic representation. It encodes events as
tuples:
(Note on/off, Pitch, Velocity)
Although expressive, its large vocabulary and difﬁculty in representing ﬁne musical nu-
ances pose challenges.
piano-roll.
The piano-roll representation (Figure 34b) encodes MIDI pitches over dis-
cretized time, forming a matrix. While widely used in computer music, it lacks voice
distinction and does not differentiate between held and repeated notes.
midi-like and note-tuple.
More recent event-based representations, such as MIDI-
like (Figure 34c) and Note-tuple (Figure 34d), attempt to address these limitations by struc-
turing events into predeﬁned categories, improving learning efﬁciency.
c.3.2
MusicVAE
One of the most efﬁcient VAE-based symbolic music generation models is MusicVAE
[270]. It utilizes a bidirectional LSTM encoder that produces a sequence of hidden states
h = {h1, h2, ..., hT} from an input sequence x = {x1, x2, ..., xT}. A hierarchical recurrent
decoder further enhances musical structure generation by segmenting outputs into non-
overlapping sub-sequences. While effective for monophonic melodies, its adaptation to
polyphonic structures remains a challenge.


<!-- ===== page 280 ===== -->

C.4 model compression
259
c.3.3
Challenges in Music Generation
Generating music via machine learning entails unique challenges. A robust model should
generate stylistically consistent music while preserving melody, harmony, and rhythm.
The choice of representation signiﬁcantly impacts performance, yet no single representa-
tion universally accommodates all musical genres and structures.
Variability in music styles, genres, and composers presents difﬁculties in model train-
ing and generalization. Preprocessing strategies, such as key normalization and dataset
ﬁltering, help reduce inconsistencies but impose creative limitations. Moreover, evaluating
generative models remains subjective, with perceptual listening and expert ratings being
the primary assessment methods.
c.4
model compression
Deep learning models offer remarkable generative capabilities, but their immense com-
plexity poses computational challenges. Compression techniques aim to reduce model
size while maintaining accuracy.
c.4.1
Pruning and Compression Techniques
Model compression has been explored extensively, with pruning being one of the earliest
approaches [201]. This technique follows three steps: (i) training an over-parameterized
network, (ii) removing low-importance weights, and (iii) ﬁne-tuning to recover perfor-
mance.
structured pruning.
This method removes entire convolutional channels, reduc-
ing network size while maintaining efﬁciency [205]. However, structured pruning often
achieves lower compression ratios compared to unstructured approaches [208].
unstructured pruning.
Magnitude-based weight pruning [136] masks low-magnitude
weights, leading to sparse matrices without reducing network dimensions, limiting practi-
cal compression beneﬁts.
c.4.2
Lottery Ticket Hypothesis
The Lottery Ticket Hypothesis [110] posits that highly efﬁcient sparse sub-networks, termed
winning tickets (WT), are inherently embedded within randomly initialized neural net-
works. These sub-networks, if trained in isolation, can achieve superior accuracy compared
to their larger counterparts while enabling substantial model pruning. The effectiveness
of WTs stems from their initial weight conﬁgurations and connectivity patterns, which
fortuitously facilitate more efﬁcient training—a phenomenon often described as a "lucky
initialization."
Identifying these WTs involves a two-step process: ﬁrst, the network is fully trained;
then, low-magnitude weights are pruned. The structure of the WT is deﬁned by the re-
maining unpruned weights, which are subsequently reset to their original initialization val-
ues and retrained using the Iterative Magnitude Pruning (IMP) procedure. Experiments on
MNIST and CIFAR datasets demonstrate that pruning up to 80% of the weights can lead to


<!-- ===== page 281 ===== -->

260
compression study
improved accuracy over the original network, while maintaining the original performance
is possible even with an extreme sparsity of 96.5%.
Resetting 
weights
Lottery 
tickets
W0
WT ⇤
M ⊙WT ⇤
M ⊙˜
WT 0
M ⊙W0
Random init.
Trained network
(a)
(b)
Finetuning
Figure 34: Difference between traditional ﬁne-tuning and the lottery ticket hypothesis.
Formally, given a network function f(x; W) with weights W0 initialized randomly, the
hypothesis states that there exists a sub-network (Wk, M) with a pruning mask M, such
that:
1. Retraining this sub-network achieves accuracy a ⩾a∗in training time T ⩽T ∗−k.
2. The number of parameters is signiﬁcantly reduced: ||M|| ≪|W|.
Iterative Magnitude Pruning (IMP) reﬁnes this approach by iteratively pruning low-
magnitude weights and resetting remaining ones to earlier training epochs. Experiments
conﬁrm that up to 96.5% of weights can be removed while maintaining accuracy.
c.4.3
Limitations and Open Problems
Local
Global
80
100
90
40
20
10
5
3
1
0.5
80
70
60
Remaining weights (%)
Remaining units(%)
Mean: 67.2 %
Mean: 74.6 %
Figure 35: Real prunability of the mask-
ing approaches.
Masking vs. Trimming. A key limitation of unstruc-
tured pruning is that it merely masks weights, leav-
ing model size and inference time unchanged. Some
works propose post-processing to achieve real com-
pression by removing fully masked units.
To as-
sess this, we analyzed the original lottery experi-
ment [110], comparing the percentage of masked
weights to the proportion of units that can actually
be pruned (Figure 35). While masking reaches up to
99.5%, actual compression is far lower (only 25.4%
with local pruning). This raises the central question:
can we retain the beneﬁts of masking while achiev-
ing real pruning, which we term trimming? Unlike
masking, trimming accelerates retraining by reduc-
ing network size, signiﬁcantly cutting total training time.
Local vs. Global Pruning. Another key decision is whether to prune locally (within each
layer) or globally (across all layers). Local pruning ensures every layer retains minimal
capacity but cannot adjust layer importance, even though some layers are more critical than
others [340]. Global pruning, in contrast, allows adaptive layer sizes, creating bottlenecks
where needed.
Since trimming removes entire units rather than individual weights, a


<!-- ===== page 282 ===== -->

C.5 proposed generative model
261
global approach is even more crucial—it modiﬁes connectivity patterns, unlike masking,
which only alters weight magnitudes within layers. Thus, we hypothesize that trimming
can only be effective in global setups; otherwise, it merely replicates standard pruning
without fully leveraging the lottery ticket hypothesis.
c.5
proposed generative model
Our approach consists of two primary objectives: (1) developing a robust and efﬁcient
generative model for symbolic music and (2) compressing this model to ﬁt embedded
hardware constraints. This section details the model architecture, the experimental frame-
work, and the results.
c.5.1
Model Architecture
A key limitation of the MusicVAE model [270] is its weak handling of polyphonic melodies.
To address this, we adopt a piano-roll representation instead of the MIDI-like format used
in MusicVAE. Our model remains a VAE but integrates a convolutional feature extractor
before the recurrent layers. The CNN captures harmonic relationships, while a GRU pro-
cesses temporal dependencies, making the model both efﬁcient and compact. Compared
to LSTMs, GRUs offer similar performance with fewer parameters, enhancing stability.
The proposed architecture is shown in Figure 36.
(x5)
Upsample
convolution
ReLU
Dropout
BatchNorm
(x5)
Convolution
Intermediate features
ReLU
Dropout
BatchNorm
Bidirectional GRU
Concat
Linear
Latent space
Conductor GRU
Intermediate features GRU
Encoder
Decoder
Piano-roll
Loss
Figure 36: Proposed CNN −GRU VAE model with convolutional feature extraction followed by
recurrent processing.
The encoder comprises ﬁve convolutional layers with batch normalization, ReLU ac-
tivations, and dropout (p = 0.3), followed by a bidirectional GRU. The GRU outputs
a latent representation of size 2dz, encoding the mean and variance of the distribution.
The decoder mirrors this structure: a conductor GRU sequentially decodes information,
conditioning a second GRU that generates an intermediate feature matrix, which is then
processed by ﬁve deconvolution layers. Teacher forcing is applied during training, with an
exponentially decreasing probability.


<!-- ===== page 283 ===== -->

262
compression study
c.5.2
Experiments
c.5.2.1
Datasets
We trained and evaluated our model on three datasets:
• JSB Chorales: A homogeneous corpus of 402 four-part chorales by J.S. Bach, rich in
harmonic and melodic structures, annotated with fermatas indicating phrase bound-
aries1.
• Maestro: A dataset of 200 hours of classical piano performances, aligned with MIDI
ﬁles with ∼3 ms accuracy, covering compositions from the 17th to early 20th century
[141]2.
• Nottingham: A collection of American and British folk tunes in ABC format, con-
verted to MIDI, providing a simple yet structured dataset3.
c.5.2.2
Preprocessing
To improve training efﬁciency, we applied the following preprocessing steps:
• Normalization: Data rescaled to [0, 1] range for stable training.
• Time Signature Filtering: Only pieces in 4/4 time were retained.
• Polyphony Handling: Experiments were conducted separately on monophonic and
polyphonic subsets.
• Pitch Range Reduction: Restricted pitch values to minimize input dimensionality.
• Binarization: MIDI velocity quantized into discrete categories.
c.5.2.3
Data Augmentation
To mitigate overﬁtting, we implemented:
• Transposition: ±6 semitones.
• Random Note Masking: Eliminating entire pitches.
• Time Flip: Reversing sequences.
• Pitch Flip: Mirroring notes around a central pitch.
Each transformation was applied with a probability of p = 0.5.
c.5.2.4
Training and Optimization
Models were trained for 300 epochs using the ADAM optimizer (lr = 0.0001), Xavier
weight initialization, and a learning rate scheduler reducing lr by half if validation loss
stalled for 20 epochs. Training the full CNN-GRU model required ∼3 hours on an NVIDIA
Titan V.
1 https://github.com/czhuang/JSB-Chorales-dataset
2 https://magenta.tensorflow.org/datasets/maestro
3 https://github.com/jukedeck/nottingham-dataset


<!-- ===== page 284 ===== -->

C.5 proposed generative model
263
c.5.3
Results
c.5.3.1
Performance Comparison
Table 14 summarizes our experimental results. The upper left section shows the mean per-
formance across all auto-encoding models, while the upper right highlights the best model
from all tested variants. The lower section presents encoder performance, speciﬁcally for
the VAE model.
Model
Mean results
Best model
Full loss
DKL
Recons.
Epoch
Full loss
DKL
Recons.
Epoch
AE
21.52
±24.5
-
-
21.52
±24.5
278.8
.712
-
.712
258
VAE
33.83
±19.7
8.18
±4.4
26.75
±21.3
136.6
6.34
11.71
1.63
117
WAE
43.12
±29.7
19.37
±19.8
30.99
±27.9
103.3
5.88
18.12
1.34
74
Encoders results (VAE)
MLP
38.62
±10.0
8.99
±2.9
32.95
±10.8
81.5
26.03
14.09
20.91
109
CNN
36.80
±11.1
9.70
±4.1
25.47
±12.0
137.0
20.90
16.78
11.56
167
ResCNN
58.24
±22.9
1.09
±8.4
56.26
±21.9
291.3
27.84
1.92
25.93
298
GRU
23.79
±13.8
10.6
±3.2
14.86
±14.9
100.4
9.01
17.36
2.90
99
CNN-GRU
16.54
±10.1
9.54
±2.9
8.89
±8.9
103.5
6.34
11.71
1.63
117
Table 14: Results of large scale evaluation across models and encoders, separated between (left)
mean results across variants and (right) best performing model. We split the evaluation
between the full loss, regularization loss, reconstruction loss and convergence epoch.
At ﬁrst glance, the AE appears to achieve the lowest losses and best reconstruction qual-
ity. However, as we will later discuss, its lack of regularization hinders generalization and
creative capabilities. Among the regularized models, the VAE consistently outperforms
the WAE, reinforcing our decision to prioritize the VAE as expected.
c.5.3.2
Latent Space Analysis
Experiments on latent space dimensionality reveal that 16 dimensions strike a balance
between reconstruction accuracy and interpretability. Figure 37 illustrates the variation of
musical properties along a latent dimension.
60
70
80
90
0
1
Normalized value
-3
+3
Average duration
Note density
Pitch var.
Range
Figure 37: Effect of varying latent dimension z5 on generated music.


<!-- ===== page 285 ===== -->

264
compression study
c.5.3.3
Ablation Study
Model
Results
Loss
DKL
Reco.
Ep.
Base VAE - CNN (MSE Loss)
95.6
0.15
54.6
121
+ C-GRU
32.4
8.21
26.7
137
+ Bernouli
19.6
7.85
16.8
149
+ Augment
11.5
5.92
6.8
280
+ Enc. size
7.82
6.02
4.74
197
+ Velocity
8.29
5.66
4.82
227
Table 15: Results of the ablation study.
In this section, we present the results of
an ablation study, which allows to under-
stand the impact of different aspects of the
proposed model on the quality of the so-
lution.
To evaluate this aspect, we start
from a base VAE with CNN encoder and
MSE Loss trained on the Nottingham poly-
phonic dataset, without data augmentation
and an encoder hidden size of 128. Then,
we iteratively add our proposed CNN −
GRU encoder, use two velocity classes with
a Bernoulli loss, add the data augmenta-
tions, increase the hidden size to 512, and,
ﬁnally, switch to 8 classes of velocity.
The addition of the CNN −GRU encoder decreases the loss by almost a third. Adding
the Bernoulli loss with binary velocity classes further divides it by two. The data augmen-
tation keep pushing it down but, as expected, requires more epochs to converge. Finally,
putting the hidden size to 512 leads to the best performance of the test for both full loss
and reconstruction loss. We also experimented to increase the number of velocity classes,
and the model is still able to maintain good results, while managing ﬁner expressiveness.
c.6
compression approach
This section presents our work on compressing the generative model introduced earlier.
We ﬁrst explore structured pruning using the lottery ticket hypothesis (Section C.6.1), de-
ﬁne pruning criteria to achieve true model size reduction (Section C.6.2), and introduce a
novel mutual information-based criterion (Section C.6.3).
c.6.1
Structured Lottery Pruning
The lottery ticket hypothesis identiﬁes efﬁcient sub-networks but only through masking,
maintaining the original model size and inference time. To address this, we explore strate-
gies for trimming redundant units to create lightweight, computationally efﬁcient models.
c.6.1.1
Formalization
We deﬁne prunable layers as linear, convolutional, recurrent, and normalization layers, omit-
ting pooling and activation layers since they remain unaffected. Each layer applies a trans-
formation y = f(x; W) with weights W, input x ∈RNin, and output y ∈RNout. Trimming
requires ranking the Nout output units for removal based on various criteria.
For linear layers, we compute unit-wise statistics across input dimensions. For convo-
lutional layers, weight statistics are aggregated over kernel elements. For normalization
layers, scaling parameters determine the importance of units, propagating pruning deci-
sions from preceding layers.


<!-- ===== page 286 ===== -->

C.6 compression approach
265
c.6.2
Pruning Criteria
We deﬁne criteria to rank and remove units, applicable for both masking and trimming
approaches.
magnitude-based pruning.
Following [110], we rank units based on their total
weight magnitude:
C(W) =
Nin
X
j=1
Wi,j

(92)
gradient-based pruning.
By analyzing the contribution of each unit to the loss, we
compute:
C(W) =
Nin
X
j=1

δL(Dv)
δWi,j

(93)
where L(Dv) is the loss over the validation set Dv.
activation-based pruning.
We rank units based on their cumulative activations
across the validation set:
C(W) = argmini
Dv
X
k=1
|f(xk, W)i|
(94)
c.6.3
Mutual Information-Based Pruning
Mutual information (MI) quantiﬁes the dependency between a layer’s representation and
the target:
I(z; y) = DKL [p(z, y)∥p(z)p(y)]
(95)
where DKL [p∥q] is the Kullback-Leibler divergence. We deﬁne the pruning criterion:
C(W) = maxiI(zi; y)
(96)
approximating MI using the Ensemble Dependency Graph Estimator (EDGE) [236]. Since
MI is inﬁnite for deterministic networks, we introduce Gaussian noise z′ = z + ξ with
ξ ∼N(0, σ2) to enable ﬁnite estimation.
c.6.4
Experiments
We compare trimming to the original masking approach, evaluate pruning criteria, and
analyze the impact of compression on generative performance.
c.6.4.1
Training
All models were trained using a minibatch size of 64, the ADAM optimizer, weight decay
of 2e−4, and an initial learning rate of 1e−3. Pruning was applied iteratively, removing
30% of weights per step over 15 iterations, resulting in models with up to 99% weight
reduction.


<!-- ===== page 287 ===== -->

266
compression study
c.6.4.2
Masking vs. Trimming
Figure 38 compares masking and trimming. Masking preserves accuracy at high sparsity
levels but does not reduce model size. Trimming achieves similar accuracy while signiﬁ-
cantly reducing inference time.
Low pruning context
Removed weights (%)
Test error multiplier
Trimming
Trimming (local)
Masking
Influence of rewinding
Reinit
Rewind
50
90
99
90
99
90
50
1
2
.9
1.2
Figure 38: Comparison of masking and trimming. The left plot zooms in on low-pruning ratios,
while the right shows the impact of reinitialization vs. rewinding.
c.6.4.3
Selection Criteria Comparison
We evaluate pruning criteria in Figure 39.
The MI-based criterion outperforms others
at moderate pruning levels but degrades at extreme compression due to approximation
errors.
Magnitude
Gradient
Activation
Information
Low pruning context
High pruning context
Removed weights (%)
Test error multiplier
50
90
99
90
50
.9
1.1
99
95
1
2
Figure 39: Comparison of pruning criteria under trimming.
Left: low-pruning accuracy.
Right:
high-pruning degradation.
c.6.4.4
Impact on Generative Aspects
We compare how different compression methods affect reconstructions (Figure 40) and
latent space interpolations (Figure 41).
Both masking and trimming maintain quality at moderate compression but diverge at
higher sparsity. Trimmed models introduce minor artifacts but preserve the overall struc-
ture.
c.6.4.5
Model Embedding on Hardware


<!-- ===== page 288 ===== -->

C.7 discussion and conclusion
267
Masking
Finetuning
Trimming
75%
50%
20%
10%
80
70
60
50
80
70
60
50
80
70
60
50
901 MFlops / 39 Mo RAM
95 MFlops / 23 Mo RAM
35 MFlops / 7.5 Mo RAM
2.6 MFlops / 1.3 Mo RAM
Figure 40: Effect of compression on reconstruction quality using ﬁnetuning, masking, and trim-
ming.
80
70
60
50
80
70
60
50
1
9
2
3
7
8
Interpolated measures
Original model 
Trimmed model 
Figure 41: Latent space interpolation before (top) and after (bottom) compression.
Platform
CPU
FLOPS
Drive
RAM
Arduino
16–32 MHz
160–320K
128–256K
8–16K
STM32
216 MHz
∼12M
1024K
512K
Raspberry Pi
700–900 MHz
41–53M
1G
1G
Table 16: Embedded platform speciﬁcations.
Table 16 compares our compressed model’s
resource
requirements
with
embedded
hardware speciﬁcations. Our 10% trimmed
model ﬁts on a Raspberry Pi but exceeds
STM32 memory constraints.
The primary compression bottleneck is
the bidirectional GRU, which remains un-
pruned due to its complex dependencies.
c.7
discussion and conclusion
c.7.1
Overview
This work focused on developing a lightweight deep generative model for symbolic music,
optimized for embedded systems. Using Variational Autoencoders (VAEs), we generated
melodies from a compact latent space, enabling creative control. To improve efﬁciency, we


<!-- ===== page 289 ===== -->

268
compression study
extended the lottery ticket hypothesis beyond weight masking, achieving real model com-
pression.
Our model learns and generates MIDI melodies with a reasonable latent space, out-
performing MusicVAE while supporting polyphonic processing.
Latent space analysis
revealed emerging symbolic features, though full disentanglement remains a challenge.
Compression drastically reduced model size while preserving performance—achieving
near-perfect reconstruction with just 10% of the weights. The model runs efﬁciently on a
Raspberry Pi but exceeds STM32 storage constraints.
This work contributed to three conference papers:
[1]
Esling, P., Devis, N., Bitton, A., Caillon, A., & Douwes, C. "Diet deep generative
audio models with structured lottery," International Conference on Digital Audio Effects, 2020.
[2]
Esling, P., Bazin, T., Bitton, A., Carsault, T., & Devis, N. “Ultra-light deep MIR by
trimming lottery tickets,” International Society for Music Information Retrieval, 2020.
[3]
Esling, P., & Devis, N. "Creativity in the era of artiﬁcial intelligence," arXiv preprint
arXiv:2008.05959.
c.7.2
Limitations and Future Work
Our model was trained mainly on monophonic melodies, using a restricted piano-roll
representation. Although we examined latent space structures, intuitive creative control
remains an open challenge. While compression signiﬁcantly reduced model size, complex
recurrent layers still limit deployment on the PyraPro architecture.
Future work includes improving generative consistency through training on harmony-
focused datasets and alternative representations (e.g., Note-tuple, signal-based formats).
Reﬁning post-processing could further enhance musical quality. For creative control, iden-
tifying key attributes (note density, tonality, swing) and improving latent space disentangle-
ment are key directions.
To push compression further, specialized pruning for RNNs is needed to maintain tem-
poral dependencies while reducing size. Better selection criteria could also enhance model
efﬁciency. Addressing these aspects will reﬁne generative expressiveness, efﬁciency, and
usability, making deep learning for symbolic music composition more practical.


<!-- ===== page 290 ===== -->

D
N E U R O R A C K : F I R S T P R O TO T Y P E
This appendix presents the bill of material, hardware design and PCB layout of the ﬁrst
prototype of the Neurorack, which has been designed in close collaboration with Martin
Vert.
d.1
bill of materials
We provide the complete Bill of Materials (BOM) used for the construction of the Neurorack.
The table below lists all components, along with a brief description of their role within the
system.
Component
Qty
Description
Jetson Nano Developer Kit
1
Computational core for running the deep learn-
ing model and handling real-time audio syn-
thesis.
Digital
Analog
Converter
(DAC)
1
Converts digital audio signals from the Jetson
Nano to analog output for the modular system.
Analog-Digital
Converter
(ADC) - Pimoroni ADS1015
1
Converts incoming analog CV signals into digi-
tal format for processing by the Jetson Nano.
Screen
-
Pimoroni
LCD
(240x240)
1
Provides visual feedback for system parame-
ters, allowing users to monitor and adjust set-
tings in real-time.
Rotary Encoder - Pimoroni
RGB Breakout
1
For navigating menus, adjusting parameters,
and interacting with the Neurorack interface.
RGB functionality provides visual cues.
Jack Connectors (3.5mm)
6
Interfaces with CV and Gate inputs, allowing
integration with other Eurorack modules.
40-pin Jumper Cable
1
Connects the Jetson Nano to other components
like the DAC, ADC, and screen.
40-pin Connector Kit (FC40P)
1
Provides connectivity between modules, ensur-
ing reliable data and power transmission.
Soldering Header Pins Kit
1
Used for securing connections between compo-
nents, ensuring stable connections on the PCB.
Table 17: Bill of Materials (BOM) for the construction of the Neurorack.
269


<!-- ===== page 291 ===== -->

270
neurorack: first prototype
Notes on Component Selection
• The Jetson Nano Developer Kit was chosen for its GPU capabilities and compatibil-
ity with CUDA, enabling efﬁcient real-time deep learning inference.
• The Pimoroni ADS1015 ADC was selected for its precision in converting analog CV
signals, ensuring accurate parameter control.
• The Pimoroni LCD screen provides a compact yet high-resolution display for user
interaction and feedback.
• All connectors and cables were chosen to ensure reliability and ease of integration
within the constrained space of a Eurorack module.
For further details on the assembly process and hardware integration, refer to Section ??.
d.2
hardware design
The hardware schematic of the Neurorack details the connections between the key compo-
nents of the module, including Jetson Nano, audio DAC, ADC and input / output interfaces.
Figure 42 illustrates the complete schematic design, highlighting the integration of second-
hand components, which emphasizes the sustainability and reuse of old hardware.
Figure 42: Hardware schematic showing the connections between the Jetson Nano, ADC, audio
DAC, and various control and output interfaces. The design incorporates a sustainable
approach, reusing components from broken devices.


<!-- ===== page 292 ===== -->

D.3 pcb layout
271
d.3
pcb layout
The PCB layout (Figure 43) corresponds to the hardware schematic and provides the phys-
ical implementation of the design. This layout optimizes connection routing while main-
taining signal integrity and minimizing interference. It includes provisions for modular
synthesizer compatibility through clearly labeled Jack connectors (J1–J7), ADC interfaces,
and user interaction components such as a button, encoder and display.
Figure 43: PCB layout of the Impact Synth, showing the physical arrangement of components and
connections for real-time performance and modular compatibility. Key features include
the Jetson Nano interface, I2C ADC, audio DAC, and user interaction components.


<!-- ===== page 293 ===== -->

272
neurorack: first prototype
d.4
module integration in modular set-up
Figure 44: Integration of the Neurorack in a Modular case and zoom on the screen.


<!-- ===== page 294 ===== -->

E
N E U R O R A C K : F I N A L P R O TO T Y P E
We provide here a comprehensive visual documentation of the Neurorack system, including
all its components and conﬁgurations. This ﬁnal prototype is based on the ﬁrst version but
has been developed in close collaboration with Corentin Vercoustre and Valentin Lagard
from Squarp Instruments1. All pictures of the prototype were taken by Enzo Leclercq2.
e.1
integration of the neurorack and jetson nano
This section illustrates the linkage between the Neurorack and the Jetson Nano, showcas-
ing how the hardware components are integrated to achieve functionality.
Figure 45: Neurorack connected to the Jetson Nano via its interface cables.
1 https://squarp.net/
2 https://www.enzoleclercq.com/
273


<!-- ===== page 295 ===== -->

274
neurorack: final prototype
e.2
front and rear faces of the neurorack
The following images show the front and rear faces of the Neurorack. These views provide
an overview of the instrument’s interface and the arrangement of its components.
Figure 46: Front and rear faces of the Neurorack showing module layout and controls.


<!-- ===== page 296 ===== -->

E.3 side faces of the neurorack
275
e.3
side faces of the neurorack
Figure 47: Rear face of the Neurorack highlighting the connections.


<!-- ===== page 297 ===== -->

276
neurorack: final prototype
e.4
faceplate and pcb design
Figure 48: Custom Faceplate and PCB Design.


<!-- ===== page 298 ===== -->

E.5 detailed views of the jetson nano
277
e.5
detailed views of the jetson nano
The Neurorack system utilizes the Jetson Nano as a core processing unit. The images
below highlight the details of this component.
Figure 49: Close-up of the Jetson Nano’s connections, including power, network, and GPIO inter-
faces.
Figure 50: Jetson Nano hardware used within the Neurorack system.
Figure 51: Close-up of the Jetson Nano’s connections, including power, network, and GPIO inter-
faces.


<!-- ===== page 299 ===== -->



<!-- ===== page 300 ===== -->

F
P U B L I C AT I O N S A N D C O N F E R E N C E S
f.1
publications
1. Generating Sample-Based Musical Instruments Using Neural Audio Codec Lan-
guage Models
Nercessian, Imort, Devis, Blang (ISMIR 2024)
2. Continuous descriptor-based control for deep audio synthesis
Devis, Demerle, Nabi, Genova, Esling (ICASSP 2023)
3. The ACIDS Research project
Bindi, Caillon, Chemla, Demerle, Devis, Douwes, Esling, Genova, Nabi (VDT Maga-
zin 2023)
4. Neurorack: deep audio learning in hardware synthesizer
Devis, Esling (EPFL Seminar 2021)
5. L’avenir de la créativité musicale sera-t-il artiﬁciel ?
Devis (The Conversation 2021)
6. Diet deep generative audio models with structured lottery
Esling, Devis, Bitton, Caillon, Chemla, Douwes (DaFX 2020)
7. Ultra-light deep MIR by trimming lottery tickets
Esling, Devis, Bitton, Caillon, Chemla, Douwes (ISMIR 2020)
8. Creativity at the era of artiﬁcial intelligence
Esling, Devis (JIM Keynote Article 2020)
f.2
conferences & seminars
1. Signal Processing in the AI era
ICASSP 2023, Greece
2. ACTOR Project
University of the Arts, Calgary, 2022, Canada
3. The Art Intelligence Seminar
University of the Arts, Calgary, 2022, Finland
4. Digital Humanities Seminar
EPFL, Lausanne, 2021, Switzerland
5. Presentation of the Neurorack Project
Raster Noton at IRCAM, 2021, France
279


<!-- ===== page 301 ===== -->

280
publications and conferences
6. Presentation of the Neurorack
Superbooth 2022, Germany & Synthfest 2022, France
7. AI, Music, and Incarnation
Collegium Musicae & SCAI, 2021, France
8. AI, Art, and Creativity
CNRS, 2021, France
∗
∗
∗
