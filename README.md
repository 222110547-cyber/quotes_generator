# Daily Wisdom - Quote of the Day Generator

## Running Locally

1. Clone the repository:
   ```
   git clone <repository-url>
   cd daily-wisdom
   ```

2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   uvicorn main:app --host 0.0.0.0 --port 8000
   ```

4. Access the application at `http://localhost:8000`

## Deployment on Render

1. Create a new web service on Render.com and select the option for a Python service.
2. Connect your GitHub repository.
3. Set the start command to:
   ```
   uvicorn main:app --host 0.0.0.0 --port $PORT
   ```
4. Click "Deploy" and wait for the build to complete.

5. Test the deployed application by visiting the URL provided by Render.