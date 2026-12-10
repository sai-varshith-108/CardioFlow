# CardioFlow ❤️
### An AI-Based Cardiovascular Health Prediction Project

CardioFlow is an educational machine learning application developed as part of my Class XII Artificial Intelligence project.

The project explores the use of machine learning and health-related datasets to build a prototype that analyses user-provided information and generates a cardiovascular health prediction.

Built using Python, CardioFlow combines data processing, machine learning, data visualisation and automated PDF report generation into a single application.

---

## 📌 Project Background

CardioFlow was developed as part of the CBSE Class XII Artificial Intelligence curriculum.

The project involved more than just building a machine learning model. It required identifying a problem, understanding potential users, collecting and analysing data, developing a prototype, gathering feedback and documenting the entire development process.

I worked as the **Team Leader, Prototype Builder/Coder and Designer**, contributing to both the technical development and overall project coordination.

An important part of this project was maintaining a comprehensive project logbook throughout its three-month development period. It contains detailed tabular records of planned and actual task durations, dates, timings, assigned responsibilities and individual contributions. It documents the project's progress from initial planning to prototype development and final evaluation, providing a record of how the team organised, executed and tracked its work.

## ✨ Features

- **Machine Learning Prediction:** Uses a Linear Regression model trained on a cardiovascular health-related dataset.
- **User Input Interface:** Collects relevant information through an interactive command-line interface.
- **Automated PDF Reports:** Generates downloadable health prediction reports.
- **Project Reports:** Stores generated reports for future reference.
- **Model Evaluation:** Includes train-test splitting, cross-validation and RMSE-based evaluation.
- **Data Visualisation:** Displays model-related information through graphs.
- **Interactive Experience:** Includes a typewriter-style text presentation.
- **Dependency Handling:** Attempts to install missing Python libraries automatically.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| NumPy | Numerical operations |
| Pandas | Dataset handling |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualisation |
| ReportLab | PDF report generation |
| OpenPyXL | Excel file support |
| PyFiglet | ASCII-styled title display |

## 📂 Project Structure

```text
CardioFlow/
│
├── cardioflow.py
│
├── Datasets/
│   └── cfdt.xlsx
│
├── Reports/
│   └── .gitkeep
│
├── CardioFlow_Logbook.pdf
│
└── README.md
```

## ▶️ Running the Project

### Prerequisites
- Python installed on your computer.
- The original project dataset.

### Setup

1. Clone or download this repository.
2. Ensure the dataset is located at `Datasets/cfdt.xlsx`.
3. Run the Python application:

```bash
python cardioflow.py
```

The application attempts to install missing dependencies when launched.

## 📊 Model Information

The original implementation uses Linear Regression with a train-test split and cross-validation to explore the model's performance.

It also includes visual representations and evaluation metrics such as RMSE.

**Note:** This is an educational prototype developed as part of a student project. Its predictions have not been established as clinically validated medical assessments and should not be used for diagnosis or medical decision-making.

## 👥 My Role

**Team Leader | Prototype Builder/Coder | Designer**

My responsibilities included:
- Coordinating team activities and ensuring task completion.
- Acting as a communication point between team members, teachers and users.
- Developing the Python prototype and implementing the machine learning model.
- Designing the user interaction experience.
- Integrating features such as automated PDF reports, model evaluation and dependency handling.

## 📖 Documentation

The original project logbook is included in this repository. It documents the project's development journey, including planning, team discussions, user research, data collection, feedback and project evaluation.

## 🌱 A Beginning

CardioFlow represents one of my early experiences turning an idea into a working software application.

Developed while I was still learning Python, this project taught me about machine learning, programming, teamwork, problem-solving and the process of transforming ideas into prototypes.

It may be an early project, but it marks an important beginning in my journey of building things with technology.

---

*Built with curiosity, experimentation and a willingness to learn.*
