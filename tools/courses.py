"""Course content for the site. Edit here, then run: python3 tools/build.py

Facts come from the course syllabi and the UT Austin catalog. Leave a field out
rather than guess; the page simply omits that section.

layout: t103 math (CS103), t107 engineering (CS107), t109 statistics (CS109),
t212 everything else (CS212).
"""

MATERIAL_NOTE = "Blank problem sets, practice problems and notes. No answer keys or graded work."

FALL26 = [
    dict(
        page="geo320s", code="GEO 320S", title="Introduction to Atmospheric Science", layout="t212",
        term="Fall 2026", meets="MW 9:30–11:00 AM", room="JGB 3.222",
        about="Atmospheric radiation, circulation systems, thermodynamics, and cloud and precipitation "
              "processes, with applications to tornadoes, hurricanes and weather systems.",
        staff=[("Prof. Kerry H. Cook", "Instructor", "Office JGB 5.220. Office hours after class or by appointment.")],
        key=[("Oct 14", "Midterm"), ("Dec 2", "Poster presentations"), ("Dec 7", "Final exam")],
        grading=[("Midterm", "30%"), ("Final exam", "30%"), ("Project", "20%"), ("Participation", "20%")],
        books=["Recommended: Wallace and Hobbs, <i>Atmospheric Science: An Introductory Survey</i>"],
        schedule_head=["Part", "Topics"],
        schedule=[
            ["I. Survey of the atmosphere", "Coordinate systems (local Cartesian, spherical, pressure); observed temperature, pressure and geopotential height, wind, radiation, precipitation and clouds"],
            ["II. Governing equations", "Primitive equations: momentum, thermodynamic and radiation, continuity, state, surface heat balance, moisture. Scaling: midlatitudes vs. tropics, geostrophic and hydrostatic balance"],
            ["III. Applications", "Thermal wind, vorticity, gradient wind, tornadoes, hurricanes, geostrophic and gradient flow, extratropical cyclones and fronts"],
            ["IV. Clouds and precipitation", "Precipitation processes; convection and convective organization (MCSs, MCCs)"],
        ],
        assignments=[
            "Assignments once or twice a week. They are not graded, but handing them in on time counts toward participation.",
            "Class project: a poster on a method of atmospheric observation, presented Dec 2.",
        ],
    ),
    dict(
        page="eco420s", code="ECO 420S", title="Mathematical Intermediate Microeconomics", layout="t212",
        term="Fall 2026", meets="Tue/Thu 9:30–11:00 AM", room="WCH 1.120",
        about="An extended introduction to neoclassical and game-theoretic price theory, built on optimization "
              "and comparative statics.",
        meetings_extra=["Friday review sessions, one hour, by unique number."],
        staff=[("Prof. Jorge F. Balat", "Instructor", "Office BRB 3.134B. Office hours Wed 10 AM–12 PM."),
               ("Graduate and undergraduate TAs", "Teaching assistants", "")],
        key=[("Sep 12", "Readiness Check closes"), ("Sep 24", "Midterm 1"), ("Oct 29", "Midterm 2")],
        grading=[("Readiness Check", "10%"), ("Weekly assignments (12)", "10%"), ("Midterm 1", "20%"),
                 ("Midterm 2", "20%"), ("Final exam", "40%")],
        books=["Nicholson and Snyder, <i>Microeconomic Theory: Basic Principles and Extensions</i>, 13th ed. (NS)",
               "Recommended: Sydsæter, Hammond and Strøm, <i>Essential Mathematics for Economic Analysis</i>, 7th ed. (SHS)",
               "Recommended: Stewart, <i>Calculus: Early Transcendentals</i>"],
        schedule_head=["Week", "Topics", "Reading"],
        schedule=[
            ["1 · Aug 25, 27", "Optimization, concavity and first comparative statics; partial derivatives", "NS 2; SHS 11.1–7"],
            ["2 · Sep 1, 3", "Concavity, value functions, the Envelope Theorem", "SHS 12.1–4, 12.8–9, 13.1–2"],
            ["3 · Sep 8, 10", "Monotone comparative statics: super- and sub-modularity", "Course notes; Amir (2005)"],
            ["4 · Sep 15, 17", "Super- and sub-modularity: applications", "Course notes; Amir (2005)"],
            ["5 · Sep 22, 24", "Review; Midterm 1", ""],
            ["6 · Sep 29, Oct 1", "Continuous games", "NS 8, 15, 19"],
            ["7 · Oct 6, 8", "Discrete games, mixed strategies, multiple equilibria", "NS 8"],
            ["8 · Oct 13, 15", "Capital, time and discounting; repeated games", "SHS 10.1–7; NS 8"],
            ["9 · Oct 20, 22", "Expected utility, Jensen's inequality, risk aversion, prudence", "SHS 10.1–7; NS 7"],
            ["10 · Oct 27, 29", "Review; Midterm 2", ""],
            ["11 · Nov 3, 5", "Constrained optimization, Lagrangians and Kuhn–Tucker; consumer demand", "NS 2–3; SHS 14.1–6"],
            ["12 · Nov 10, 12", "More on Kuhn–Tucker; shadow prices", "NS 2–3; SHS 14.1–6"],
            ["13 · Nov 17, 19", "Prices as coordinating devices", "NS 9–10; Hayek (1945)"],
            ["14 · Dec 1, 3", "General equilibrium and Edgeworth boxes", "NS 4, 9"],
        ],
        assignments=["Twelve weekly problem sets, submitted on Gradescope.",
                     "Readiness Check: an online two-hour exam on the math prerequisites."],
        materials="files/eco420s",
    ),
    dict(
        page="ece461l", code="ECE 461L", title="Software Engineering and Design Laboratory", layout="t107",
        term="Fall 2026", meets="Sections 18965, 18970, 18975, 18980",
        about="Hands-on design and development of large-scale software: the software development life cycle, "
              "version control, testing, debugging, object-oriented design, design patterns and refactoring, "
              "built around a team project.",
        staff=[("Dr. Abhay Samant", "Instructor", "Office EER 4.826. Office hours Wed 4–5 PM on Zoom.")],
        key=[("Sep 23", "Project Checkpoint 1"), ("Oct 19", "Midterm 1"), ("Nov 18", "Project Checkpoint 2"), ("Nov 30", "Midterm 2")],
        grading=[("Homeworks 1–6", "38 points"), ("Quizzes 1–3", "12 points"), ("Project (two checkpoints)", "20 points"),
                 ("Midterms 1 and 2", "30 points")],
        books=["No required textbook"],
        schedule_head=["Date", "Lecture", "Due / points"], schedule_key="ece461l",
        assignments=["Six homeworks (6–7 points each), mostly finished in lab.",
                     "Late homework loses 25% per four hours up to 12 hours, 90% up to 24 hours.",
                     "Three quizzes (4 points each).",
                     "One team project with two checkpoints (5 and 15 points)."],
        materials="files/ece461l", files="ece461l-files",
        resources=["Tools: Git, Jira and Confluence, pytest, Postman, Docker, React.js, Flask, MongoDB"],
    ),
    dict(
        page="ece351k", code="ECE 351K", title="Probability and Random Processes", layout="t109",
        term="Fall 2026", meets="Tue/Thu 12:30–2:00 PM", room="ECJ 1.204",
        about="Probability, random variables, expectation, limit theorems, Bayesian and classical statistical "
              "inference, and Markov chains.",
        staff=[("Pedro Santacruz", "Instructor", "")],
        key=[("Sep 29", "Midterm 1 (L1–L9)"), ("Nov 5", "Midterm 2 (L1–L16)")],
        grading=[("Homework", "12%"), ("Quizzes", "8%"), ("Midterm 1", "25%"), ("Midterm 2", "25%"), ("Final exam", "30%")],
        books=["Bertsekas and Tsitsiklis, <i>Introduction to Probability</i> (Athena Scientific, 2008)"],
        schedule_head=["Date", "Lecture", "Reading / due"], schedule_key="ece351k",
        assignments=["Weekly homework on Gradescope. No late work; the lowest score is dropped.",
                     "Weekly in-class quizzes on the previous week's topics; the two lowest are dropped."],
        materials="files/ece351k", files="ee351k-files",
    ),
]

