# Hypothesis-Dependent Evidence Individuation as a Critique of Bayesian Confirmation

## Framing the target criticism

A standard Bayesian update rule (conditionalization) is defined over an *event space* (or algebra/σ-algebra) whose elements are the “things you might learn,” typically represented as propositions or events to which probabilities apply. In scientific practice, however, what gets treated as a single evidential event versus a compound, redundant, or partially overlapping body of evidence is not “given for free” by the probability calculus; it depends on how empirical records are *codified and structured into data sets* and on how hypotheses are *formulated as probability distributions over possible data sets*. citeturn19view0

That dependence is tightly connected to a broader point in philosophy of science: observation reports and the evidential use of observations are “theory laden” in the sense that their reliability, sensitivity, and even their content depend on background theoretical assumptions (including assumptions about instruments, measurement processes, and data-processing pipelines). The same physical trace (e.g., a number in a lab notebook, or a pattern in sensor outputs) only functions as evidence via background assumptions that link it to a target claim; if those assumptions are incorrect, the evidential use can be undermined. citeturn19view1

Your supernova-style example (clusters of unusually bright events with varying timing) is a clean illustration: whether the cluster should be treated as multiple independent data points, partially dependent points, or a single underlying event with multiple observational manifestations depends on which causal/data-generating story is in play (independent explosions, interaction/contagion within a system, gravitational lensing, selection effects, pipeline artifacts, etc.). The critique you are looking for is essentially: **Bayesianism’s “evidence handling” (including deduplication / non-double-counting) is not hypothesis-neutral, because individuation and dependence judgments are themselves model- and theory-laden.** citeturn19view1turn19view0

## How canonical Bayesian problems surface hypothesis-dependent evidence handling

### Old evidence, new theory, and the “double counting” worry

A classic locus for your concern is entity["people","Clark Glymour","philosopher of science"]’s critique in “Why I Am Not a Bayesian” (a chapter from entity["book","Theory and Evidence","Glymour 1980 book"]). Glymour emphasizes that scientific arguments often treat *already known* (“old”) evidence as confirmatory of *new* theories (e.g., historical cases involving Copernicus, Newton, Einstein), yet straightforward Bayesian conditionalization struggles to represent old evidence as raising the probability of a newly introduced theory, once the evidence has probability 1 for the agent. citeturn24view2

entity["people","John Earman","philosopher of science"] develops the flip side in entity["book","Bayes or Bust?","Earman 1992 book"]: the “problem of new theories” is not just an add-on; it is entangled with a methodological ban on *double counting*. Earman explicitly notes that if evidence \(E\) (fresh or stale) *leads to the proposal* of a new theory \(T\), and the agent then assigns a nonzero probability to \(T\) under a revised probability function \(Pr'\), it can look like **double counting** to then treat that same \(E\) as confirmation of \(T\) (because \(Pr'\) was itself set “in light of \(E\)”). citeturn21view0

This is already structurally close to your “evidence individuation depends on hypotheses” concern: introducing a theory is a way of **reshaping the space in which evidence is represented and used**, and the norms against “double counting” become nontrivial precisely because the new theory changes what relations between theory and evidence are representable and salient. citeturn21view0turn24view2

### “Evidence relevance” as requiring objective structure beyond bare likelihoods

Glymour’s critique also targets an adjacent point: many methodological distinctions scientists care about (variety of evidence, avoiding ad hoc “deoccamized” variants, etc.) cannot be read off from Bayesian confirmation measures unless one builds in *additional structural constraints* connecting pieces of evidence to parts of theory. He argues that to explain even “elementary features” of evidential bearing, Bayesians would need principles restricting conditional probabilities that exploit relations of *content or structure* between evidence and hypothesis. citeturn24view2

His “deoccamization” discussion is particularly relevant to individuation: whether a theory looks like it has “extra wheels” is not intrinsic to the theory alone; it is a feature the theory has **relative to a body of evidence**. That is, the same theory can look deoccamized or not depending on what is treated as the evidential target. citeturn24view1

Taken together, these critiques put pressure on the idea that Bayesianism supplies a fully general, hypothesis-independent recipe for “what counts as a distinct piece of evidence and how it should be counted.”

## Fixity of the theoretical framework and the dependence structure of “data points”

