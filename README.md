# Student Competence Analysis – Research Plan

This repository contains my submission for **Python Screening Task 3: Evaluating Open Source Models for Student Competence Analysis**.  

The goal is to evaluate open-source AI models for analyzing student-written Python code and generating reflective prompts that encourage deeper learning without revealing direct solutions.  

---

## Research Plan  

See [`research_plan.md`](research_plan.md) for the full write-up, including:  
- Approach to identifying and evaluating models  
- Criteria for assessing suitability  
- Reasoning and decision-making process  
- Example application with Python code  

---

## Repository Structure  

```
├── README.md          # Setup + reasoning summary  
├── research_plan.md   # Full research plan write-up  
├── example.py         # MSc-level student code example with bugs  
└── prompts.md         # Example model-generated prompts
```

---

## Setup Instructions  

1. **Clone the repository**  
   ```bash
   git clone https://github.com/<your-username>/student-competence-analysis.git
   cd student-competence-analysis
   ```

2. **(Optional) Create a Python environment** if you want to experiment with Hugging Face models:  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   pip install torch transformers numpy
   ```

3. **Load CodeT5 from Hugging Face**:  
   ```python
   from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

   tokenizer = AutoTokenizer.from_pretrained("Salesforce/codet5-base")
   model = AutoModelForSeq2SeqLM.from_pretrained("Salesforce/codet5-base")

   code = """
   import numpy as np

   def matrix_multiply(A, B):
       n = len(A)
       result = np.zeros((n, n))
       for i in range(n):
           for j in range(n):
               for k in range(n):
                   result[i][j] += A[i][k] * B[k][j]
       return result

   A = np.array([[1, 2, 3],
                 [4, 5, 6]])
   B = np.array([[7, 8],
                 [9, 10],
                 [11, 12]])
   print(matrix_multiply(A, B))
   """

   inputs = tokenizer(code, return_tensors="pt")
   outputs = model.generate(**inputs, max_length=128)
   print(tokenizer.decode(outputs[0]))
   ```

---

## Reasoning  

A model is suitable for competence analysis if it can uncover **how a student is reasoning**, not just whether the answer is correct.  

- **Prompt Quality**: Should guide reflection and exploration, not just fix errors.  
- **Trade-offs**:  
  - *Accuracy vs Interpretability*: Larger models (e.g., StarCoder) may be more accurate but harder for educators to fully trust.  
  - *Depth vs Cost*: Smaller models (e.g., CodeT5) are easier to integrate but may require fine-tuning for education-specific tasks.  

I chose **CodeT5** because it is open-source, lightweight, and fine-tuned for code understanding. Its strength is accessibility, but its limitation is that it may need extra fine-tuning to consistently produce pedagogically meaningful prompts.  

---

## References  
- [CodeT5 on Hugging Face](https://huggingface.co/Salesforce/codet5-base)  
- [StarCoder (BigCode Project)](https://huggingface.co/bigcode/starcoder)  
