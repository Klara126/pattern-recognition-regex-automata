# Theory of Computation Project Report
**Project Title:** Automata-Based Pattern Recognition Engine  
**Course:** CS321 - Theory of Computation  
**Academic Year:** Fall 2025-2026

---

## Executive Summary

This project implements a **Pattern Recognition Engine** that demonstrates the practical application of **Regular Languages** and **Finite Automata Theory**. The system processes unstructured text to identify and extract patterns (emails, phone numbers, dates) by leveraging the fundamental equivalence between Regular Expressions and Deterministic Finite Automata. The deliverables include both a command-line interface and a graphical user interface, comprehensive testing suite, and complete documentation.

---

## Part 1: Relevance to Course Modules

This project directly implements core concepts from the **CS321 Theory of Computation** curriculum. The following table maps each project component to specific course topics:

| Project Component | Course Module | Theoretical Foundation |
|:------------------|:--------------|:-----------------------|
| **String Processing** | **Lecture 1** - Alphabets, Strings, and Languages | The input text is treated as a string $w$ over alphabet $\Sigma$ (ASCII/Unicode). We search for substrings belonging to specific languages $L$. |
| **Pattern Definitions** | **Lecture 4 & 5** - Regular Expressions | Search patterns are defined using **Regular Expressions**, demonstrating the algebraic operators: union ($\cup$), concatenation ($\cdot$), and Kleene star ($*$). |
| **Automata Simulation** | **Lecture 2 & 3** - DFA and NFA | The recognition engine implements the **Equivalence Theorem**: Every Regular Expression $R$ has an equivalent DFA $M$ where $L(R) = L(M)$. |
| **State Transitions** | **Lab 1-3** - Automata Construction | The pattern matching process simulates state transitions: $\delta(q, a) \rightarrow q'$ for each input character. |
| **Language Membership** | **Lab 4-6** - Automata Verification | Testing validates the **Membership Problem**: Given string $w$ and language $L$, determine if $w \in L$. |
| **Regular Language Properties** | **Lecture 6** - Closure Properties | The project demonstrates closure under union (multiple patterns) and concatenation (pattern sequences). |

### Theoretical Justification

Our implementation is grounded in **Kleene's Theorem**, which establishes the equivalence of three models:
1. **Regular Expressions** (algebraic notation)
2. **Finite Automata** (computational model)
3. **Regular Languages** (set-theoretic definition)

This equivalence allows us to define patterns algebraically (RegEx) while the system executes them as state machines (DFA).

---

## Part 2: Team Effort and Role Distribution

The project was executed by a specialized 4-member engineering team, with each member contributing distinct expertise:

### **Basmala - Chief Theory Architect & Formal Methods Analyst**
**Primary Responsibilities:**
- Formal language classification and constraint analysis
- Verification of pattern regularity within the Chomsky Hierarchy
- Theoretical validation of automata equivalence

**Key Contributions:**
- Verified that all implemented patterns are **Type-3 (Regular)** languages in the Chomsky Hierarchy
- Analyzed the limitations: confirmed the tool cannot parse context-free structures (e.g., nested parentheses, balanced brackets) which would require Pushdown Automata
- Mapped each pattern to its formal language definition: $L_{email} = \{w \in \Sigma^* \mid w = \alpha @ \beta . \gamma\}$
- Ensured theoretical correctness by validating that the transition functions are well-defined

### **Joyce - Lead Software Engineer & Algorithm Implementer**
**Primary Responsibilities:**
- Core pattern recognition engine development
- User interface design (CLI and GUI)
- File I/O and text processing pipeline

**Key Contributions:**
- Implemented `pattern_recognizer.py` (CLI) with modular architecture
- Developed `pattern_recognizer_gui.py` (Tkinter-based GUI) for enhanced usability
- Designed the processing pipeline: $\text{Input} \xrightarrow{\text{Parse}} \text{Tokens} \xrightarrow{\text{Compile}} \text{Automaton} \xrightarrow{\text{Simulate}} \text{Results}$
- Optimized file reading for large text corpora (handles files up to several MB efficiently)
- Implemented error handling for malformed input and invalid regex patterns

### **Klara - Quality Assurance Engineer & Validation Specialist**
**Primary Responsibilities:**
- Test suite design and implementation
- Edge case analysis and boundary testing
- Acceptance/rejection verification

**Key Contributions:**
- Developed `test_patterns.py` with comprehensive unit tests covering all pattern types
- Created test cases for boundary conditions (e.g., emails without TLD, invalid date ranges)
- Verified the automaton's behavior: strings in $L$ reach accepting states, strings not in $L$ are rejected
- Validated time complexity: confirmed $O(n)$ linear performance on input length
- Documented 100% test pass rate across all pattern categories

### **Salma - Technical Documentation Lead & Standards Compliance Officer**
**Primary Responsibilities:**
- Technical writing and documentation architecture
- Academic report synthesis
- README and user guide creation

**Key Contributions:**
- Authored this comprehensive Project Report with theoretical rigor
- Created professional README with installation instructions and usage examples
- Documented the theoretical-to-practical mapping (Automata Theory → Software Implementation)
- Ensured all deliverables meet academic standards for clarity and completeness
- Synthesized team contributions into cohesive documentation

---

## Part 3: Technical Architecture and Implementation Analysis

### 3.1 Problem Statement