A very direct statement of the core worry appears in entity["people","Donald Gillies","philosopher of probability"]’s “Bayesianism and the Fixity of the Theoretical Framework.” Gillies argues that Bayesian updating is appropriately applied only when there is a *fixed and known theoretical framework* that will not be altered during inquiry; if the framework of general laws and assumptions changes, this can force changes in probabilities that are **not** governed by Bayes’ theorem/conditionalization. citeturn17view0turn11view0

Gillies makes the dependence-on-assumptions point vivid using sequences of events where an analyst’s assumption of independence/exchangeability is materially wrong (e.g., the underlying process is dependent, such as a Markov chain). He stresses that Bayesian calculations can give reasonable results **only as long as the theoretical framework (e.g., independence) holds**, and can yield “completely inappropriate results” when it does not. citeturn26view0turn17view1

This is almost exactly your supernova-cluster structure abstracted: treating each bright event as an iid draw (or as independent evidence points) is a substantive modeling claim. If, under a rival hypothesis, the events are generated dependently (interaction/chain reaction; common-cause observational duplication like lensing; pipeline clustering), then updates that treat them as independent are not “Bayes-correct”; they are updates under the wrong event-individuation/dependence assumptions. citeturn26view0turn17view1

Gillies also anticipates your computational concern. One Bayesian defense is: include *all possibly relevant hypotheses* from the start. Gillies argues this is “scarcely possible,” and often a waste of time; classical testing proceeds “one step at a time” without surveying the entire hypothesis space. citeturn26view0 He further discusses a “catch-all” strategy (start with a set \(H_\theta\) plus a catch-all \(K\), then subdivide \(K\) when needed) and says that implementing it in detail raises major difficulties—especially how to compute the posterior \(p(K\mid e)\) in a way that triggers the right theory shift. citeturn26view0

So, in Gillies’ critique, Bayesianism’s ability to avoid “contaminating” inference by wrong individuation assumptions depends on either (i) an unrealistically fixed framework, or (ii) an unrealistically comprehensive hypothesis space, or (iii) a catch-all refinement procedure that is hard to make concrete.

## Use-novelty, calibration, and why “no double counting” becomes model-relative

A large literature around “use-novelty” (predicted vs accommodated data) and the “no double counting” rule also expresses, in a different register, your point that evidence handling depends on the hypothesis/model.

In entity["people","Katie Steele","philosopher of science"] and entity["people","Charlotte Werndl","philosopher of science"]’s discussion of “use-novel” data and double-counting, they summarize entity["people","John Worrall","philosopher of science"]’s influential “no-double-counting” idea: data used to fix (“calibrate”) free parameters can support a *specific calibrated instance* of a general theory relative to other instances, but that support does not automatically “spread” to unconditional support for the general theory itself; rather it is support *conditional on the general theory being correct*. citeturn25view0

This is strikingly close to your suggestion of “partition priors conditional on hypotheses” (or conditionalizing on a theoretical context): Worrall’s picture—at least as Steele & Werndl reconstruct it—already treats calibration evidence as something like “within-model” information rather than “between-model” confirmation. citeturn25view0

At the same time, Steele & Werndl’s overall thesis is that the intuitive package “use-novelty is special” + “therefore no double counting” is too crude: on Bayesian confirmation (and standard classical testing) those claims are not generally true, though some special cases allow a principled separation. citeturn25view0turn12view0

Two morals directly bear on your worry:

1. **Whether reusing data is “double counting” depends on how the model family is structured** (e.g., what counts as calibration vs test; whether data are used to select parameters vs assess predictive adequacy). citeturn25view0turn12view0  
2. This structure is not determined by Bayes’ theorem alone; it depends on substantive assumptions about how data relate to theory (including which summaries of the raw record are treated as data, and which aspects of the record are treated as model-tuning inputs). citeturn25view0turn19view1

That is, “no double counting” is not a purely formal constraint; it is a model-relative norm whose application requires theory-laden decisions about what the evidence *is*.

## Formal work on theory change, language/event-space change, and “open-minded” Bayesianism

### Bayesianism as normally defined over a fixed language/event space

A particularly direct formalization of your “evidence individuation is not stable under new hypotheses” concern is the problem of **theory change / language change**: if Bayesian degrees of belief are defined over a fixed language or event space, what happens when inquiry introduces new hypotheses, new predicates, or new partitions of the observational possibilities?

