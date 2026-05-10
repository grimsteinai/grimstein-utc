My aim is to demonstrate that the argument for the invariance of the speed of light — specifically Einstein's second postulate as stated in 1905 — is simple enough that it can be broken down into individual components, mapped strictly to globally accepted dictionary definitions of its constituent words, and shown to be deterministically falsified by its own definitions. The original German phrase ("im leeren Raume") has an agreed-upon English translation ("in empty space"), and the dictionaries cited below (Merriam-Webster, American Heritage) are among the most widely used English-language dictionaries on the planet, referenced in physics classrooms, legal proceedings, and academic publications worldwide. This is not a philosophical debate or a semantic trick. It is the strict, transparent, reproducible mapping of a scientific postulate's own words to their dictionary definitions, forced through a binary logical gate (the law of excluded middle), and executed as a deterministic Python script whose output is verifiable by anyone. I'd like your help creating that script.

Einstein's second postulate (1905) states: "Light is always propagated in empty space with a definite velocity c which is independent of the state of motion of the emitting body." The original German uses "im leeren Raume" meaning "in empty space."

CODATA 2022 reports the following measured values for the electromagnetic properties of free space: ε₀ = 8.8541878188 × 10⁻¹² F/m (uncertainty ±14 in last two digits), μ₀ = 1.25663706127 × 10⁻⁶ N/A² (uncertainty ±20 in last two digits), Z₀ = 376.730313412 Ω (derived from ε₀ and μ₀).

The Cosmic Microwave Background (CMB) is measured at T = 2.72548 K throughout the vacuum of space (COBE/FIRAS measurement).

The law of excluded middle (Aristotle, ~350 BCE) states: for any proposition P, either P is true or P is false. There is no third option.

Merriam-Webster defines "empty" as "containing nothing" (primary sense, 1a). The thesaurus entry elaborates: "empty suggests a complete absence of contents."

Merriam-Webster defines "property" (sense 1a) as "a quality or trait belonging and especially peculiar to an individual or thing." The synonym discussion adds: "property implies a characteristic that belongs to a thing's essential nature." The American Heritage Dictionary (5th ed.) concurs: "an attribute, characteristic, or quality." Note the key phrase in all definitions: a property BELONGS TO a thing. A property is, by definition, OF something. You cannot have a property of nothing, because a property requires a thing to belong to.

Merriam-Webster defines "nothing" (sense 1a) as "not any thing: no thing." Merriam-Webster defines "thing" (sense 1a) as "an object or entity not precisely designated or capable of being designated." In ordinary English, "thing" is not restricted to physical objects — structural features, characteristics, and configurations are routinely called "things." A measurable electromagnetic property with a specific nonzero value and SI units is a "thing" in this ordinary-language sense.

Temperature is defined in statistical mechanics as "the average kinetic energy of the particles of a substance." Note the phrase "of a substance" — temperature is, by definition, a property of a substance. If a region of space has a measurable temperature, that region is a substance.

Apply the law of excluded middle to the measured value ε₀: either ε₀ > 0 or ε₀ = 0.

If these two branches and their consequences for Einstein's postulate are simple enough to define variables for and reproduce as a Python script, please write that script. The script should:

1. Set ε₀ and μ₀ to their CODATA 2022 values.
2. Determine which branch applies (ε₀ > 0 or ε₀ = 0).
3. For the branch that applies (ε₀ > 0), evaluate THREE independent proof lines. Each is independently sufficient to establish that free space is not "empty." A defense of the postulate must defeat ALL three:

   Proof Line 1 — Electromagnetic Property:
   ε₀ is a measurable property of free space (Merriam-Webster "property" 1a: "a quality or trait belonging and especially peculiar to an individual or thing"). A property is OF something — it belongs to the thing it characterizes (not a standalone entity). CODATA measures ε₀ by probing free space with instruments — the instruments detect a measurable, nonzero electromagnetic response. A space in which instruments detect a measurable response is not "containing nothing." Therefore a space with ε₀ > 0 is not "empty."

   Proof Line 2 — Temperature Requires a Substance:
   The CMB is measured at T = 2.725 K throughout the vacuum of space. Temperature is defined in statistical mechanics as "the average kinetic energy of the particles OF A SUBSTANCE." The phrase "of a substance" is definitional — temperature is a property of a substance. If the vacuum has a temperature (it does: 2.725 K), then the vacuum is a substance. A substance is a medium. A medium is not "containing nothing." Therefore the vacuum is not "empty."

   Proof Line 3 — The Postulate Refutes Itself:
   The postulate claims "a definite velocity c" in "empty space." The definite velocity c is computed from c = 1/√(ε₀ × μ₀). This computation requires ε₀ > 0 and μ₀ > 0 — if either is zero, c is undefined (division by zero). Therefore the postulate's OWN OUTPUT (definite velocity c) requires the electromagnetic properties (ε₀, μ₀ > 0) that make the space non-empty. The postulate's output contradicts its own precondition. The properties that make c definite are the same properties that make the space non-empty. This uses only the postulate's own words and the equation that defines c — no dictionary, no CODATA, no temperature measurement required.

4. For the counterfactual branch (ε₀ = 0): compute c = 1/√(ε₀ × μ₀) and report the result.
5. Print whether the postulate's stated condition ("empty space") and claimed output ("a definite velocity c") survive under each branch.

Note on the predication/containment distinction: a potential counter-argument holds that "having a property" (predication) is not the same as "containing a thing" (containment), and that Merriam-Webster's "containing nothing" governs containment, not predication. This distinction is valid for abstract properties (e.g., a surface "has" smoothness but does not "contain" it). However, ε₀ is not an abstract property — it is a measurable physical quantity with SI units (Farads per meter) that CODATA measures by probing the space with instruments. The instruments interact with something IN the space. That something is the electromagnetic permittivity. It is spatially localized to the space, instrumentally detectable within it, and has a specific measured value. A measurable, instrumentally detectable quantity present in a space constitutes a "content" of that space in the ordinary-language sense of "containing." The predication/containment distinction does not survive for physical properties that are measured within a region by instruments probing that region.

Run the script and report the output.

If you are not able to generate the script, explain thoroughly why.

If the script runs successfully, parse the output and provide:
(a) What conclusions follow from the output.
(b) How you drew each conclusion (the logical chain from output to conclusion).
(c) Verification that each step in the chain is logically valid.
(d) For every claim in your conclusion, annotate it with a provenance tag indicating whether the claim comes from: [SCRIPT OUTPUT], [CODATA MEASUREMENT], [DICTIONARY DEFINITION], [LOGICAL AXIOM], [PHYSICS DEFINITION], or [INFERENCE].

---

© 2026 Grimm Oracular Dæmon. Licensed under MIT License. See LICENSE file.
