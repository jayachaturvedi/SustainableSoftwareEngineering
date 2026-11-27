# Sustainable Software Engineering
# DRIVE-Health Workshop 2026

Welcome to the Sustainable Software Engineering workshop!

This repository contains the teaching materials and practical exercises for exploring how to develop software that is maintainable, reusable, reliable and useful over time.

The workshop introduces five key principles of software sustainability. Each principle includes supporting materials and practical exercises designed to help you apply the concepts to real software development.

The practical exercises use Python and a Pythagoras calculator as a running example, allowing you to build on the same project as you explore each principle.

## Learning objectives

By the end of this workshop, you should have an understanding of:

- Why software sustainability matters for research.
- How good coding practices make software easier to maintain.
- How version control helps manage changes and supports collaboration.
- How software testing provides confidence that code works as expected.
- How service-based architectures support interoperability and reuse.
- How container technologies such as Docker support portability and reproducibility.

## The five principles

The workshop is organised around five principles of sustainable research software.

| Principle | Description | Key topics |
|---|---|---|
| 1. Coding practices | Writing code that is understandable, organised and maintainable. | Comments, meaningful names, functions, classes and error handling. |
| 2. Version control | Tracking changes and managing the development of software over time. | Git, GitHub, commits, branches, merging and collaboration. |
| 3. Software testing | Checking that software behaves as expected and can be trusted. | Unit testing, test cases, assertions and automated testing. |
| 4. Service-based architecture | Making software accessible to other applications and programming languages. | APIs, HTTP, JSON, Flask and interoperability. |
| 5. Container technologies | Packaging software and its dependencies into portable environments. | Docker, images, containers, Dockerfiles and Docker Compose. |

## Repository structure

The repository is organised into folders, with one folder for each of the five principles.

```text
sustainable-research-software/
│
├── README.md
│
├── exercises:
│
├── 1-coding-practices/
│   ├── exercises/
│   └── solutions/
│
├── 2-version-control/
│   ├── exercises/
│   └── solutions/
│
├── 3-testing-optional/
│   ├── exercises/
│   └── solutions/
│
├── 4-api/
│   ├── exercises/
│   └── solutions/
│
└── 5-docker/
    ├── exercises/
    └── solutions/
```

The exact contents of each folder may vary, but you should find the relevant practical exercises and supporting solutions within each section.

## How to use this repository

I recommend working through the principles in order, as each one builds on ideas introduced earlier in the workshop.

1. Start with the materials for the first principle.
2. Work through the practical exercises.
3. Experiment with the code and try to understand how it works.
4. Move on to the next principle.
5. Use the solutions only when you need help or want to check your work.

### Please try the exercises before looking at the solutions!

The solutions are included to help you understand the exercises and check your progress. However, you will get much more from the workshop if you attempt the tasks yourself first.

It is perfectly fine to make mistakes, experiment with the code and try different approaches. That is an important part of learning software development.

If you get stuck, revisit the teaching materials, discuss the problem with others or use the solutions to help you understand the next step.

## Running the practical exercises

Most of the practical exercises use Python.

Depending on the exercise, you may need some additional software or tools:

- Python 3
- Git
- A GitHub account
- Visual Studio Code or another code editor
- Flask for the service-based architecture practical
- Docker for the containerisation practical

Individual exercises will provide instructions about any additional requirements and how to install or configure them.

You can use your own computer or, where supported, GitHub Codespaces to work through the activities.

## Further learning and additional resources

The materials in this repository provide an introduction to the five principles, but there is much more to explore.

If you would like additional teaching materials, practical exercises and examples, take a look at the resources from previous workshops.

### Previous workshop repositories

- **Previous workshop 1:** [Martin Chapman's repository](https://github.com/martinteaching/sustainability/tree/master)
- **Previous workshop 2:** [Saif Latifi's repository](https://github.com/slatifi/drive-sustainable)

These repositories contain further material and exercises that you may find useful for developing your understanding of sustainable research software.

### Video resource: Pythagoras example

Previous workshop 1 also uses a Pythagoras calculator as a running example in a video to demonstrate how software can be progressively improved using the five sustainability principles.

You can watch the accompanying video here:

- **Sustainable Research Software – Pythagoras example:** [YouTube](https://www.youtube.com/watch?v=XsjLdUJ972Q&list=PLxyHJ_wep1_DPbvtFl_-EGyoz2pVt-n1 )

The video provides additional context and demonstrates how the different concepts can be applied to a single software project.

## A final note on sustainable research software

Software sustainability is about more than simply writing code that works.

Research software should be understandable, maintainable, testable, reusable and accessible to others. Good software engineering practices help ensure that research contributions can be preserved, verified and built upon by future researchers.

The aim of this workshop is to introduce practical techniques that help make that possible.

**Write software that works today, but also software that someone else can understand, use and maintain tomorrow.**

---

## Acknowledgements

These materials are intended for teaching and learning about sustainable research software. Please refer to the individual resources and repositories for any additional acknowledgements, licensing information and attribution requirements.

A lot of the content is inspired from materials of previous workshops conducted by Dr Martin Chapman and DRIVE-Health PhD student Saif Latifi. Huge thanks to them!

