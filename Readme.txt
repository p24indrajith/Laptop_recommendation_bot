

------------------------------------------------------------
1. PREREQUISITES (~10-15 minutes)
------------------------------------------------------------

Before you begin, please ensure you have the following installed:

a. Node.js and NPM:
   - Flowise requires Node.js. Please download and install it from the official website: https://nodejs.org/en

b. Flowise:
   - Open a terminal or command prompt and run the following command to install Flowise:
     npm install -g flowise

c. Python:
   - Ensure Python 3.8+ is installed on your system.

d. Required Python Libraries:
   - Navigate to this project folder in your terminal and run the following command to install the necessary libraries from the included `requirements.txt` file:
     pip install -r requirements.txt

------------------------------------------------------------
2. CONFIGURATION (Getting Your Own API Keys)
------------------------------------------------------------

This project requires two free, secret API keys.

a. Google Gemini API Key:
   - Go to Google AI Studio (aistudio.google.com).
   - Create a new project and generate a free API key. Copy this key.

b. Telegram Bot Token:
   - Open the Telegram app and search for the user "@BotFather".
   - Send the command /newbot and follow the instructions to create a bot.
   - BotFather will provide you with a long API Token. Copy this token.

------------------------------------------------------------
3. EXECUTION STEPS (~5 minutes)
------------------------------------------------------------

To run the project, you will need two separate terminal/command prompt windows.

**Window 1: Start the Flowise Server**

1.  In your first terminal, run the command: `flowise start`
2.  Wait for the message: "Flowise Server is listening at :3000".
3.  Open Flowise in your browser (http://localhost:3000).
4.  In Flowise, go to "Credentials" > "Add New" and save your Google Gemini API key.
5.  Go to "Chatflows" and import the `laptop_recommender_flow.json` file from this project folder.
6.  In the imported flow, click the "CSV File" node and upload the `laptops-cleaned.csv` file.
7.  Click the `ChatGoogleGenerativeAI` and `GoogleGenerativeAI Embeddings` nodes and ensure your Gemini credential is selected.
8.  Save the flow.
9.  Click the </> (API) icon and copy the `chatflowid`.

**Window 2: Start the Telegram Bot Script**

1.  Open the `telegram_bot.py` script in a text editor.
2.  At the top of the file, find the configuration section.
3.  Paste YOUR Telegram Bot Token and the Flowise API URL (including the chatflowid) into the placeholder variables.
4.  Save the file.
5.  In your second terminal, navigate to this project folder and run the script:
    `python telegram_bot.py`
6.  Wait for the message: "✅ Bot is running... Press Ctrl+C to stop."

------------------------------------------------------------
4. TESTING
------------------------------------------------------------

Open your Telegram app, find the bot you created, and start a conversation.

Sample questions:
- "I need a laptop for video editing under 100000"
- "Find laptops with 16GB RAM, compare them, and suggest the best one for gaming."