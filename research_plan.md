## Research Plan

My plan would start by looking at open-source models that are designed to work with code, such as CodeT5 or StarCoder, and picking ones that balance performance with practicality. I’d put together a dataset of real student Python submissions covering a range of levels — from beginners to more advanced learners — including both correct code and common mistakes. With each model, I’d test whether it can (a) analyze the student’s code and flag logic or reasoning issues, and (b) generate reflective, open-ended questions that encourage students to think more deeply without simply giving them the answer. To measure how well this works, I’d use a mix of automatic checks (like comparing model-generated prompts with expert-written ones for similarity and variety) and educator reviews to see if the prompts feel useful in a classroom context.

To check if the approach really works, I’d build an evaluation pipeline. First, I’d test the models against a set of expert-annotated examples to measure accuracy in spotting errors and alignment with good pedagogical prompts. Next, I’d ask teachers to rate the quality of the generated prompts on usefulness, clarity, and whether they encourage reasoning rather than spoon-feeding answers. Finally, I’d try small classroom pilots where one group gets model-generated prompts and another doesn’t, to see if there’s a measurable difference in how students reflect or improve their code. Along the way, I’d keep track of weak points, like when a model makes up feedback or gives away too much, and refine the system so the feedback stays supportive and educational.

## Reasoning 

1. What makes a model suitable for high-level competence analysis?
  The right model needs to do more than just catch syntax errors. It should recognize how a student is approaching a problem, spot common misconceptions, and respond with prompts that guide deeper thinking. That means it should be good at representing code and flexible enough to handle the variety of ways students write solutions.

2. How would you test whether a model generates meaningful prompts?
  I’d combine automated checks with human judgment. On one side, compare model prompts with those written by experts to measure similarity and variety. On the other, run blind reviews where teachers score the prompts on whether they’re open-ended, helpful, and aligned with learning goals. Classroom trials would add a practical check: do students who get model prompts actually reflect more and improve their reasoning?

3. What trade-offs might exist between accuracy, interpretability, and cost?
  Bigger models tend to be more accurate and produce richer prompts, but they cost more and are slower to run in real time. Smaller models are cheaper and easier to explain, but they may miss subtle conceptual mistakes. There’s also a balance between speed and usefulness — a model that’s accurate but slow might not fit well in a classroom setting.

4. Why did you choose the model you evaluated, and what are its strengths or limitations?
  I focused on CodeT5 because it’s open-source, designed for code tasks, and light enough to fine-tune or run locally. That makes it more practical for schools or researchers who don’t want to depend on expensive APIs. Its strengths are accessibility, flexibility, and solid baseline performance. Its main drawbacks are that it may still need careful fine-tuning to produce prompts that are educational rather than corrective, and it may not always match the depth of larger language models.