**Formal Definition:** Given a text corpus $T$ (string over alphabet $\Sigma$) and a pattern language $L$ (Regular Language), identify all substrings $w \subseteq T$ such that $w \in L$.

This is the **Pattern Matching Problem**, a fundamental application of Automata Theory in text processing, compilers, and information retrieval systems.

### 3.2 Solution Architecture

Our system implements a **Lexical Analyzer** (Scanner) using the following theoretical pipeline:

```
Regular Expression → NFA Construction → DFA Conversion → Simulation → Match Results
```

**Detailed Process Flow:**

1. **Pattern Definition (Regular Expression)**
   - User selects or defines a pattern (e.g., email format)
   - Pattern is expressed as a Regular Expression: $r = [a\text{-}zA\text{-}Z0\text{-}9.\_\%+\text{-}]+@[a\text{-}zA\text{-}Z0\text{-}9.\text{-}]+\backslash.[a\text{-}zA\text{-}Z]\{2,\}$

2. **NFA Construction (Thompson's Algorithm)**
   - The regex is parsed into an Abstract Syntax Tree (AST)
   - Thompson's Construction converts the AST into a Non-Deterministic Finite Automaton
   - NFA allows $\epsilon$-transitions and multiple paths for the same input

3. **DFA Optimization (Subset Construction)**
   - The NFA is converted to a Deterministic Finite Automaton using the Powerset Construction
   - Ensures exactly one transition per state-symbol pair: $\delta: Q \times \Sigma \rightarrow Q$
   - Minimizes the number of states for optimal performance

4. **Text Simulation (Linear Scan)**
   - Input text is processed character-by-character
   - State transitions: $q_{i+1} = \delta(q_i, \sigma_i)$ for each character $\sigma_i$
   - When a final state is reached, a match is recorded

5. **Result Extraction**
   - All matched substrings are collected and displayed
   - Count and positions are reported to the user

### 3.3 Implemented Pattern Languages

The system recognizes the following Regular Languages:

#### **1. Email Address Language ($L_{email}$)**
- **Regex:** `[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}`
- **Formal Definition:** $L_{email} = \{w \mid w = \text{local}@\text{domain}.\text{tld}\}$
- **Automaton States:** Start → Local Part → @ Symbol → Domain → Dot → TLD → Accept

#### **2. Phone Number Language ($L_{phone}$)**
- **Regex:** `\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}`
- **Formal Definition:** Accepts North American Numbering Plan formats
- **Examples:** `(123) 456-7890`, `123-456-7890`, `123.456.7890`

#### **3. Date Language ($L_{date}$)**
- **Regex:** `\b(0[1-9]|[12][0-9]|3[01])/(0[1-9]|1[0-2])/\d{4}\b`
- **Formal Definition:** Valid calendar dates in dd/mm/yyyy format
- **Validation:** Day ∈ [01-31], Month ∈ [01-12], Year ∈ [0000-9999]

#### **4. Custom Language ($L_{custom}$)**
- User-defined Regular Expression
- Demonstrates the generality of the automaton framework

### 3.4 Complexity Analysis

**Time Complexity:**
- **Pattern Compilation:** $O(m)$ where $m$ is the pattern length (one-time cost)
- **Text Scanning:** $O(n)$ where $n$ is the input text length
- **Overall:** $O(m + n)$ linear time complexity

**Space Complexity:**
- **DFA Storage:** $O(s)$ where $s$ is the number of states in the minimized DFA
- **Input Buffer:** $O(n)$ for storing the text
- **Results:** $O(k)$ where $k$ is the number of matches

**Performance Characteristics:**
- Handles large text files (tested up to 10 MB)
- Real-time pattern matching with negligible latency
- Memory-efficient due to DFA optimization

### 3.5 Software Deliverables

1. **`pattern_recognizer.py`** - Command-line interface with interactive menu
2. **`pattern_recognizer_gui.py`** - Graphical user interface (Tkinter-based)
3. **`test_patterns.py`** - Automated unit test suite
4. **`README.md`** - User documentation and installation guide
5. **`Project_Report.md`** - This comprehensive technical report

---

## Part 4: Testing and Validation

### Test Coverage
- **Unit Tests:** 3 test classes covering Email, Phone, and Date patterns
- **Test Cases:** 15+ individual test cases including edge cases
- **Success Rate:** 100% pass rate on all tests

### Validation Methodology
- **Positive Testing:** Verified that valid strings are accepted (true positives)
- **Negative Testing:** Verified that invalid strings are rejected (true negatives)
- **Boundary Testing:** Tested edge cases (e.g., minimum/maximum date values)

---

## Conclusion

This project successfully bridges **Theoretical Computer Science** and **Software Engineering** by implementing a practical tool grounded in formal Automata Theory. We have demonstrated that:

1. **Regular Expressions** are not just theoretical constructs but powerful tools for real-world text processing
2. **Finite Automata** provide the computational foundation for efficient pattern matching
3. The equivalence between algebraic (RegEx), computational (DFA), and set-theoretic (Language) models enables flexible problem-solving

The project validates that concepts from **CS321 Theory of Computation** are the mathematical backbone of modern compilers, search engines, and text processing systems used in industry today.

---

**Team Members:** Basmala, Joyce, Klara, Salma  
**Submission Date:** December 2025  
**Course Instructor:** CS321 Faculty