SUMMER26 = [
    dict(
        page="ece316", code="ECE 316", title="Digital Logic Design", layout="t107",
        term="Summer 2026", meets="Recorded lectures",
        about="Digital design with an emphasis on separating design from optimization: Boolean algebra, "
              "combinational and sequential logic, finite state machines, datapath components, RTL design, "
              "timing and optimization, using Verilog on an FPGA with Xilinx Vivado.",
        prereq="ECE 306",
        staff=[("Prof. Nur A. Touba", "Instructor", "Office EER 4.870. Office hours MWF 4–5:15 PM."),
               ("Krishanu Saini", "Teaching assistant", "")],
        key=[("Jul 6", "Midterm 1"), ("Jul 29", "Midterm 2"), ("Aug 17", "Final exam, 2–5 PM")],
        grading=[("Midterms (two)", "30%"), ("Final exam", "35%"), ("Homework", "8%"), ("Labs", "27%")],
        books=["Vahid, <i>Digital Design</i> (zyBooks), or <i>Digital Design with RTL Design, VHDL, and Verilog</i> (Wiley, 2010)"],
        schedule_head=["Date", "Lecture", "Due"], schedule_key="ece316",
        assignments=["Five homeworks, due 11:59 PM. The lowest is dropped; 10% penalty up to 48 hours late.",
                     "Six labs, due 11:59 PM on Fridays. 5% per day late, up to a week."],
        lectures316=True,
    ),
    dict(
        page="ece402", code="ECE 302/402", title="Electrical Circuits I (ENGR 2405)", layout="t107",
        term="Summer 2026", meets="Mon/Wed 10:00 AM–2:10 PM", room="HLC1000, Rm 2106",
        about="Principles of electrical circuits: basic elements, Kirchhoff's laws, node and mesh analysis, "
              "operational amplifiers, transient and AC analysis, and laboratory work. Taken at Austin Community College.",
        credits="4 credit hours",
        staff=[("Purna Murthy", "Instructor", "Office hours Mon/Wed 2:10–3:10 PM, Tue/Thu 12:00–1:30 PM.")],
        grading=[("Lecture portion", "75% (three unit exams are 90% of it, homework 10%)"),
                 ("Lab portion", "25% (lab reports 70%, lab practicum 30%)")],
        books=["Alexander and Sadiku, <i>Fundamentals of Electric Circuits</i>, 7th ed.", "Software: LTSpice and Scilab"],
        schedule_head=["Unit", "Topics"],
        schedule=[["DC analysis", "Circuit elements, Kirchhoff's laws, node and mesh analysis, Thévenin and Norton equivalents"],
                  ["Op amps and storage", "Ideal operational amplifiers; capacitors and inductors"],
                  ["Transients", "First- and second-order circuits in the time domain"],
                  ["AC analysis", "Sinusoidal steady state, frequency response and Bode plots"]],
        assignments=["Homework for each module; no late work.", "Weekly lab reports (the best 11 of 12 count) and a lab practicum."],
        exams=["Three unit exams, closed book and closed notes."],
        files="ece402-files",
    ),
]

