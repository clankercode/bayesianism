/**
 * Bayesian inference engine with explicit catch-all hypothesis support.
 * Ported from demos/shared/bayesian_engine.py
 *
 * Cross-validated against Python:
 *   - posteriorWithCatchall([0.3,0.5], 0.2, [0.8,0.2], 0.5) => named[0] ≈ 0.5455
 *   - theory_comparison at pc=0.25, lc=0 => named[0] ≈ 0.5934
 */

"use strict";

const BayesEngine = (() => {

  /**
   * Standard Bayesian update without catch-all (closed-world).
   * @param {number[]} priors - P(Hi) for each hypothesis. Must sum to 1.
   * @param {number[]} likelihoods - P(E|Hi) for each hypothesis.
   * @returns {number[]} Posterior probabilities P(Hi|E).
   */
  function bayesianUpdate(priors, likelihoods) {
    const numerators = priors.map((p, i) => p * likelihoods[i]);
    const evidence = numerators.reduce((a, b) => a + b, 0);
    return numerators.map(n => n / evidence);
  }

  /**
   * Bayesian update with explicit catch-all hypothesis.
   * @param {number[]} priorsNamed - P(Hi) for each named hypothesis.
   * @param {number} priorCatchall - P(H_c) for the catch-all.
   * @param {number[]} likelihoodsNamed - P(E|Hi) for each named hypothesis.
   * @param {number} likelihoodCatchall - P(E|H_c) for the catch-all.
   * @returns {{named: number[], catchall: number, evidence: number}}
   */
  function posteriorWithCatchall(priorsNamed, priorCatchall, likelihoodsNamed, likelihoodCatchall) {
    const numNamed = priorsNamed.map((p, i) => p * likelihoodsNamed[i]);
    const numCatchall = priorCatchall * likelihoodCatchall;
    const evidence = numNamed.reduce((a, b) => a + b, 0) + numCatchall;

    if (evidence === 0) {
      // Edge case: zero evidence
      const n = priorsNamed.length;
      return {
        named: new Array(n).fill(0),
        catchall: 0,
        evidence: 0,
      };
    }

    return {
      named: numNamed.map(n => n / evidence),
      catchall: numCatchall / evidence,
      evidence: evidence,
    };
  }

  /**
   * Compute the range of P(Hi|E) as P(E|H_c) varies over [0, 1].
   * @param {number[]} priorsNamed
   * @param {number} priorCatchall
   * @param {number[]} likelihoodsNamed
   * @param {number} hypothesisIndex - Which named hypothesis to compute range for.
   * @param {number} [resolution=200] - Number of sample points.
   * @returns {{min: number, max: number, width: number, posteriors: number[], catchallLikelihoods: number[]}}
   */
  function posteriorSensitivityRange(priorsNamed, priorCatchall, likelihoodsNamed, hypothesisIndex, resolution = 200) {
    const posteriors = [];
    const catchallLikelihoods = [];
    const numI = priorsNamed[hypothesisIndex] * likelihoodsNamed[hypothesisIndex];
    const S = priorsNamed.reduce((sum, p, i) => sum + p * likelihoodsNamed[i], 0);

    for (let k = 0; k < resolution; k++) {
      const lc = k / (resolution - 1);
      catchallLikelihoods.push(lc);
      const evidence = S + priorCatchall * lc;
      posteriors.push(evidence > 0 ? numI / evidence : 0);
    }

    const min = Math.min(...posteriors);
    const max = Math.max(...posteriors);
    return { min, max, width: max - min, posteriors, catchallLikelihoods };
  }

  /**
   * Update sequentially on multiple pieces of evidence.
   * @param {number[]} priorsNamed - Initial P(Hi).
   * @param {number} priorCatchall - Initial P(H_c).
   * @param {number[][]} evidenceLikelihoods - List of arrays, each P(E_k|Hi).
   * @param {number[]} catchallLikelihoods - List of floats, each P(E_k|H_c).
   * @returns {{named: number[], catchall: number}[]}
   */
  function sequentialUpdateWithCatchall(priorsNamed, priorCatchall, evidenceLikelihoods, catchallLikelihoods) {
    let currentNamed = [...priorsNamed];
    let currentCatchall = priorCatchall;
    const history = [];

    for (let step = 0; step < evidenceLikelihoods.length; step++) {
      const result = posteriorWithCatchall(
        currentNamed, currentCatchall,
        evidenceLikelihoods[step], catchallLikelihoods[step]
      );
      currentNamed = [...result.named];
      currentCatchall = result.catchall;
      history.push({
        named: [...currentNamed],
        catchall: currentCatchall,
      });
    }

    return history;
  }

  // ---- Scenario definitions (from demos/shared/scenarios.py) ----

  const SCENARIOS = {
    theoryComparison: {
      names: ['H1 (Established)', 'H2 (Rival)', 'H3 (Older)'],
      priorsNamed: [0.45, 0.20, 0.10],
      priorCatchall: 0.25,
      likelihoodsNamed: [0.6, 0.85, 0.15],
    },

    divergentAgents: {
      names: ['H1', 'H2', 'H3'],
      priorsNamed: [0.30, 0.30, 0.15],
      priorCatchall: 0.25,
      likelihoodsNamed: [0.7, 0.4, 0.2],
      agent1CatchallLikelihood: 0.1,
      agent2CatchallLikelihood: 0.8,
      evidenceSequence: [
        [0.75, 0.35, 0.20],
        [0.60, 0.50, 0.30],
        [0.80, 0.40, 0.10],
        [0.65, 0.55, 0.25],
        [0.70, 0.45, 0.15],
        [0.55, 0.60, 0.35],
        [0.85, 0.30, 0.20],
        [0.50, 0.50, 0.40],
      ],
    },

    preRelativisticPhysics: {
      names: ['Newtonian Gravity', 'Modified Newtonian'],
      priorsNamed: [0.65, 0.15],
      priorCatchall: 0.20,
      likelihoodsNamed: [0.90, 0.70],
      evidenceSequence: [
        { likNamed: [0.95, 0.80], desc: 'Planetary orbits (good Newtonian fit)' },
        { likNamed: [0.85, 0.90], desc: 'Mercury perihelion (slight anomaly)' },
        { likNamed: [0.70, 0.85], desc: 'More precise Mercury data' },
        { likNamed: [0.60, 0.75], desc: 'Additional anomalies accumulate' },
      ],
    },

    refinement: {
      priorsBefore: [0.40, 0.25],
      priorHcBefore: 0.35,
      liksBefore: [0.7, 0.3],
      strategies: {
        conservative: { label: 'Conservative (H3 gets 5%)', fraction: 0.05 },
        moderate:     { label: 'Moderate (H3 gets 30%)',     fraction: 0.30 },
        aggressive:   { label: 'Aggressive (H3 gets 60%)',   fraction: 0.60 },
      },
    },
  };

  // ---- Self-test (run in console) ----
  function selfTest() {
    // Test 1
    const r1 = posteriorWithCatchall([0.3, 0.5], 0.2, [0.8, 0.2], 0.5);
    const t1 = Math.abs(r1.named[0] - 0.545455) < 0.001;
    console.log(`Test 1 (P(H1|E)=${r1.named[0].toFixed(6)}): ${t1 ? 'PASS' : 'FAIL'}`);

    // Test 2
    const r2 = posteriorWithCatchall([0.45, 0.20, 0.10], 0.25, [0.6, 0.85, 0.15], 0.0);
    const t2 = Math.abs(r2.named[0] - 0.5934) < 0.001;
    console.log(`Test 2 (P(H1|E)=${r2.named[0].toFixed(6)}): ${t2 ? 'PASS' : 'FAIL'}`);

    // Test 3: divergent agents final gap ~0.7477
    const d = SCENARIOS.divergentAgents;
    const h1 = sequentialUpdateWithCatchall(d.priorsNamed, d.priorCatchall, d.evidenceSequence, new Array(8).fill(0.1));
    const h2 = sequentialUpdateWithCatchall(d.priorsNamed, d.priorCatchall, d.evidenceSequence, new Array(8).fill(0.8));
    const gap = Math.abs(h1[7].named[0] - h2[7].named[0]);
    const t3 = Math.abs(gap - 0.7477) < 0.01;
    console.log(`Test 3 (gap=${gap.toFixed(4)}): ${t3 ? 'PASS' : 'FAIL'}`);

    return t1 && t2 && t3;
  }

  return {
    bayesianUpdate,
    posteriorWithCatchall,
    posteriorSensitivityRange,
    sequentialUpdateWithCatchall,
    SCENARIOS,
    selfTest,
  };
})();
