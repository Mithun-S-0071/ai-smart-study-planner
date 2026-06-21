from app.firebase.firebase_config import db

daa_data = {
    "subjectName": "Design and Analysis of Algorithms",

    "units": [
        {
            "unitName": "UNIT I - Fundamentals of Algorithms",
            "topics": [
                "Analysis of Algorithms",
                "Pseudo Code",
                "Performance Analysis",
                "Space Complexity",
                "Time Complexity",
                "Asymptotic Notation",
                "Big O Notation",
                "Omega Notation",
                "Theta Notation",
                "Divide and Conquer",
                "Binary Search",
                "Quick Sort",
                "Merge Sort"
            ]
        },

        {
            "unitName": "UNIT II - Brute Force and Divide and Conquer",
            "topics": [
                "Brute Force Technique",
                "String Matching",
                "Closest Pair Problem",
                "Convex Hull Problem",
                "Exhaustive Search",
                "Travelling Salesman Problem",
                "Knapsack Problem",
                "Assignment Problem",
                "Multiplication of Large Integers"
            ]
        },

        {
            "unitName": "UNIT III - Iterative Improvement",
            "topics": [
                "Simplex Method",
                "Maximum Flow Problem",
                "Maximum Matching in Bipartite Graphs",
                "Stable Marriage Problem",
                "Articulation Points",
                "Graph Coloring Problem"
            ]
        },

        {
            "unitName": "UNIT IV - Dynamic Programming and Greedy Technique",
            "topics": [
                "Dynamic Programming",
                "Optimal Binary Search Trees",
                "Matrix Chain Multiplication",
                "Multistage Graph",
                "Greedy Algorithms",
                "Activity Selection Problem",
                "Minimum Spanning Tree",
                "Kruskal Algorithm",
                "Prim Algorithm"
            ]
        },

        {
            "unitName": "UNIT V - NP Hard and NP Complete Problems",
            "topics": [
                "Non Deterministic Algorithms",
                "NP Hard Problems",
                "NP Complete Problems",
                "Backtracking",
                "N Queens Problem",
                "Hamiltonian Circuit Problem",
                "Subset Sum Problem",
                "Maximum Bipartite Matching"
            ]
        }
    ],

    "practicals": [
        "Divide and Conquer",
        "Topological Sorting using Decrease and Conquer",
        "Quick Sort",
        "Radix Sort",
        "Merge Sort",
        "Bucket Sort",
        "Heap Sort",
        "Coin Change Problem",
        "Warshall Algorithm",
        "B Trees",
        "Floyd Algorithm",
        "Huffman Coding and Decoding",
        "Simplex Method",
        "N Queen Problem",
        "Assignment Problem",
        "Travelling Salesman Problem"
    ],

    "textBooks": [
        "Introduction to Algorithms - Cormen",
        "Fundamentals of Computer Algorithms - Horowitz"
    ],

    "referenceBooks": [
        "Introduction to Design and Analysis of Algorithms - Levitin",
        "Design and Analysis of Algorithms - Aho Ullman Hopcroft",
        "Design and Analysis of Algorithms - S Sridhar"
    ]
}

# Create/update Firestore document
db.collection("subjects").document("daa").set(daa_data)

print("DAA added successfully!")