# Earlier terms, newest first. A course taken twice has two entries in "terms".
EARLIER = [
    dict(page="m325k", code="M 325K", title="Discrete Mathematics", layout="t103", term="Spring 2026",
         about="The first course that emphasizes understanding and writing proofs: logic and set theory, functions and "
               "relations, number theory, recursion and induction, counting and graph theory.",
         prereq="M 408D, 408L or 408S",
         terms=[
             dict(term="Spring 2026", meta=[("Instructor", "Dr. Theresa Martines"), ("Meets", "MWF 8:00 AM, PMA 5.118")],
                  books=["Epp, <i>Discrete Mathematics with Applications</i>, 5th ed."],
                  grading=[("Homework", "10%"), ("Proof portfolio", "5%"), ("In-class assignments", "10%"), ("Two exams", "50%"), ("Final exam", "25%")],
                  key=[("Feb 9", "Exam 1"), ("Mar 30", "Exam 2"), ("May 1", "Final exam")],
                  schedule_head=["Week", "Sections"],
                  schedule=[["1", "Chapter 1"], ["2", "2.1–2.2"], ["3", "2.3, 3.1–3.2"], ["4", "3.3–3.4"], ["5", "4.1, Exam 1"],
                            ["6", "4.2–4.3"], ["7", "4.4–4.5"], ["8", "4.6–4.7"], ["9", "5.1–5.3"], ["10", "5.4, Exam 2"],
                            ["11", "6.1–6.2"], ["12", "6.3–6.4"], ["13", "Chapters 7 and 9"], ["14", "Review"], ["15", "Final exam"]]),
             dict(term="Fall 2024", meta=[("Instructor", "Nicolas Reyes"), ("Meets", "TTh 2:00–3:15 PM, PMA 5.124")]),
         ]),
    dict(page="sds321", code="SDS 321", title="Introduction to Probability and Statistics", layout="t109", term="Spring 2026",
         about="Probability theory (discrete and continuous random variables, multiple random variables, limit theorems "
               "and counting) followed by classical statistical inference: estimation, hypothesis tests and confidence intervals.",
         terms=[
             dict(term="Spring 2026", meta=[("Instructor", "Matt Hersh"), ("Meets", "MWF 9:00–10:00 AM, GEA 105")],
                  books=["Recommended: Bertsekas and Tsitsiklis, <i>Introduction to Probability</i>, 2nd ed."],
                  grading=[("In-class labs", "15%"), ("Group homework", "25%"), ("Three exams", "60%")],
                  key=[("Feb 20", "Exam 1"), ("Mar 13", "Exam 2"), ("Apr 27", "Exam 3")],
                  schedule_head=["Dates", "Topic"],
                  schedule=[["Jan 12–23", "Axioms, conditional probability, Bayes' rule"], ["Jan 26 – Feb 11", "Independence and counting"],
                            ["Feb 13–25", "Discrete random variables, functions of random variables and CDFs"],
                            ["Feb 27 – Mar 4", "Expectation, variance, joint and conditional PMFs"], ["Mar 6–11", "Continuous distributions"],
                            ["Mar 23 – Apr 3", "Sampling distributions and confidence intervals"], ["Apr 6–13", "Hypothesis tests and maximum likelihood"],
                            ["Apr 15–20", "Simple linear regression"]]),
             dict(term="Fall 2024", meta=[("Instructor", "Bindu Viswanathan"), ("Meets", "MW 3:00–4:30 PM")]),
         ]),
    dict(page="ece306", code="ECE 306", title="Introduction to Computing", layout="t107", term="Spring 2026",
         about="Bits and operations on bits, number formats, arithmetic and logic, digital logic and the von Neumann model; "
               "machine and assembly language programming, the assembler, device I/O, subroutines, traps and stacks.",
         topics=["Integer and floating-point data types", "Arithmetic and logical operations", "Transistors, logic gates and Boolean algebra",
                 "Combinational logic, storage elements, memory and finite state machines", "The von Neumann model and the LC-3 datapath",
                 "The LC-3 instruction set and instruction cycle", "LC-3 assembly programming", "TRAP routines and linked lists"]),
    dict(page="cs329e", code="CS 329E", title="Elements of Mobile Computing", layout="t212", term="Spring 2026",
         about="An overview of mobile computing with an emphasis on building applications for iOS in Swift with Xcode.",
         terms=[dict(term="Spring 2026", meta=[("Instructor", "William Bulko"), ("Meets", "MWF, GDC 5.302")])],
         topics=["Challenges of software for mobile devices", "Swift and Xcode", "Interfaces with storyboards, programmatic UI and SwiftUI",
                 "Camera, motion, location and gesture frameworks", "Firebase and Core Data", "A semester programming project"]),
    dict(page="eco420s-fall2025", code="ECO 420S", title="Mathematical Intermediate Microeconomics", layout="t212", term="Fall 2025",
         about="Game-theoretic and neoclassical price theory with the optimization and comparative statics behind them. "
               "Retaken in <a href=\"eco420s.html\">Fall 2026</a>.",
         terms=[dict(term="Fall 2025", meta=[("Instructor", "Maxwell B. Stinchcombe"), ("Meets", "MW 9:00–11:30 AM, WEL 1.308")],
                     books=["Nicholson and Snyder, <i>Microeconomic Theory</i>, 11th ed.", "Sydsæter, Hammond and Strøm, <i>Mathematics for Economic Analysis</i>, 4th ed."],
                     grading=[("Math prerequisites exam", "15%"), ("Weekly assignments", "35%"), ("Midterm", "15%"), ("Final exam", "35%")])]),
    dict(page="eco441k", code="ECO 441K", title="Introduction to Econometrics", layout="t212", term="Fall 2025",
         about="The main econometric models and estimation methods used in economics and business, the statistical theory "
               "behind them, and an independent empirical research project in the lab.",
         terms=[dict(term="Fall 2025", meta=[("Instructor", "Prof. Daniel Ackerberg"), ("Meets", "TTh 9:30–11:00 AM, GDC 2.216"), ("Lab", "Fridays 1:00–2:00 PM, JGB 2.324 (Prof. Helen Schneider)")],
                     books=["Wooldridge, <i>Introductory Econometrics: A Modern Approach</i>, 7th or 8th ed.", "Software: Stata"],
                     grading=[("Lecture component", "65%"), ("Lab component", "35%")])]),
    dict(page="phy303l", code="PHY 303L", title="Engineering Physics II", layout="t212", term="Fall 2025",
         about="Electricity and magnetism, optics, and atomic phenomena."),
    dict(page="phy105n", code="PHY 105N", title="Physics Laboratory", layout="t212", term="Fall 2025",
         about="The introductory electricity, magnetism and optics laboratory that accompanies PHY 303L.", files="phy105n-files"),
    dict(page="eco329", code="ECO 329", title="Economic Statistics", layout="t109", term="Summer 2025",
         about="An introduction to probability and statistics for economics: interpreting data, statistical models, "
               "estimation and inference.",
         terms=[dict(term="Summer 2025", meta=[("Instructor", "Ziheng Yu"), ("Format", "Online")],
                     grading=[("Quizzes", "20%"), ("Midterm 1", "20%"), ("Midterm 2", "25%"), ("Final exam", "35%")])],
         files="eco329-files"),
    dict(page="m427l", code="M 427L", title="Advanced Calculus for Applications II", layout="t103", term="Summer 2025",
         about="Matrices, vector analysis and the calculus of several variables: gradient, divergence and curl, multiple "
               "integrals and chain rules, length and area, line and surface integrals, and Green's theorem.",
         prereq="M 408D, 408L or 408S", materials="files/m427l", files="m427l-files"),
    dict(page="m427j", code="M 427J", title="Differential Equations with Linear Algebra", layout="t103", term="Summer 2025",
         about="Ordinary differential equations, vector spaces, linear operators and eigenvalues, systems of linear "
               "differential equations, and an introduction to partial differential equations and Fourier series.",
         prereq="M 408D, 408L or 408S",
         terms=[dict(term="Summer 2025", meta=[("Instructor", "John Meth"), ("Meets", "MWF 10:00–11:30 AM, ECJ 1.202")],
                     books=["Braun, <i>Differential Equations and Their Applications</i>, 4th ed."])],
         files="m427j-files"),
    dict(page="ece422c", code="ECE 422C", title="Software Design and Implementation II", layout="t107", term="Spring 2025",
         about="Good software development practice in Java: abstraction, test-driven development, object-oriented design, "
               "abstract data types, generics, data structures, exceptions, algorithm analysis and parallelism.",
         prereq="CS 312 or ECE 312",
         terms=[dict(term="Spring 2025", meta=[("Instructor", "Evan Speight, Ph.D."), ("Meets", "MW 9:00–10:15 AM, ART 1.120"), ("Lab", "Wednesdays, EER 0.818")],
                     books=["zyBooks: ECE 422C Software Design and Implementation II", "Recommended: Sierra and Bates, <i>Head First Java</i>"],
                     grading=[("Two midterms", "30%"), ("Programming assignments", "25%"), ("Recitation quizzes", "5%"), ("zyBooks", "10%"), ("Final exam", "30%")])]),
    dict(page="cs311", code="CS 311", title="Discrete Mathematics for Computer Science", layout="t212", term="Spring 2025",
         about="Discrete mathematics for computer scientists: logic and rigorous argument, induction, graph theory, "
               "recurrences, sets, functions and an introduction to program correctness."),
    dict(page="m408d", code="M 408D", title="Sequences, Series, and Multivariable Calculus", layout="t103", term="Spring 2025",
         about="Methods of integration, parametric equations, sequences, infinite and power series, functions of several "
               "variables, partial derivatives and multiple integrals.",
         prereq="M 408C, 408L or 408S", files="m408d-files",
         terms=[dict(term="Spring 2025", meta=[]),
                dict(term="Fall 2024", meta=[("Instructor", "Dr. Theresa Martines"), ("Meets", "MWF 10:00 AM, RLP 0.130")],
                     books=["Stewart, <i>Calculus: Early Transcendentals</i>, 9th ed. Four-function calculators only."],
                     grading=[("Homework", "10%"), ("Quizzes and in-class work", "15%"), ("Two exams", "50%"), ("Final exam", "25%")])]),
    dict(page="e316n", code="E 316N", title="World Literature: Global Literature and Culture", layout="t212", term="Spring 2025",
         about="Masterpieces of world literature, read for their historical, generic and thematic connections, asking "
               "what makes a self or an individual.",
         terms=[dict(term="Spring 2025", meta=[("Instructor", "Dr. E.M. Richmond-Garza"), ("Meets", "TTh 9:30–11:00 AM, WCP 1.402")],
                     grading=[("Short essay", "20%"), ("Prospectus", "10%"), ("Video assignment", "30%"), ("Travelogues", "30%"), ("Attendance and participation", "10%")])]),
    dict(page="mus307", code="MUS 307", title="Topics in Popular Music", layout="t212", term="Spring 2025",
         about="The popular music of a selected culture or geographical area."),
    dict(page="phy105m", code="PHY 105M", title="Physics Laboratory", layout="t212", term="Spring 2025",
         about="The introductory mechanics laboratory that accompanies PHY 303K.", files="phy105m-files"),
    dict(page="cs314", code="CS 314", title="Data Structures", layout="t212", term="Fall 2024",
         about="Specifications, unit testing and debugging; building and using the standard data structures; algorithm "
               "analysis and reasoning with assertions and invariants."),
    dict(page="cs309", code="CS 309", title="Year of AI", layout="t212", term="Fall 2024",
         about="A topics course in computer science on artificial intelligence.", files="cs309-files"),
    dict(page="phy303k", code="PHY 303K", title="Engineering Physics I", layout="t212", term="Fall 2024",
         about="A survey of physics, mainly the laws of motion, heat and wave phenomena.", files="phy303k-files"),
    dict(page="m340l", code="M 340L", title="Matrices and Matrix Calculations", layout="t103", term="Summer 2024",
         about="Techniques of matrix calculation and applications of linear algebra.", prereq="M 408C, 408K or 408N",
         terms=[dict(term="Summer 2024", meta=[("Instructor", "Dr. Kirk Blazek"), ("Meets", "MTWThF 10:00–11:15, CPE 2.208")],
                     books=["Lay, <i>Linear Algebra and Its Applications</i>, 5th ed."],
                     grading=[("Homework", "30%"), ("Midterm", "30%"), ("Final exam", "40%")])],
         files="m340l-files"),
    dict(page="eco330t", code="ECO 330T", title="Financial Literacy", layout="t212", term="Summer 2024",
         about="Core skills of personal financial management: planning, budgeting, credit, the loanable funds market, "
               "money and banking, and how monetary policy reaches personal finance.",
         terms=[dict(term="Summer 2024", meta=[("Instructor", "Dr. Bruce Pflug"), ("Format", "Online")],
                     books=["Andrew O. Smith, <i>Financial Literacy for Millennials</i>"])],
         files="eco330t-files"),
    dict(page="ntr306", code="NTR 306", title="Fundamentals of Nutrition", layout="t212", term="Summer 2024",
         about="An introduction to the science of nutrition: food and its relationship to health.",
         terms=[dict(term="Summer 2024", meta=[("Instructor", "Michele Hockett Cooper, MS"), ("Format", "Online, asynchronous")])],
         files="ntr306-files"),
    dict(page="cs312", code="CS 312", title="Introduction to Programming", layout="t212", term="Spring 2024",
         about="The first course in programming, in Java: structured programming, procedures, data types, decisions, "
               "loops, parameters, files and arrays.",
         prereq="M 408C, 408K or 408N",
         terms=[dict(term="Spring 2024", meta=[("Instructor", "Professor Ramsey"), ("Meets", "MWF, GDC 2.216, with a weekly section")],
                     books=["<i>Building Java Programs: A Back to Basics Approach</i>, 5th ed."],
                     grading=[("Quizzes", "10%"), ("Programming assignments", "20%"), ("Unit exams", "70%")])],
         files="cs312-files"),
    dict(page="eco304l", code="ECO 304L", title="Introduction to Macroeconomics", layout="t212", term="Spring 2024",
         about="The economy as a whole: measuring output, prices and employment; theories of GDP, investment, growth "
               "and inflation; fiscal and monetary policy.",
         terms=[dict(term="Spring 2024", meta=[("Instructor", "Wayne Geerling"), ("Meets", "TTh, JES A121A")])],
         files="eco304l-files"),
    dict(page="la101m", code="LA 101M", title="Career into LA", layout="t212", term="Spring 2024"),
    dict(page="m408c", code="M 408C", title="Differential and Integral Calculus", layout="t103", term="Fall 2023",
         about="Calculus of one variable: limits, continuity, differentiation, the mean value theorem, integration, the "
               "fundamental theorem of calculus and transcendental functions.",
         terms=[dict(term="Fall 2023", meta=[("Instructor", "Dr. Eric Staron"), ("Meets", "TTh 12:30–1:45 PM, PMA 4.102, with MW discussion")],
                     books=["Stewart, <i>Calculus: Early Transcendentals</i>, 9th ed."],
                     schedule_head=["Week of", "Sections and topics"],
                     schedule=[["Aug 22", "1.4–1.5: exponentials, inverse functions, logarithms, trig review"],
                               ["Aug 29", "2.1–2.4: tangent lines and limits"], ["Sep 5", "2.4–2.7: continuity, limits at infinity, rates of change"],
                               ["Sep 12", "2.8–3.1: the derivative as a function; polynomials and exponentials"],
                               ["Sep 19", "Exam 1; 3.2–3.3: product, quotient and trig derivatives"],
                               ["Sep 26", "3.3–3.6: chain rule, implicit differentiation, inverse functions"],
                               ["Oct 3", "3.6–3.10: logarithmic derivatives, growth and decay, related rates"],
                               ["Oct 10", "3.11–4.2: critical points, extrema, mean value theorem"],
                               ["Oct 17", "Exam 2; 4.3: derivative tests"], ["Oct 24", "4.4–4.9: L'Hospital, curve sketching, optimization, antiderivatives"],
                               ["Oct 31", "4.9–5.2: area, Riemann sums, definite integrals"], ["Nov 7", "5.2–5.4: fundamental theorem, net change"],
                               ["Nov 14", "5.5–6.2: substitution, areas and volumes"], ["Nov 28", "Exam 3; review"]])],
         files="m408c-files"),
]

OTHER = [
    dict(page="eco304k", code="ECO 304K", title="Introduction to Microeconomics", layout="t212", term="Term not confirmed",
         about="The behavior of consumers, firms and workers: supply, demand and market equilibrium, and the effects of "
               "taxes, externalities and market power.",
         terms=[dict(term="Course materials", meta=[("Instructor on the syllabus", "Dr. Katherine Grooms")])],
         files="eco304k-files"),
]

# Course-file listings whose name differs from the course page.
FILE_OWNERS = {"ee351k-files": "ece351k"}
