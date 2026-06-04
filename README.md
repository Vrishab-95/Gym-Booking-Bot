# 🏋️ Gym Class Booking Automation Bot

A Python automation bot built with Selenium that automatically logs into a gym booking portal, books classes for specified weekdays, joins waitlists when classes are full, verifies bookings, and generates a booking summary.

This project was created to eliminate the repetitive task of manually checking and booking gym classes every week.

---

## 🚀 Features

- Automatic login using stored credentials.
- Books classes for multiple weekdays.
- Automatically joins waitlists when classes are full.
- Detects already-booked or already-waitlisted classes.
- Verifies successful bookings after processing.
- Includes retry logic for handling temporary website failures.
- Uses a persistent Chrome profile to maintain session data.
- Generates a detailed booking summary.

---

## 🛠 Technologies Used

- Python 3
- Selenium WebDriver
- ChromeDriver
- python-dotenv
- datetime
- WebDriverWait / Expected Conditions

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/gym-booking-bot.git
cd gym-booking-bot
```

### 2. Create a Virtual Environment

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install selenium python-dotenv
```

---

## 🔐 Environment Variables

Create a `.env` file in the project root directory:

```env
ACCOUNT_EMAIL=your_email@example.com
ACCOUNT_PASSWORD=your_password
```

The bot will automatically load these credentials during login.

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

The bot will:

1. Open the gym booking website.
2. Log into your account.
3. Search for the configured class schedule.
4. Attempt to:
   - Book available classes.
   - Join waitlists if classes are full.
   - Skip classes already booked.
5. Verify all bookings.
6. Display a booking summary.
7. Close the browser.

---

## ⚙️ Configuration

### Select Target Days

Modify the `weeks` list:

```python
weeks = ["Tue", "Thu"]
```

Example:

```python
weeks = ["Mon", "Wed", "Fri"]
```

---

### Select Class Time

Modify:

```python
CLASS_TIME = "1800"
```

Examples:

| Time | Value |
|--------|---------|
| 6:00 AM | `"0600"` |
| 8:00 AM | `"0800"` |
| 6:00 PM | `"1800"` |
| 7:00 PM | `"1900"` |

---

### Select Year

Modify:

```python
YEAR = "2026"
```

---

### Select Booking Website

Current website:

```python
GYM_WEBSITE = "https://appbrewery.github.io/gym/"
```

---

## 📂 Project Structure

```text
gym-booking-bot/
│
├── main.py
├── .env
├── chrome_profile/
├── README.md
└── .venv/
```

---

## 🧠 How It Works

### 1. Authentication

The bot automatically logs in using credentials stored in the `.env` file.

```python
load_dotenv()

ACCOUNT_EMAIL = os.environ.get("ACCOUNT_EMAIL")
ACCOUNT_PASSWORD = os.environ.get("ACCOUNT_PASSWORD")
```

---

### 2. Class Discovery

The script scans upcoming classes and searches for matching weekdays and class times.

Example target:

```python
weeks = ["Tue", "Thu"]
CLASS_TIME = "1800"
```

---

### 3. Booking Logic

Depending on the button state:

| Button State | Action |
|-------------|---------|
| Book | Book Class |
| Booked | Skip |
| Waitlisted | Skip |
| Join Waitlist | Join Waitlist |

---

### 4. Verification

After booking, the bot navigates to the **My Bookings** page and verifies that bookings exist for each requested day.

Example output:

```text
--------VERIFYING BOOKINGS-------
✅ Verified booking for Tue
✅ Verified booking for Thu
```

---

### 5. Retry System

A custom retry mechanism automatically retries failed operations.

```python
retry(login)
retry(book_class, parameters=weeks)
retry(verify_bookings)
```

This helps handle:

- Slow page loads
- Temporary website issues
- Intermittent Selenium failures

---

## 📊 Sample Output

```text
📌Booked : Spin Class on Thu (Jan 29) at 6:00 PM
📌Joined waitlist: Spin Class on Tue (Jan 27) at 6:00 PM

--------VERIFYING BOOKINGS-------
✅ Verified booking for Tue
✅ Verified booking for Thu

--------BOOKING SUMMARY-------
New bookings: 1
Waitlists joined: 1
Already booked/waitlisted: 0
Total bookings processed: 2
```

---

## 📈 Future Improvements

- Email notifications after booking.
- SMS/WhatsApp booking alerts.
- Automatic booking based on class name.
- Multi-gym support.
- Configurable booking schedule via JSON/YAML.
- Headless browser mode.
- Detailed logging system.
- Calendar integration (Google Calendar, Outlook).

---

## 🔒 Security Notes

- Never commit your `.env` file to GitHub.
- Add `.env` to `.gitignore`.

Example:

```gitignore
.env
chrome_profile/
.venv/
```

---

## ⚠️ Disclaimer

This project is intended for educational and personal automation purposes. Ensure that your use of automation complies with the terms and conditions of the gym booking platform being automated.

---

## 👨‍💻 Author

Created by Vrishab Naik while learning Selenium WebDriver, browser automation, and real-world workflow automation.

If you found this project useful, consider giving the repository a ⭐ on GitHub.
