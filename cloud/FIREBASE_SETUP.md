# 🔥 Firebase Cloud Setup Guide

## Step 1: Create Firebase Project

1. Go to **[Firebase Console](https://console.firebase.google.com)**
2. Click **"Add project"** or select existing project
3. Enter project name: `traffic-digital-twin` (or any name you prefer)
4. Click **Continue** → Disable Google Analytics (optional) → **Create Project**

## Step 2: Enable Firebase Services

### Enable Realtime Database:
1. In Firebase Console, go to **Build** → **Realtime Database**
2. Click **Create Database**
3. Select location (closest to you)
4. Start in **Test mode** (for development)
5. Click **Enable**

### Enable Firestore (Optional):
1. Go to **Build** → **Firestore Database**
2. Click **Create database**
3. Start in **Test mode**
4. Click **Enable**

## Step 3: Get Service Account Credentials

1. In Firebase Console, click **⚙️ Settings** → **Project settings**
2. Go to **Service accounts** tab
3. Click **Generate new private key**
4. Click **Generate key** → A JSON file will download
5. **IMPORTANT:** Rename the file to `firebase-credentials.json`
6. Move it to the `cloud/` folder in your project

```
Traffic_Digital_Twin/
└── cloud/
    ├── firebase-credentials.json  ← Place here
    ├── firebase_config.py
    └── firebase_real.py
```

## Step 4: Install Firebase Admin SDK

```bash
pip install firebase-admin
```

## Step 5: Test Connection

```bash
cd cloud
python firebase_real.py
```

You should see:
```
🔥 Initializing Real Firebase for project: traffic-digital-twin
✅ Successfully connected to Firebase Cloud!
✅ Realtime Database: https://traffic-digital-twin-default-rtdb.firebaseio.com
✅ Firestore Database: Active
```

## Step 6: Update Dashboard to Use Real Firebase

Replace the mock Firebase in `dashboard/app.py`:

```python
# Change this:
from cloud.firebase_config import FirebaseConfig

# To this:
from cloud.firebase_real import RealFirebaseConfig as FirebaseConfig
```

---

## 🔒 Security Notes

**NEVER commit `firebase-credentials.json` to Git!**

Add to `.gitignore`:
```
firebase-credentials.json
*.json
```

---

## 📊 View Your Data in Firebase Console

1. Go to Firebase Console
2. Click **Realtime Database** or **Firestore**
3. You'll see your sensor data in real-time!

Structure in Realtime Database:
```
sensors/
  ├── S001/
  │   └── readings/
  │       └── 2026-01-12T10-00-00/
  │           ├── sensor_id: "S001"
  │           ├── vehicle_count: 45
  │           └── average_speed: 55.5
  └── S002/
      └── readings/...
```

---

## ✅ You're Now Connected to Real Firebase Cloud! 🎉