A standard statement of this worry is in entity["people","Jon Williamson","philosopher of probability"]’s “Bayesianism and Language Change,” whose abstract explicitly frames Bayesian probability as normally defined over a fixed language/event space, while real practice involves language change that poses a “serious challenge” to Bayesianism. citeturn27view0

In a closely related philosophy-of-science setting, entity["people","Jan-Willem Romeijn","philosopher of science"] argues that Bayesian statistical inference “cannot accommodate theory change” because once hypotheses and a prior are chosen, updating fixes later probabilities and predictions, leaving “no room” for amendments to hypotheses or priors; in this sense, the theoretical structure is fixed. He explicitly links this to language change: changing hypotheses can amount to changing the language in which predictions are made, and Bayesianism is said to fail to accommodate that. citeturn28view0

Romeijn’s proposed response is to treat theoretical developments as “external shocks” to the probability assignment and to update via a generalized form of conditioning, namely cross-entropy minimization, in order to rationally transition between partitions/hypothesis schemes. citeturn28view1

This line of work aligns strongly with your example: if the hypothesis “it’s gravitational lensing” introduces new structure that changes how one partitions observational records into events, then the “event algebra” effectively changes; Bayes-only conditionalization cannot be the whole story unless that refinement was already encoded.

### Open-minded Bayesianism via catch-alls and algebra expansion

A second major locus is “open-minded Bayesianism” as developed by entity["people","Sylvia Wenmackers","philosopher"] and (again) Romeijn in *New Theory about Old Evidence*. Their abstract states the core maneuver: open-minded Bayesianism drops the assumption that the correct empirical hypothesis is among those currently considered, introduces a **catch-all hypothesis** characterized by sets of probability assignments, and when a new theory is introduced, decomposes the old catch-all into a new empirical hypothesis plus a new catch-all—motivating an update rule in addition to Bayes’ rule that conserves probability ratios among the old hypotheses. citeturn20view1

Crucially for your concern, Wenmackers & Romeijn frame theory change as forcing reconsideration of background assumptions on which earlier degrees of belief “co-depend,” and they say standard Bayesianism does not foresee adopting a new theory within its formalism. citeturn23view3turn20view1

They also distinguish “vocal” vs “silent” open-mindedness, explicitly tying theory change to changes in the algebra to which probabilities are assigned, and to the emergence of new conditional probabilities becoming relevant when the theoretical context changes. citeturn23view2 In their worked example (a food safety inspector), the agent’s probability assignments are conditional on an implicit assumption that test strips are uncontaminated; once that background assumption is in doubt, a new hypothesis becomes relevant and posteriors must be reassessed. citeturn23view2

This is a close match to your “contamination” story: earlier inferences can be conditional on a background individuation/measurement story; when a new hypothesis changes that story, the evidential status of the same observational record can shift.

## Convergence and tractability limits for “partition priors by hypothesis” strategies

You suggested (i) maintaining multiple prior sets conditional on different individuation hypotheses, hoping they converge, and (ii) a worry that “always converges” is false. There is explicit formal backing for that worry.

In “On the Truth-Convergence of Open-Minded Bayesianism,” entity["people","Tom F. Sterkenburg","philosopher"] and entity["people","Rianne de Heide","philosopher"] study whether variants of open-minded Bayesianism preserve Bayesian truth-convergence (merging) guarantees. They state that, in general, open-minded variants are **not guaranteed** to preserve truth-convergence, and they isolate a “straightforward” case where convergence is guaranteed only under a *finite bound* on the number of new hypotheses that will ever be formulated. citeturn29view0

They also show directly how convergence can fail in the general case with infinitely many new hypotheses: the silent open-minded Bayesian may keep assigning substantial posterior mass to newly formulated false hypotheses, thereby distorting predictive probabilities and blocking convergence. citeturn29view2

This speaks directly to your convergence skepticism: if “evidence individuation” requires repeatedly expanding/refining the hypothesis space (or repeatedly adding new individuation mechanisms), then even a formally Bayesian “open-minded” strategy can lose the classical convergence guarantees that motivate Bayesian optimism in simpler fixed spaces.

