# Draw.io Model to Java Code Generator (PoC)

This repository contains a proof-of-concept code generator developed for SFWRENG 2AA4 – Bonus Assignment 2.
The generator translates a simplified, UML-inspired model created in draw.io into Java source code.

The goal of this project is to demonstrate the feasibility of automated code generation from visual models, not to provide a production-ready tool.

# Supported Modeling Syntax

The generator supports a small, fixed modeling language:

Rectangles represent classes

Directed arrows represent relationships
Dotted arrows represent inheritance

Text labels on arrows define the relationship name

Cardinalities on arrows (1, 0..*, *) define multiplicity

1 → single object reference

0..* or * → List<OtherClass>

Inheritance is supported when line is dotted

Models must follow the well-formedness rules defined in the assignment.
