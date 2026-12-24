# 🍽️ Saffron Courtyard – AI Restaurant Assistant

An intelligent AI-powered restaurant assistant built using **Python, Pydantic AI, Google Gemini, and Streamlit**.

The assistant helps customers interact with Saffron Courtyard through a conversational interface. It can answer restaurant-related questions, process food orders, manage table reservations, and register customer complaints.

## ✨ Features

### 1. Restaurant Information
- Provides restaurant details and opening hours.
- Answers questions about restaurant policies.
- Displays menu items, categories, and prices.
- Uses a restaurant knowledge base for accurate responses.

### 2. Food Order Management
- Helps customers select menu items.
- Calculates order subtotal and delivery charges.
- Calculates the final payable amount.
- Collects customer name, email, and delivery address.
- Requests customer confirmation before saving an order.
- Generates a unique order ID.
- Stores confirmed orders in a CSV file.

### 3. Table Reservation Management
- Collects customer name and email.
- Collects reservation date and time.
- Collects the number of guests.
- Validates reservation details.
- Checks table availability.
- Prevents overlapping reservations.
- Assigns an available table.
- Generates a unique reservation ID.
- Saves reservations in a CSV file.

### 4. Complaint Management
- Accepts customer order IDs.
- Verifies order IDs against saved orders.
- Collects complaint descriptions.
- Generates a unique complaint ID.
- Saves complaints with a Pending Review status.
- Provides the expected manager review period.

### 5. Interactive Chat Interface
- Built with Streamlit.
- Conversational AI experience.
- Maintains chat history during the session.
- Provides real-time AI-generated responses.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11.9 | Programming language |
| Pydantic AI | AI agent framework |
| Google Gemini | Large Language Model |
| Streamlit | Web application interface |
| CSV | Data storage |
| JSON | Restaurant knowledge base |
| python-dotenv | Environment configuration |

## 📁 Project Structure

```text
restaurant_ai_agent/
│
├── knowledge_base/
│   └── restaurant.json
│
├── tools/
│   ├── order_tools.py
│   ├── reservation_tools.py
│   └── complaint_tools.py
│
├── data/
│   ├── orders.csv
│   ├── reservations.csv
│   └── complaints.csv
│
├── app.py
├── agent.py
├── config.py
├── test_agent.py
├── test_gemini.py
├── test_knowledge.py
├── test_reservation.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd restaurant_ai_agent
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

Add your own Google Gemini API key and configure the model name using the variable names provided in `.env.example`.

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 7. Run the Application

```bash
python -m streamlit run app.py
```

The Streamlit application will open in your browser.

## 🧪 Testing

Run the following commands to test individual project components:

**Test Gemini Connection**

```bash
python -u test_gemini.py
```

**Test AI Agent**

```bash
python -u test_agent.py
```

**Test Restaurant Knowledge Base**

```bash
python test_knowledge.py
```

**Test Reservation Functionality**

```bash
python test_reservation.py
```

## 💾 Data Storage

The application uses CSV files to store customer transactions and records.

- `orders.csv` – Confirmed food orders.
- `reservations.csv` – Customer table reservations.
- `complaints.csv` – Registered customer complaints.

These files are stored locally in the `data/` directory.

## 🔐 Security and Validation

- API keys are stored in environment variables.
- Customer information is validated before reservation creation.
- Placeholder names and email addresses are rejected.
- Orders require explicit customer confirmation before saving.
- Complaints require a valid existing order ID.

## 🎯 Project Objective

The objective of this project is to demonstrate how AI agents and external tools can automate common restaurant operations through natural language conversations.

The project combines conversational AI, tool calling, data validation, and CSV-based record management into one application.

## 👩‍💻 Developer

**Project:** Saffron Courtyard – AI Restaurant Assistant

**Language:** Python

**Framework:** Pydantic AI

**AI Model:** Google Gemini

---

*Developed as an AI Agent project.*