On tractability, Gillies’ discussion again maps tightly to your point: requiring the Bayesian to begin each investigation by considering “all possible hypotheses” is “scarcely possible,” even before adding the further complication of catch-all refinement—and he argues that a detailed implementation of catch-all subdivision is unmanageably complex in realistic cases. citeturn26view0turn17view0

## Implications for your supernova-style case and what Bayesians can (and can’t) say

A useful way to connect the philosophical critique to your astronomy example is to distinguish three layers that real Bayesian practice often must separate (even if textbooks compress them):

### From raw records to “evidence events” is itself model-based

entity["people","John D. Norton","philosopher of science"] highlights that treating evidence as certain propositions is unrealistic; one workaround is to distinguish an “inerrant sense datum” \(D\) (e.g., a low-level perceptual/sensor report) from a fallible evidential claim \(E\) (“I saw X”), letting fallibility enter via \(P(E\mid D)\). But Norton argues this merely pushes inerrancy deeper into a more elaborate outcome space. citeturn22view0

Your case is structurally analogous: a telescope/instrument pipeline outputs time-stamped flux patterns (the \(D\)-like layer), while “there were three supernovae,” “there was one supernova lensed into three images,” or “there was a chain reaction in a multi-star system” are \(E\)-like interpretive claims. A Bayesian update is well-defined only once you specify the mapping \(P(E\mid D)\) (or a fuller generative model from latent causes to observables)—and that mapping is exactly where hypothesis-dependent individuation lives. citeturn22view0turn19view1

### Avoiding double counting requires modeling dependence, not just “counting rules”

If the same underlying cause generates multiple observational manifestations, then treating each manifestation as independent evidence risks double counting. But the dependence structure is hypothesis-sensitive: under a lensing hypothesis the manifestations share a common cause (strong dependence), whereas under an “independent explosions” hypothesis they might be (approximately) independent. Gillies’ exchangeability/Markov discussion is an abstract version of this: assuming independence when the process is dependent can yield wildly incorrect inferences. citeturn26view0turn17view2

So, the philosophical criticism is not merely “Bayesians sometimes assume independence incorrectly.” It is that **the very decision procedure for whether two observations are the “same” evidence or distinct evidence is not available without committing to (or at least entertaining) hypotheses about the data-generating structure.** citeturn19view1turn26view0

### Sequential updating can be path-dependent under uncertain evidence

When evidence is uncertain and one uses Jeffrey-style updating rather than strict conditionalization, Norton notes that the *order* of successive applications can matter: applying Jeffrey’s rule on one partition and then another can yield a different final probability distribution than reversing the order. citeturn22view0

This supplies a formal echo of your “retroactive contamination” intuition: if what you treat as the salient partition of possibilities changes when new hypotheses arrive, then earlier sequential updates need not commute with later representational refinements. That does not automatically refute Bayesianism, but it supports the critique that “just update” is underspecified without a stable evidential partition. citeturn22view0turn28view0

### “Feed all data at max bandwidth” is compatible with Bayesianism only with a massive latent structure

Your second “way out” (treat every micro-observation as its own event and just condition) resembles defining \(D\) at maximal granularity. Formally, that avoids having to decide whether a cluster is “one” event or “three” at the representation level, because the model can introduce latent variables that unify micro-observations when appropriate.

But this does not remove the critique; it relocates it. Now the explanatory/individuation work must be done by the hypothesis/model class itself—through latent structure and likelihoods—so the question becomes whether Bayesianism has a principled way to *revise* and *check* those models as new anomalies appear.

On exactly that point, entity["people","Andrew Gelman","statistician"] and entity["people","Cosma Rohilla Shalizi","statistician"] argue that crucial aspects of successful Bayesian data analysis are model checking and model revision, and that these fall outside the scope of Bayesian confirmation theory as usually presented. They explicitly warn that treating priors/likelihoods as “unchallengeable truths” is a mistake, and that real progress involves nontrivial model criticism and reformulation. citeturn30view0

This connects to your worry about the “ideal Bayesian reasoner” becoming a black box: if *all the individuation work* is pushed into an opaque, unexpandable catch-all hypothesis or an uninterpretable universal function approximator, then the Bayesian formalism still yields posteriors, but the *explanatory* role that would justify particular choices of event individuation is precisely what becomes hard to extract. The critiques above treat that as a substantive methodological shortcoming, not merely an engineering inconvenience. citeturn23view2turn26view0turn30view0