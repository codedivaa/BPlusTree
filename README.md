# 🌳 BPlusTree

> **A Python-powered implementation of a B+ Tree database index supporting insertion, searching, range queries, node splitting, linked leaf traversal, and Rich-powered visualization through a modular command-line interface.**

<p align="center">

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge)
![Database](https://img.shields.io/badge/Database-B+%20Tree-success?style=for-the-badge)
![Algorithms](https://img.shields.io/badge/Algorithms-Indexing-orange?style=for-the-badge)
![Rich](https://img.shields.io/badge/UI-Rich-red?style=for-the-badge)
![CLI](https://img.shields.io/badge/Application-CLI-purple?style=for-the-badge)
![License](https://img.shields.io/badge/License-Apache_2.0-green?style=for-the-badge)

</p>

---

# 📖 Overview

BPlusTree is a Python implementation of one of the most widely used indexing data structures in modern database systems. B+ Trees power the indexing mechanisms behind popular database engines such as MySQL (InnoDB), PostgreSQL, SQLite, SQL Server, and Oracle.

This project demonstrates how balanced tree structures organize keys efficiently, maintain sorted data, support fast insertions and lookups, and enable high-performance range queries through linked leaf nodes.

The application combines a modular architecture with a Rich-powered command-line interface, making it suitable for learning database indexing concepts and visualizing B+ Tree operations.

---

# ✨ Features

## 🌳 B+ Tree Operations

Supports:

* Key insertion
* Key search
* Range search
* In-order traversal
* Node splitting
* Automatic tree balancing

---

## 🍃 Linked Leaf Nodes

Implements the characteristic feature of B+ Trees:

* Linked leaf nodes
* Sequential traversal
* Efficient range queries

---

## 📊 Tree Analytics

Displays:

* Tree order
* Tree height
* Total nodes
* Internal nodes
* Leaf nodes
* Total stored keys

---

## 🧠 Validation

Automatically verifies:

* Sorted traversal
* Tree integrity
* Structural consistency

---

## 🎨 Rich Terminal Dashboard

Interactive interface featuring:

* Welcome screen
* Tree visualization
* Search results
* Range search results
* Traversal output
* Statistics dashboard
* Success & error dialogs

---

## 📄 Report Generation

Exports reports in:

* JSON
* Markdown
* Plain Text

---

# 🏗 Software Architecture

```text
                   BPlusTree
                       │
         ┌─────────────┴─────────────┐
         │                           │
     Rich Interface             Tree Engine
                                     │
                                     ▼
                               Insert/Search
                                     │
                                     ▼
                              Node Splitting
                                     │
                                     ▼
                             Linked Leaf Nodes
                                     │
                                     ▼
                              Statistics Engine
                                     │
                                     ▼
                              Report Generator
                       ┌─────────┼─────────┐
                       ▼         ▼         ▼
                      TXT       MD       JSON
```

---

# 📂 Project Structure

```text
BPlusTree/
│
├── main.py
├── models.py
├── tree.py
├── algorithms.py
├── visualizer.py
├── ui.py
├── report.py
│
├── bplustree_report.txt
├── bplustree_report.md
├── bplustree_report.json
│
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Installation

Clone the repository.

```bash
git clone https://github.com/your-username/BPlusTree.git
```

Navigate into the project.

```bash
cd BPlusTree
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate it.

### macOS/Linux

```bash
source .venv/bin/activate
```

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

# ▶️ Running

```bash
python main.py
```

---

# 🧠 Workflow

```text
Input Keys
     │
     ▼
Insertion
     │
     ▼
Node Splitting
     │
     ▼
Balanced B+ Tree
     │
     ▼
Search / Range Search
     │
     ▼
Statistics
     │
     ▼
Report Generation
```

---

# 📂 Core Modules

| Module            | Responsibility                               |
| ----------------- | -------------------------------------------- |
| **main.py**       | Application controller                       |
| **models.py**     | Node and statistics models                   |
| **tree.py**       | Core B+ Tree implementation                  |
| **algorithms.py** | Bulk operations, validation and benchmarking |
| **visualizer.py** | Tree visualization                           |
| **ui.py**         | Rich terminal interface                      |
| **report.py**     | Report generation                            |

---

# 🌳 Example Tree

After inserting:

```text
10 20 30 40 50 60 70 80
```

The tree becomes:

```text
🌳 B+ Tree

            [30 | 50]

       /        |        \

 [10 20]   [30 40]   [50 60 70 80]
```

Leaf chain:

```text
[10 20]
      ➜
[30 40]
      ➜
[50 60 70 80]
```

---

# 📊 Example Output

```text
Search Key : 40

✅ Key Found

Range Search

30 40 50 60

Traversal

10 ➜ 20 ➜ 30 ➜ 40 ➜ 50 ➜ 60 ➜ 70 ➜ 80

Statistics

Height           2
Leaf Nodes       3
Internal Nodes   1
Keys             8
```

---

# 🛠 Technologies

| Category       | Technology                  |
| -------------- | --------------------------- |
| Language       | Python 3.10+                |
| Data Structure | B+ Tree                     |
| Interface      | Rich                        |
| Reports        | JSON, Markdown, TXT         |
| Architecture   | Object-Oriented Programming |

---

# 🎓 Learning Outcomes

This project demonstrates:

* Database Indexing
* B+ Trees
* Balanced Trees
* Range Queries
* Tree Traversal
* Linked Leaf Nodes
* Node Splitting
* Object-Oriented Programming
* Rich CLI Applications
* Modular Software Architecture

---

# 🚀 Future Enhancements

Possible improvements include:

* Full B+ Tree deletion with merge and redistribution
* Duplicate key support
* Key-value storage
* CSV bulk import
* Graphviz visualization
* Interactive insert/delete menu
* Performance comparison with Binary Search Trees
* HTML/PDF reports

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

# 📜 License

Licensed under the **Apache License 2.0**.

See the `LICENSE` file for details.

---

# ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

Bug reports, feature requests, and contributions are always appreciated.

---

# 👨‍💻 Author

Developed with ❤️ using **Python** to explore database indexing, balanced tree data structures, and modern software architecture.

---

<div align="center">

# 🌳 BPlusTree

### **Efficient Indexing. Faster Searches. Smarter Databases.**

⭐ **If you enjoyed this project, don't forget to star the repository!** ⭐

</div>
