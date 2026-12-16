# CoT + Few-Shot Prompting Chatbot 🤖

An intelligent conversational chatbot built using Python and the Groq API, demonstrating two important Prompt Engineering techniques: **Chain-of-Thought (CoT) Prompting** and **Few-Shot Prompting**.

The chatbot uses structured problem-solving instructions and example-based prompting to generate clear, consistent, and context-aware responses.

## 🚀 Features

- **Chain-of-Thought (CoT) Prompting:** Encourages systematic problem-solving and provides concise explanations with relevant steps.
- **Few-Shot Prompting:** Uses predefined examples to guide the LLM toward a consistent response format.
- **Conversation Memory:** Maintains conversation history to support contextual interactions.
- **Context Reset:** Allows users to restart conversations using the `reset` command.
- **Groq API Integration:** Uses Groq's LLM inference API for response generation.
- **Interactive CLI:** Provides a simple command-line chatbot interface.

## 🧠 Prompt Engineering Techniques

### 1. Chain-of-Thought (CoT) Prompting

CoT prompting encourages the model to approach complex questions systematically before producing an answer.

The chatbot is instructed to:
- Understand the problem.
- Analyze the relevant information.
- Perform calculations or logical checks.
- Generate a concise explanation.
- Provide a final answer.

*Note: The chatbot provides concise explanations rather than exposing private internal reasoning.*

### 2. Few-Shot Prompting

Few-shot prompting provides the model with sample input-output pairs to demonstrate the expected response format.

Examples included in the project:

| Input | Expected Response |
|---|---|
| What is 15 + 25? | Final Answer: 40 |
| What is 10% of 500? | Final Answer: 50 |
| What is 12 × 8? | Final Answer: 96 |

These examples guide the model's response style and formatting.

## 🏗️ Project Architecture

```text
             User Input
                 |
                 v
          Prompt Engineering
                 |
        +--------+--------+
        |                 |
        v                 v
   CoT Instructions   Few-Shot Examples
        |                 |
        +--------+--------+
                 |
                 v
             Groq API
                 |
                 v
          LLM Processing
                 |
                 v
        Response Generation
                 |
                 v
          Chatbot Output
```

## 📁 Project Structure

```text
cot-fewshot-chatbot/
│
├── chatbot.py
├── .env
├── requirements.txt
└── README.md
```

## 🛠️ Technologies Used

- **Programming Language:** Python
- **LLM API:** Groq API
- **Model:** OpenAI GPT-OSS 120B (via Groq)
- **Libraries:**
  - `groq`
  - `python-dotenv`
- **Concepts:** Prompt Engineering, CoT Prompting, Few-Shot Prompting, Conversation Context Management.

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-url>
cd cot-fewshot-chatbot
```

### Step 2: Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux/macOS:**
```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Key

Create a `.env` file in the project directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from [Groq Console](https://console.groq.com/).

### Step 5: Run the Chatbot

```bash
python chatbot.py
```

## 💬 Sample Interaction

```text
===================================
   CoT + Few-Shot Prompting Bot
===================================

Ask me anything!
Type 'exit' to quit.
Type 'reset' to restart conversation.

You: What is 15 + 25?

Bot:
Explanation:
Add the two numbers: 15 + 25 = 40.

Final Answer: 40

You: exit

Bot: Goodbye!
```

## 🧪 Testing

Try the following questions to evaluate the chatbot:

1. Calculate 45 × 12.
2. A product costs Rs. 800 and is sold for Rs. 1,000. Calculate the profit percentage.
3. If I have Rs. 2,000, spend 25%, and then spend another Rs. 300, how much remains?
4. Explain the difference between Artificial Intelligence and Machine Learning.
5. Ask a follow-up question to test conversation memory.

## 📚 Key Learnings

Through this project, I explored:

- Fundamentals of Prompt Engineering.
- Difference between Zero-Shot and Few-Shot Prompting.
- Applying Chain-of-Thought-style instructions.
- Designing system prompts and few-shot examples.
- Integrating LLMs using the Groq API.
- Managing multi-turn conversations using message history.
- Controlling model response behaviour using temperature and token limits.

## 🔮 Future Enhancements

- Implement dynamic few-shot example selection.
- Add a Streamlit-based graphical chat interface.
- Introduce response evaluation and accuracy testing.
- Compare Zero-Shot, Few-Shot and CoT-style prompting.
- Add support for domain-specific question answering.

## 👩‍💻 Author

**Akula Dedeepya**

B.Tech – Information Technology

- LinkedIn: [Dedeepya Akula](https://www.linkedin.com/in/dedeepya-akula-10b540255/)

---

⭐ If you find this project interesting, feel free to explore the repository and share your feedback!
