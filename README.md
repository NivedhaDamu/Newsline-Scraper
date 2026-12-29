# 📰 BBC News Headlines Scraper

A simple Python web scraping project that automatically extracts the top 5 unique news headlines from the BBC News website using Requests and BeautifulSoup.

## 📌 Project Overview

This project demonstrates how Python can be used to automate the collection of news headlines from a website.

Instead of manually browsing the BBC News homepage, the scraper sends an HTTP request, retrieves the webpage HTML, identifies headline elements, and extracts the first five unique headlines.

## 🎯 Project Objectives

- Understand the fundamentals of web scraping.
- Fetch webpage content using Python Requests.
- Parse HTML using BeautifulSoup.
- Identify specific HTML elements and attributes.
- Extract and clean headline text.
- Remove duplicate headlines.
- Implement error handling and HTTP status validation.

## 🛠️ Technologies Used

- **Python** – Programming language.
- **Requests** – To send HTTP GET requests and retrieve webpage content.
- **BeautifulSoup4** – To parse HTML and extract news headlines.
- **Sys** – To handle program termination during errors.

## 📂 Project Structure

```text
Newsline-Scraper/
│
├── headlines.py
├── requirements.txt
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Newsline-Scraper.git
```

### 2. Navigate to the Project Folder

```bash
cd Newsline-Scraper
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python headlines.py
```

## 🔍 How It Works

The scraper follows these steps:

1. Connects to the BBC News website using an HTTP GET request.
2. Sends browser-like User-Agent headers.
3. Checks the HTTP response status code.
4. Parses the returned HTML using BeautifulSoup.
5. Finds headline elements using the `h2` tag and `data-testid="card-headline"` attribute.
6. Extracts headline text and removes unnecessary whitespace.
7. Uses a Python set to avoid duplicate headlines.
8. Collects up to five unique headlines.
9. Displays the results in the terminal.

## 💻 Sample Output

```text
1. BBC News Headline 1
2. BBC News Headline 2
3. BBC News Headline 3
4. BBC News Headline 4
5. BBC News Headline 5
```

*Note: Actual output depends on the live BBC News webpage.*

## 📚 Key Python Concepts Covered

- Python functions and type hints.
- HTTP GET requests.
- HTML parsing.
- Lists and sets.
- Loops and conditional statements.
- Exception handling.
- String manipulation.
- Enumerate and break statements.
- Python main execution guard.

## 🛡️ Error Handling

The project includes:

- Request exception handling.
- HTTP status code validation.
- Empty headline validation.
- Duplicate headline prevention.
- Handling cases where fewer than five headlines are available.

## ⚠️ Limitations

- The scraper depends on the BBC website's current HTML structure.
- Changes to HTML tags or attributes may require code updates.
- JavaScript-rendered content may not be available in the initial HTML response.
- Website access restrictions or network failures may prevent successful scraping.
- The scraper collects headlines only; it does not extract complete news articles.

## 🚀 Future Enhancements

- Extract news article URLs.
- Collect publication dates.
- Save headlines into CSV or Excel.
- Schedule automatic daily scraping.
- Store collected headlines in a database.
- Build a Streamlit dashboard to display news headlines.

## 👩‍💻 Learning Outcome

Through this project, I learned how to use Python for basic web scraping, interact with websites through HTTP requests, parse HTML content, extract specific elements, and handle common scraping errors.

---

**Project:** BBC News Headlines Scraper  
**Category:** Python | Web Scraping | Automation
