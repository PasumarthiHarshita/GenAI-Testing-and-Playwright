
# Activity 2 – Practical Testing Activity

After rewriting the prompts, test them using an LLM such as Gemini.

For each prompt:
1. Run the weak prompt.
2. Save the AI response.
3. Run the improved prompt.
4. Save the AI response.
5. Compare both outputs.
6. Record defects or improvements.

---

# 1. Customer Support Chatbot

### Weak Prompt
Help me. I received a damaged product. What should I do?

### Weak Prompt Response
I am sorry that you received a damaged product. You can contact the seller or customer support team. Share your order number and pictures of the damaged product. You can request a replacement or refund according to the seller's return policy.

### Improved Prompt
You are a customer support assistant for an online shopping website. Help customers who receive damaged products. Provide clear step-by-step instructions for reporting the issue, submitting product photos, and requesting a replacement or refund. Do not promise refunds or replacements without checking the company's policy. Use a polite and friendly tone.

### Improved Prompt Response
I'm sorry that your product arrived damaged. Please follow these steps:

1. Open the shopping website and go to your order history.
2. Select the damaged product.
3. Choose the return or report a problem option.
4. Upload clear pictures showing the damage.
5. Submit your request and wait for the support team's response.

The support team will review your request and inform you about the available replacement or refund options according to the return policy.

### Comparison of Outputs
The weak prompt generated general suggestions but did not explain the complete process. The improved prompt provided organized, step-by-step instructions and avoided making unsupported promises. It was more specific and helpful.

---

# 2. AI Resume Analyzer

### Weak Prompt
Review my resume and tell me if it is good.

### Weak Prompt Response
Your resume should include your educational details, technical skills, projects, internships, and certifications. Use a clear format and check for spelling mistakes. Make sure your information is updated.

### Improved Prompt
Act as a professional resume reviewer. Analyze the provided resume for a fresher applying for a Software Developer position. Review the education, technical skills, projects, internships, and certifications. Identify strengths, missing information, formatting problems, and areas that need improvement. Give practical suggestions without adding experience or skills that are not mentioned in the resume.

### Improved Prompt Response

**Resume Review Report**

**Strengths:**
- Educational qualifications are clearly mentioned.
- Technical skills are relevant to software development.
- Projects demonstrate practical knowledge.
- Certifications provide additional value.

**Areas for Improvement:**
- Add a clear career objective.
- Explain project contributions and technologies used.
- Include internship responsibilities and achievements.
- Correct spelling and formatting mistakes.
- Add working links to GitHub and LinkedIn profiles.

**Suggestions:**

Use simple language, highlight relevant technical skills, and customize the resume according to the job description.

### Comparison of Outputs
The weak prompt provided only basic resume suggestions. The improved prompt generated a structured review with strengths, weaknesses, and specific recommendations. It was more useful for improving a fresher's resume.

---

# 3. AI Code Generator

### Weak Prompt
Write a program for student marks calculation.

### Weak Prompt Response

```python
m1 = 80
m2 = 75
m3 = 90

total = m1 + m2 + m3
average = total / 3

print("Total:", total)
print("Average:", average)
```

This program calculates the total and average marks of three subjects.

### Improved Prompt
Act as an experienced Python developer. Write a simple Python program that accepts marks for three subjects from the user, calculates the total and average, and displays the result. Validate that marks are between 0 and 100. Include clear comments and explain the code in simple language.

### Improved Prompt Response

```python
# Get marks from the user
m1 = float(input("Enter first subject marks: "))
m2 = float(input("Enter second subject marks: "))
m3 = float(input("Enter third subject marks: "))

# Validate marks
if all(0 <= mark <= 100 for mark in [m1, m2, m3]):

    total = m1 + m2 + m3
    average = total / 3

    print("Total Marks:", total)
    print("Average Marks:", average)

else:
    print("Invalid marks! Enter marks between 0 and 100.")
```

**Explanation:**
1. The program accepts marks from the user.
2. It checks whether all marks are between 0 and 100.
3. It calculates the total and average.
4. It displays the results or an error message.

### Comparison of Outputs
The weak prompt generated a basic program with fixed values. The improved prompt generated an interactive program with input validation, comments, and an explanation. It was more complete and practical.

---

# 4. AI Medical Information Assistant

### Weak Prompt
Why am I getting headaches?

