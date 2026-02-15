# 📸 Calendar Agent

A lightweight AI agent that reads screenshots of events and automatically adds them to your Google Calendar — no manual entry needed.

Take a screenshot of a concert ticket, a class schedule, a meetup invite, or anything with a date and time, and this agent will extract the details using **GPT-4.1 Vision** and create a Google Calendar event for you.

## How It Works

```
Screenshot → GPT-4.1 Vision → Structured Event Data → Google Calendar API
```

1. You pass a screenshot path to the script
2. The image is sent to OpenAI's GPT-4.1 model which extracts the event title, start/end times, and location
3. The extracted data is used to create an event on your Google Calendar via the Calendar API

## Prerequisites

- **macOS** (tested on macOS)
- **Python 3.10+**
- An **OpenAI API key** with access to GPT-4.1
- A **Google Cloud project** with the Google Calendar API enabled

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/calendar-agent.git
cd calendar-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your OpenAI API key

Copy the example env file and add your key:

```bash
cp .env.example .env
```

Then open `.env` and replace the placeholder with your actual key:

```
OPENAI_API_KEY=sk-...
```

### 5. Set up Google Calendar API credentials

1. Go to the [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or use an existing one)
3. Enable the **Google Calendar API**
4. Go to **APIs & Services → Credentials**
5. Click **Create Credentials → OAuth 2.0 Client ID**
6. Choose **Desktop app** as the application type
7. Download the JSON file and save it as `credentials.json` in the project root

> On the first run, a browser window will open asking you to authorize access to your Google Calendar. After that, a `token.json` file will be created automatically so you won't need to authorize again.

## Usage

```bash
python main.py "/path/to/your/screenshot.png"
```

### Example

```bash
python main.py ~/Desktop/concert-ticket.png
```

The agent will:

- Extract the event details (title, date/time, location) from the image
- Create a new event on your primary Google Calendar
- Log everything to `logs/agent.log`

## Project Structure

```
├── main.py               # Entry point — ties vision + calendar together
├── vision.py             # Sends image to GPT-4.1 and parses event JSON
├── calendar_service.py   # Authenticates with Google and creates the event
├── config.py             # Loads env vars and settings
├── requirements.txt      # Python dependencies
├── .env.example          # Template for environment variables
└── logs/                 # Runtime logs
```

## Configuration

| Variable         | Description                  | Default        |
| ---------------- | ---------------------------- | -------------- |
| `OPENAI_API_KEY` | Your OpenAI API key          | —              |
| `TIMEZONE`       | Timezone for calendar events | `Asia/Kolkata` |

You can change the default timezone in `config.py`.

## Troubleshooting

- **"credentials.json not found"** — Make sure you downloaded the OAuth credentials from Google Cloud Console and placed the file in the project root.
- **Browser doesn't open for auth** — Delete `token.json` and run again.
- **Bad event data extracted** — Check `logs/agent.log` for the raw GPT output. Works best with clear, well-lit screenshots.

## License

MIT
