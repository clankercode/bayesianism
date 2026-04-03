
NEW CRIT OF BAYESIANISM?


Do you know of an existing criticism of bayesianism regarding evidence individuation that points out that the evidence handling is dependent on hypotheses? In essence it's saying that avoiding double-counting evidence (which in and of itself seems like a known issue for B-ism) requires explanations for how to deduplicate or handle some kinds of evidence (because data is theory-laden).

Example: say you were researching supernova, and you observe rare double/triple/quadrupal (super)novas or other very bright events. Every time you see a group like this, the timing between them is different. How should a B-ist use these events to update? Are they individual data points? What about when you have a hypothesis that it's some interaction (like a chain reaction) between binary/ternary star systems? And what about when you add the hypothesis that it's due to gravitational lensing? I think in these kinds of cases, it's not trivial or obvious how to calculate the update. Moreover, if you accidentally double counted some evidence for this or *other* matters (eg in testing predictions of how frequently supernovas should occur based on nuclear theories about star internals), then learning about a new hypothesis in one area can retroactively affect other topics in unpredictable ways. Those other topics got contaminated by the incorrect prior understanding of what was being observed.

One way I can think for B-ism to handle this is to partition priors conditional on hypotheses. so you get multiple sets of priors where each set assumes some true hypothesis for the purpose of event individuation and then you hope the sets eventually converge (intuition: it's possible to mathematically prove that 'it always converges' is false). This is a lot of computation (compared to normal b-ism) but it seems feasible for finite hypothesis spaces (eg isolated coin-flip type stuff). However, it completely breaks down with catch-all hypotheses because they are opaque (and not explanatory) and thus cannot tell you how to individuate events. (And if you could expand out catch-alls into actual theories then the computational requirement would explode, though figuring out how to do the expansion might be an achievement in and of itself.)

Another way would be to formulate the hypothesis space so that any and all data observed is an event. Don't worry about individuation at all (since all data is a unique event), and just feed in data at the max bandwidth. This seems kind of like what LLMs do for training. This maybe kinda works, but the tradeoff is that you lose all explanatory power. Using the B-ists 'ideal bayesian reasoner' fallback, the best the ideal b-ist reasoner can be is a kind of black-box oracle.




● First research agent back with strong results. The headline finding: the evidence individuation problem as a foundational critique of Bayesianism appears to be a genuine gap
  in the literature. No satisfying Bayesian answer was found.

  Key discoveries:
  - Moretti & Akiba (2004) is the closest analogue — they showed the same granularity-sensitivity problem but for beliefs, not evidence. Our paper is the evidence-side
  counterpart.
  - Stegenga & Menon (2017) is highly relevant — they show ontic independence is insufficient for robustness
  - Friederich (2019) on double-counting in fine-tuning treats it as avoidable, not structural
  - Pearl's DAGs are the strongest response, but Pearl himself is honest that DAGs require "untested, judgmental assumptions"
  - De Finetti presupposes exchangeability — doesn't help detect violations

  Waiting for the other two agents to complete before writing up the full literature review.

● Agent "Research Fitelson, Bovens, Titelbaum" completed

● Second agent back, strongly confirming the first. Key new findings:

  - Fitelson (2001): Defines confirmational independence formally (screening-off condition) but explicitly presupposes that evidence items are already individuated and the
  probability model is given. Never asks how the agent determines independence. Exactly the gap we identified.
  - Bovens & Hartmann (2003): Use Bayesian networks to model dependency structures, but independence is an input to their models, not an output. The choice of network structure
  is the modeler's decision.
  - Titelbaum (2022): The most comprehensive recent Bayesian epistemology textbook does not address evidence individuation at all. If this problem were well-known, it would
  appear here.
  - Additional finds: Claveau (2013) on variety-of-evidence, Pollock on evidence description levels, Kelly (SEP) noting "illegitimate double counting" without developing it.

  Both agents independently conclude: genuine gap, no satisfying Bayesian answer exists. Decision gate passes — we proceed as planned.

  Still waiting on lit-review-2 (Earman, Glymour, Achinstein) before writing up the full literature review.

❯ oh anohter thing we should cover as part of this (make sure thisis recorded somewhere to file right now): if we have something like electromagnatism, we need to have the
unified theory in both catchall theories for explaining electricitiy and magnatism -- we should invesitgate how this is handled and how it interacts with evidence individuation
