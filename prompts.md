# Example Model-Generated Prompts 

The following are sample reflective prompts a model (e.g., CodeT5) could generate when analyzing the `matrix_multiply` function from `example.py`. These prompts encourage students to think critically about correctness, efficiency, and design choices, without directly giving away solutions.  

---

###  Conceptual Understanding
1. *“Why does your implementation assume that both matrices are square? How would you handle a 2×3 × 3×2 multiplication?”*  
2. *“What happens if the dimensions of `A` and `B` are not compatible for multiplication? How could you detect and handle this case?”*  
3. *“How does the nested loop structure relate to the definition of matrix multiplication in linear algebra?”*  

###  Algorithmic Reasoning
4. *“Your algorithm uses three nested loops. What is the time complexity of this approach?”*  
5. *“For very large matrices, would your implementation scale efficiently? Why or why not?”*  
6. *“Could you redesign the algorithm to reduce computational complexity or memory usage?”*  

###  Use of Libraries and Tools
7. *“NumPy already provides `np.dot` or the `@` operator for matrix multiplication. Why might it be beneficial to use these instead of writing manual loops?”*  
8. *“What advantages does vectorization in NumPy provide compared to explicit loops in Python?”*  
9. *“In what situations would you still prefer to write a custom matrix multiplication instead of using built-in functions?”*  

###  Reflection and Deeper Learning
10. *“Suppose you wanted to extend this function to work with sparse matrices. How would your implementation need to change?”*  
11. *“What are the trade-offs between writing custom algorithms for learning purposes versus relying on optimized library functions in production?”*  
12. *“How might numerical precision issues arise in floating-point matrix multiplication, and how could you address them?”*  
