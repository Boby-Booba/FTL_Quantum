## 🚀 Introduction

Ce projet est une **initiation à la programmation quantique**.  
Il te guidera pas à pas dans la création de circuits quantiques et d’algorithmes simples, pour ensuite les exécuter sur des **simulateurs** mais aussi sur de **vrais ordinateurs quantiques**.

---

## 🎯 Objectifs

Le but final du projet est de programmer un **algorithme de recherche quantique** (type **Grover’s Algorithm**) et de comprendre pourquoi il est **plus efficace** qu’un algorithme classique.  


## 🧩 Exercices

### 🔹 Exercice 00 : Superposition  
Créer un circuit avec un seul qubit et obtenir l’état :  
\[
\frac{1}{\sqrt{2}} (|0⟩ + |1⟩)
\]  
Puis afficher l’histogramme des résultats après 500 mesures.

---

### 🔹 Exercice 01 : Entanglement  
Créer un circuit avec deux qubits intriqués dans l’état :  
\[
\frac{1}{\sqrt{2}} (|00⟩ + |11⟩)
\]  
Exécuter et représenter les résultats.

---

### 🔹 Exercice 02 : Quantum Noise  
Exécuter ton circuit sur un **ordinateur quantique réel** et comparer les résultats avec ceux obtenus sur le simulateur.  

---

### 🔹 Exercice 03 : Algorithme de Deutsch-Jozsa  
Implémenter l’algorithme avec 4 qubits pour déterminer si une oracle est **Constante** ou **Équilibrée**.

---

### 🔹 Exercice 04 : Algorithme de recherche (Grover)  
Programmer un algorithme de recherche quantique :  
- Initialisation des états  
- Oracle  
- Diffuseur  

Comparer la complexité avec un algorithme classique :  
- **Classique** : O(N)  
- **Quantique** : O(√N)
