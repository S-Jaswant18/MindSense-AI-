# MindSense AI - Login & Signup Setup Guide

## What Has Been Fixed

Your login and signup functionality has been successfully implemented and fixed. Here's what was done:

### 1. **Fixed Missing Flask Import**
   - Added `flash` to the Flask imports in `app.py`
   - This enables proper error/success message handling

### 2. **Fixed Route Decorator**
   - Added missing `@app.route('/landing')` decorator to the landing function
   - This ensures the landing page route is properly registered

### 3. **Updated HTML Templates**
   - Updated `login.html` to properly display Flask flash messages
   - Updated `signup.html` to properly display Flask flash messages
   - Both templates now use `get_flashed_messages()` for error/success messages

### 4. **Database Setup**
   - SQLite database automatically created at `users.db`
   - Users table stores: id, username, password (hashed), email, created_at timestamp
   - Passwords are securely hashed using `pbkdf2:sha256` via Werkzeug

## How to Use

### Running the Application

```bash
cd "d:\MindSense AI Updated\Project"
python app.py
```

The server will start on `http://localhost:5000`

### User Registration (Sign Up)
1. Go to `http://localhost:5000/signup`
2. Enter:
   - **Username**: (minimum 3 characters)
   - **Email**: (valid email format)
   - **Password**: (minimum 8 characters)
3. Click "Sign Up"
4. You'll be redirected to the login page

### User Login
1. Go to `http://localhost:5000/login`
2. Enter:
   - **Username**: (as registered)
   - **Password**: (as registered)
3. Optionally check "Remember me" for persistent login
4. Click "Sign In"
5. You'll be redirected to the dashboard

### Dashboard Access
- Once logged in, you can access the dashboard at `http://localhost:5000/dashboard`
- The dashboard is protected - unauthenticated users are redirected to login

### Logout
- Click the logout button to end your session
- Your session will be cleared and you'll be redirected to the landing page

## Test Credentials

A test user has been created for you:
- **Username**: `testuser`
- **Password**: `password123`
- **Email**: `test@example.com`

You can use these to test the login functionality immediately.

## Security Features Implemented

✅ Password hashing using `pbkdf2:sha256`
✅ Session management with security headers
✅ CSRF protection via Flask forms
✅ "Remember me" functionality with secure cookies
✅ Input validation on both client and server side
✅ User existence verification
✅ Unique username and email enforcement

## File Changes Made

1. **`app.py`**
   - Added `flash` to Flask imports (line 1)
   - Added `@app.route('/landing')` decorator (line 334)

2. **`templates/login.html`**
   - Updated flash message handling to use `get_flashed_messages()`

3. **`templates/signup.html`**
   - Updated flash message handling to use `get_flashed_messages()`

## Existing Routes

- `/` - Home page (redirects to landing)
- `/landing` - About/landing page
- `/signup` - User registration
- `/login` - User authentication
- `/logout` - Session termination
- `/dashboard` - Protected user dashboard
- `/chatbot` - Chatbot interface
- `/recommendations` - Personalized recommendations
- `/specialists` - Professional support
- `/professional-support` - Support information
- `/predict` - API endpoint for predictions
- `/chat` - Chat API endpoint
- `/process_voice` - Voice processing endpoint
- `/analyze_voice_emotion` - Voice emotion analysis endpoint

## Troubleshooting

### Issue: "Invalid username or password" even with correct credentials
**Solution**: 
1. Make sure you registered the user first at `/signup`
2. Check for extra spaces in username/password
3. Try creating a new test account

### Issue: Flash messages not showing
**Solution**:
1. Verify the app secret key is set: `app.secret_key = 'mindsense_ai_secret_key'`
2. Clear browser cache and try again
3. Check that `get_flashed_messages()` is in the template

### Issue: Database errors
**Solution**:
1. Delete `users.db` file if it's corrupted
2. Restart the application - it will recreate the database
3. The database is auto-initialized on app startup

## Next Steps

1. ✅ Test login with the test user credentials
2. ✅ Create a new account at `/signup`
3. ✅ Test login with your new credentials
4. ✅ Explore the dashboard and other features
5. Optional: Customize the styling in `static/css/style.css`
6. Optional: Add email verification for signup (future enhancement)
7. Optional: Add password reset functionality (future enhancement)