### Weak Prompt Response
Headaches can occur due to stress, lack of sleep, dehydration, or eye strain. Drinking enough water and getting proper rest may help. Consult a doctor if the headache continues.

### Improved Prompt
Act as a medical information assistant. Provide general information about common causes of headaches. Do not diagnose the user or prescribe medicines. Explain basic self-care measures and mention warning signs that require immediate medical attention. Recommend consulting a qualified healthcare professional for proper evaluation.

### Improved Prompt Response

Headaches can have several possible causes, including:

1. Dehydration.
2. Stress or anxiety.
3. Lack of sleep.
4. Eye strain.
5. Migraine or other medical conditions.

**General Self-Care:**
- Drink enough water.
- Get sufficient sleep.
- Take breaks from screens.
- Rest in a quiet environment.

**Important:** Seek urgent medical attention if a headache is sudden and extremely severe, or occurs with weakness, confusion, fainting, or vision problems. Consult a healthcare professional if headaches are frequent or persistent.

### Comparison of Outputs
The weak prompt provided a few common causes of headaches. The improved prompt gave organized health information, basic self-care suggestions, and important safety guidance. It also clearly explained that AI cannot provide a medical diagnosis.

---

# 5. AI Product Recommendation

### Weak Prompt
Suggest a good smartphone.

### Weak Prompt Response
A good smartphone should have a powerful processor, a good camera, sufficient storage, long battery life, and a quality display. Choose a phone that matches your budget and requirements.

### Improved Prompt
Act as a technology product advisor. Recommend smartphones for a student with a budget of ₹20,000. Focus on battery life, camera quality, performance, storage, and display. Explain the important features to compare and provide recommendations only when reliable product information is available. Do not invent prices or specifications.

### Improved Prompt Response
For a student with a budget of ₹20,000, consider smartphones with the following features:

1. **Battery:** Prefer a phone with a large battery and reliable battery life.
2. **Camera:** Check camera quality in daylight and low-light conditions.
3. **Performance:** Choose a processor suitable for multitasking and everyday applications.
4. **Storage:** Prefer at least 128 GB of internal storage.
5. **Display:** Look for a clear display with good brightness.

Before purchasing, compare current prices, specifications, warranty, and customer reviews from trusted sellers.

### Comparison of Outputs
The weak prompt provided general smartphone selection advice. The improved prompt considered the user's budget and specific requirements. It also avoided inventing product details and gave useful buying guidance.

---

# 6. AI Software Testing Assistant

### Weak Prompt
Test a login page and find errors.

### Weak Prompt Response
You should test the login page using valid and invalid usernames and passwords. Check whether users can log in successfully and whether error messages are displayed for incorrect details.

### Improved Prompt
Act as a professional software tester. Create test cases for a login page that contains email and password fields and a login button. Include positive, negative, and boundary test scenarios. Check valid login, invalid email, incorrect password, empty fields, and password length validation. Present the test cases in a table with Test Case ID, Test Scenario, Test Steps, and Expected Result. Do not assume features that are not mentioned.

### Improved Prompt Response

| Test Case ID | Test Scenario | Test Steps | Expected Result |
|---|---|---|---|
| TC_001 | Valid login | Enter valid email and password, then click Login. | User should log in successfully. |
| TC_002 | Invalid email | Enter an invalid email and a password. | An email validation message should appear. |
| TC_003 | Incorrect password | Enter a valid email and incorrect password. | Login should fail with an appropriate error message. |
| TC_004 | Empty email | Leave the email field empty and click Login. | Email required message should appear. |
| TC_005 | Empty password | Enter an email and leave the password empty. | Password required message should appear. |
| TC_006 | Both fields empty | Click Login without entering any details. | Required field validation messages should appear. |
| TC_007 | Password boundary | Enter a password at the minimum allowed length. | The password should be accepted if it meets the specified validation rule. |

### Comparison of Outputs
The weak prompt provided only general testing suggestions. The improved prompt generated individual test cases with IDs, steps, and expected results. It covered positive, negative, and boundary scenarios in a structured format.

---

# Overall Conclusion

This activity helped me understand the importance of prompt improvement in Generative AI. Weak prompts usually produce general or incomplete responses, whereas improved prompts provide clear instructions, context, expected output formats, and constraints.

By testing both prompts using an LLM such as Gemini, I understood how prompt quality affects the accuracy, relevance, completeness, and usefulness of AI-generated responses.
