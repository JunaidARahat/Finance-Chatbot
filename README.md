# Finance-Chatbot


## Installation

To set up the Finance Chatbot locally, follow these steps:

1. Clone the repository to your local machine:
```
   git clone https://github.com/your-username/finance-chatbot.git
```

2. Create a Conda Environment
```
   conda create -n finance python=3.10 -y
   activate the conda environment
   conda activate finance
```

3. Install the required Python packages using pip:
```
pip install -r requirements.txt
```

4. Set up environment variables:
- Create a .env file in the project directory.
- Define the necessary environment variables such as database connection strings, API keys, etc.
  
5. Run the Flask application:
```
python app.py
```

## API Endpoints

The Finance Chatbot provides the following API endpoints:

### 1. `/`

- **Method**: GET
- **Description**: Displays the chat interface.
- **Usage**: Open your web browser and navigate to `http://localhost:5000/`.

### 2. `/get`

- **Method**: GET, POST
- **Description**: Sends a message to the chatbot and returns the response.
- **Parameters**:
  - `msg` (string): The message to send to the chatbot.
- **Usage Example**:

```bash
curl -X POST -d "msg=What are the latest financial news?" http://localhost:5000/get
```
