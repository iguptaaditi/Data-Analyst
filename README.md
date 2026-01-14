
# 📊 Data Analyst Agent  

## 🚀 Overview  
The **Data Analyst Agent** is an AI-powered tool that enables users to:  
✔ Upload multiple file types: `.pdf`, `.docx`, `.txt`, `.csv`, `.xlsx`, images  
✔ Extract and analyze text from documents  
✔ Ask questions and receive intelligent responses using **Google Gemini AI**  
✔ Generate **data visualizations** for `.csv` and `.xlsx` files  

## 🔧 Features  
✅ **Multi-Format Support** – Works with PDFs, Word docs, CSVs, Excel files, images  
✅ **AI-Powered Q&A** – Uses Gemini AI for answering document-related queries  
✅ **Data Visualization** – Automatically creates charts from structured data  
✅ **Simple & Fast** – Built with **Streamlit**, making it lightweight and easy to use  

---

## 🛠 Installation  

### **Prerequisites**  
- **Python 3.8+** must be installed  
- A **Google API Key** for Gemini AI (obtain from [Google AI Studio](https://aistudio.google.com/))  

### **Steps**  
1️⃣ **Clone this repository:**  
   ```bash
   git clone https://github.com/vasusharma-code/Data-Analyst
   cd data-analyst-agent
   ```  
2️⃣ **Install dependencies:**  
   ```bash
   pip install -r requirements.txt
   ```  
3️⃣ **Set up environment variables:**  
   - Create a `.env` file in the project root  
   - Add your **Google API Key**:  
     ```env
     GOOGLE_API_KEY=AIzaSyCskw9Oj7pLk7bgnd8uwhUk7IyfAeAiTKg
     ```  

---

## ▶ Running the Application  
To start the **Streamlit** app, run:  
```bash
python -m streamlit run app.py
```  

---

## 📝 How to Use  
1️⃣ **Upload** one or more documents in the sidebar  
2️⃣ **Process** the files to extract text  
3️⃣ **Ask a Question** related to the document content  
4️⃣ (Optional) **Generate Visualizations** from `.csv` or `.xlsx` data  

---

## 📊 Example Visualizations  
This tool can generate **histograms**, **bar charts**, and more from structured data.  
Example:  

![Example Graph](https://via.placeholder.com/600x300?text=Graph+Example)  

---

## 📌 Dependencies  
- **Streamlit** – UI framework  
- **PyPDF2** – Extracts text from PDFs  
- **LangChain** – Manages AI interactions  
- **FAISS** – Vector database for document search  
- **pandas** – Handles tabular data  
- **pytesseract** – OCR for image text extraction  
- **Matplotlib & Seaborn** – Data visualization  

---

## 🔮 Future Enhancements  
✨ Support more file types (JSON, XML, etc.)  
✨ Improved search & retrieval mechanism  
✨ Deploy as a **web-based AI service**  

---

## 📜 License  
This project is open-source under the **MIT License**.  

```

---
