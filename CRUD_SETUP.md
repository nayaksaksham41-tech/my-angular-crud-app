# CRUD Application - Setup Guide

## Project Structure

```
my-angular-ui/
├── src/
│   └── app/
│       ├── components/
│       │   └── item-list/
│       │       ├── item-list.component.ts
│       │       ├── item-list.component.html
│       │       └── item-list.component.css
│       ├── services/
│       │   └── item.service.ts
│       ├── app.ts
│       └── app.html
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   └── .env
├── angular.json
├── package.json
└── README.md
```

## Setup Instructions

### 1. Frontend Setup (Angular)

The Angular frontend is already set up. To run it:

```bash
npm install
npm start
```

This will start the Angular dev server on `http://localhost:4200`

### 2. Backend Setup (Python)

Navigate to the backend directory and set up Python:

```bash
cd backend
python -m venv venv
```

**On Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**On Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the Flask server:
```bash
python app.py
```

The backend API will be available at `http://localhost:5000`

## API Endpoints

- `GET /api/items` - Get all items
- `GET /api/items/<id>` - Get a specific item
- `POST /api/items` - Create a new item
- `PUT /api/items/<id>` - Update an item
- `DELETE /api/items/<id>` - Delete an item
- `GET /api/health` - Health check

## Features

- **Create**: Add new items with name and description
- **Read**: View all items in a grid layout
- **Update**: Edit existing items
- **Delete**: Remove items with confirmation

## Data Structure

Each item has:
- `id`: Unique identifier
- `name`: Item name (required)
- `description`: Item description
- `created_at`: Creation timestamp
- `updated_at`: Last update timestamp

## Running Both Servers

You'll need two terminal windows:

**Terminal 1 - Angular Frontend:**
```bash
npm start
```

**Terminal 2 - Python Backend:**
```bash
cd backend
# Activate venv
python app.py
```

Then navigate to `http://localhost:4200` in your browser.

## Next Steps

To enhance this CRUD app, consider:
1. Adding a real database (SQLite, PostgreSQL, MongoDB)
2. Adding user authentication
3. Adding input validation and error handling
4. Adding unit tests
5. Deploying to production
